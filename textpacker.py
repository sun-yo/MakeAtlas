"""Build PNG texture atlases from individual sprite images."""
import argparse
from contextlib import ExitStack
import json
import math
import re
from dataclasses import dataclass, replace
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageOps

from atlas_plist import encode as encode_plist
from localization import LocalizedError
from engine_formats import EXTENSIONS as DATA_EXTENSIONS, encode_json, encode_unity

# Local assets may legitimately exceed Pillow's default pixel threshold.
Image.MAX_IMAGE_PIXELS = None
TEXTURE_FORMATS = {
    "PNG-32": ("png", "PNG"), "PNG-8（已索引）": ("png", "PNG"),
    "PVR（版本3）": None, "PVR GZip（.pvr.gz）": None, "PVR zlib（.pvr.ccz）": None,
    "JPG": ("jpg", "JPEG"), "BMP": ("bmp", "BMP"), "TGA": ("tga", "TGA"),
    "TIFF": ("tiff", "TIFF"), "PKM": None, "WebP": ("webp", "WEBP"),
    "KTX": None, "KTX2": None, "ASTC": None, "BASIS": None, "DDS": ("dds", "DDS"),
}
PIXEL_FORMATS = {
    "RGBA8888": (8, 8, 8, 8), "RGBA4444": (4, 4, 4, 4),
    "RGBA5551": (5, 5, 5, 1), "RGBA5555": (5, 5, 5, 5),
    "BGRA8888": (8, 8, 8, 8), "RGB888": (8, 8, 8, 0), "RGB565": (5, 6, 5, 0),
    "ALPHA": (8, 8, 8, 8), "ALPHA_INTENSITY": (8, 8, 8, 8),
}
EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".tif", ".tiff", ".tga"}


@dataclass(frozen=True)
class Options:
    width: int = 2048
    height: int = 2048
    padding: int = 2
    extrude: int = 1
    trim: bool = True
    rotate: bool = False
    pot: bool = False
    array: bool = False
    plist: bool = False
    variants: str = ""
    texture_format: str = "PNG-32"
    pixel_format: str = "RGBA8888"
    algorithm: str = "MaxRects"
    crop: bool = False
    multipack: bool = True
    variant_rules: dict | None = None
    framework: str = ""

    @property
    def data_format(self):
        return self.framework or ("cocos2d-x" if self.plist else "JSON Array" if self.array else "JSON Hash")


def parse_variants(value):
    if not value.strip():
        return [(1.0, "")]
    variants = []
    seen = set()
    for item in value.split(","):
        factor, separator, suffix = item.strip().partition(":")
        suffix = suffix.strip()
        try:
            scale = float(factor)
        except ValueError:
            raise LocalizedError('无效的缩放倍率：{0!r}', factor) from None
        if not math.isfinite(scale) or scale <= 0:
            raise LocalizedError('缩放倍率必须为正数：{0!r}', factor)
        if not separator:
            suffix = "" if scale == 1 else f"@{scale:g}x"
        if not re.fullmatch(r"[@\w.+-]*", suffix) or suffix.endswith("."):
            raise LocalizedError('无效的变体后缀：{0!r}', suffix)
        if suffix.casefold() in seen:
            raise LocalizedError('变体后缀重复：{0!r}', suffix)
        seen.add(suffix.casefold())
        variants.append((scale, suffix))
    return variants


def pack_variants(sources, options):
    groups = []
    for scale, suffix in parse_variants(options.variants):
        rule = (options.variant_rules or {}).get(suffix, {})
        terms = [term.strip().casefold() for term in rule.get("filter", "").split(",") if term.strip()]
        selected = {name: path for name, path in sources.items()
                    if not terms or any(term in name.casefold() for term in terms)}
        if not selected:
            raise LocalizedError('变体 {0} 的过滤器未匹配任何精灵。', suffix or scale)
        limits = replace(options, width=rule.get("width") or options.width,
                         height=rule.get("height") or options.height)
        groups.append((scale, suffix, pack(selected, limits, scale)))
    return groups


@dataclass(frozen=True)
class Rect:
    x: int
    y: int
    w: int
    h: int

    @property
    def right(self):
        return self.x + self.w

    @property
    def bottom(self):
        return self.y + self.h

    def contains(self, other):
        return (self.x <= other.x and self.y <= other.y
                and self.right >= other.right and self.bottom >= other.bottom)

    def subtract(self, used):
        if (self.right <= used.x or used.right <= self.x
                or self.bottom <= used.y or used.bottom <= self.y):
            yield self
            return
        if self.x < used.x:
            yield Rect(self.x, self.y, used.x - self.x, self.h)
        if self.y < used.y:
            yield Rect(self.x, self.y, self.w, used.y - self.y)
        if used.right < self.right:
            yield Rect(used.right, self.y, self.right - used.right, self.h)
        if used.bottom < self.bottom:
            yield Rect(self.x, used.bottom, self.w, self.bottom - used.bottom)


@dataclass
class Sprite:
    name: str
    image: Image.Image
    x: int
    y: int
    original: tuple[int, int]


class Page:
    def __init__(self, width, height, fit="short"):
        self.fit = fit
        self.free = [Rect(0, 0, width, height)]
        self.items = []

    def find(self, width, height, rotate):
        orientations = [(width, height, False)]
        if rotate and width != height:
            orientations.append((height, width, True))
        best = None
        for space in self.free:
            for w, h, rotated in orientations:
                dw, dh = space.w - w, space.h - h
                if dw >= 0 and dh >= 0:
                    short, long = min(dw, dh), max(dw, dh)
                    if self.fit == "area":
                        score = (space.w * space.h - w * h, short, space.y, space.x, rotated)
                    else:
                        score = (short, long, space.y, space.x, rotated)
                    if best is None or score < best[0]:
                        best = (score, Rect(space.x, space.y, w, h), rotated)
        return best

    def insert(self, sprite, candidate):
        _, rect, rotated = candidate
        spaces = list(dict.fromkeys(piece for space in self.free for piece in space.subtract(rect)))
        self.free = [space for space in spaces
                     if not any(other != space and other.contains(space) for other in spaces)]
        self.items.append((sprite, rect, rotated))


def collect(paths):
    sources = {}
    for path in paths:
        path = path.resolve()
        if not path.exists():
            raise LocalizedError('路径不存在：{0}', path)
        candidates = sorted(path.rglob("*")) if path.is_dir() else [path]
        for item in candidates:
            if item.is_file() and item.suffix.lower() in EXTENSIONS:
                name = item.relative_to(path).as_posix() if path.is_dir() else item.name
                if name in sources and sources[name] != item:
                    raise LocalizedError('精灵名称重复：{0}\n{1}\n{2}', name, sources[name], item)
                sources[name] = item
    if not sources:
        raise LocalizedError('没有找到支持的图片。')
    return sources


def load_sprite(name, path, trim, scale=1):
    try:
        with Image.open(path) as source:
            rgba = ImageOps.exif_transpose(source).convert("RGBA")
    except (OSError, ValueError) as error:
        raise LocalizedError('无法读取图片：{0}\n{1}', path, error) from error
    if scale != 1:
        scaled = [length * scale for length in rgba.size]
        if any(not math.isfinite(length) or length >= 2**31 for length in scaled):
            raise LocalizedError('缩放后的图片尺寸超出 Pillow 支持范围：{0}', name)
        size = tuple(max(1, math.floor(length + 0.5)) for length in scaled)
        if size != rgba.size:
            rgba = rgba.resize(size, Image.Resampling.LANCZOS)
    box = (rgba.getchannel("A").getbbox() or (0, 0, 1, 1)) if trim else (0, 0, *rgba.size)
    return Sprite(name, rgba.crop(box), box[0], box[1], rgba.size)


class Rows:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.x = self.y = self.row_height = 0
        self.items = []

    def find(self, w, h, _rotate):
        x, y = self.x, self.y
        if x + w > self.width:
            x, y = 0, y + self.row_height
        if x + w <= self.width and y + h <= self.height:
            return None, Rect(x, y, w, h), False
        return None

    def insert(self, sprite, candidate):
        _, rect, rotated = candidate
        if rect.y != self.y:
            self.row_height = 0
        self.x, self.y = rect.right, rect.y
        self.row_height = max(self.row_height, rect.h)
        self.items.append((sprite, rect, rotated))


def pack(sources, options, scale=1):
    if options.algorithm not in ("MaxRects", "基本", "网格/条带"):
        raise LocalizedError('Polygon 需要多边形网格打包，当前版本未实现。')
    if TEXTURE_FORMATS.get(options.texture_format) is None:
        raise LocalizedError('{0} 需要专用纹理编码器，当前版本不可导出。', options.texture_format)
    if options.pixel_format not in PIXEL_FORMATS:
        raise LocalizedError('未知像素格式：{0}', options.pixel_format)
    if min(options.width, options.height) < 1 or min(options.padding, options.extrude) < 0:
        raise LocalizedError('最大宽高必须为正数，间距和边缘扩展必须为非负数。')
    width, height = options.width, options.height
    if options.pot:
        width = 1 << (width.bit_length() - 1)
        height = 1 << (height.bit_length() - 1)
    trim = options.trim and options.data_format != "Unity"
    sprites = [load_sprite(name, path, trim, scale) for name, path in sources.items()]
    if options.crop and trim:
        for sprite in sprites:
            sprite.x = sprite.y = 0
            sprite.original = sprite.image.size
    rotate = (options.rotate and options.algorithm == "MaxRects"
              and options.data_format not in ("Unity", "LayaAir2.0", "Godot"))
    margin = 2 * options.extrude + options.padding
    width += options.padding
    height += options.padding
    entries = [(sprite, sprite.image.width + margin, sprite.image.height + margin)
               for sprite in sprites]
    if options.algorithm == "网格/条带":
        cell_w = max(w for _, w, _ in entries)
        cell_h = max(h for _, _, h in entries)
        entries = [(sprite, cell_w, cell_h) for sprite, _, _ in entries]
    for sprite, w, h in entries:
        if not fits(w, h, width, height, rotate):
            raise LocalizedError(
                '精灵（含边缘扩展）超出图集尺寸：{0}（{1} × {2}）', sprite.name, w - options.padding, h - options.padding)
    entries.sort(key=lambda item: (-max(item[1:]), -item[1] * item[2], item[0].name))
    if options.algorithm == "MaxRects":
        pages = compact_layout(entries, width, height, rotate, options)
    else:
        pages = place_entries(entries, width, height, rotate, Rows)
    if not options.multipack and len(pages) > 1:
        raise LocalizedError('精灵无法放入一张图集，请增大最大尺寸或启用自动多文件打包。')
    return pages


def fits(w, h, width, height, rotate):
    return (w <= width and h <= height) or (rotate and h <= width and w <= height)


def place_entries(entries, width, height, rotate, new_page, page_limit=None):
    pages = []
    for sprite, w, h in entries:
        for page in pages:
            candidate = page.find(w, h, rotate)
            if candidate is not None:
                break
        else:
            if page_limit is not None and len(pages) == page_limit:
                return None
            page = new_page(width, height)
            pages.append(page)
            candidate = page.find(w, h, rotate)
        page.insert(sprite, candidate)
    return pages


def page_size(page, options):
    width = max(rect.right for _, rect, _ in page.items) - options.padding
    height = max(rect.bottom for _, rect, _ in page.items) - options.padding
    if options.pot:
        width = 1 << (width - 1).bit_length()
        height = 1 << (height - 1).bit_length()
    return width, height


def compact_layout(entries, width, height, rotate, options):
    def score(pages):
        sizes = [page_size(page, options) for page in pages]
        return (len(pages), sum(w * h for w, h in sizes),
                max(max(w, h) for w, h in sizes))

    best = place_entries(entries, width, height, rotate, Page)
    best_score = score(best)
    if len(entries) == 1:
        return best
    by_area = sorted(entries, key=lambda item: (-item[1] * item[2], -max(item[1:]), item[0].name))
    area = sum(w * h for _, w, h in entries)
    target = math.isqrt(min(area, width * height))
    bounds = [(width, height)]
    ratios = (0.7, 1, 1.4) if len(entries) > 256 else (0.55, 0.7, 0.85, 1, 1.15, 1.4, 1.8)
    for ratio in ratios:
        side = max(1, round(target * ratio))
        bounds.extend(((min(width, side), height), (width, min(height, side))))
    # Exact cell multiples find dense grids without guessing a suitable aspect ratio.
    if len({(w, h) for _, w, h in entries}) == 1:
        _, w, h = entries[0]
        for columns in {max(1, target // w), max(1, round(target / w)), math.isqrt(len(entries))}:
            bounds.append((min(width, columns * w), height))
        for rows in {max(1, target // h), max(1, round(target / h)), math.isqrt(len(entries))}:
            bounds.append((width, min(height, rows * h)))
    for trial_w, trial_h in dict.fromkeys(bounds):
        if trial_w * trial_h * best_score[0] < area:
            continue
        if any(not fits(w, h, trial_w, trial_h, rotate) for _, w, h in entries):
            continue
        pages = place_entries(by_area, trial_w, trial_h, rotate,
                              lambda w, h: Page(w, h, "area"), best_score[0])
        if pages is not None:
            trial_score = score(pages)
            if trial_score < best_score:
                best, best_score = pages, trial_score
    return best


def render(page, options, image_name, scale=1):
    width, height = page_size(page, options)
    atlas = Image.new("RGBA", (width, height))
    frames = {}
    e = options.extrude
    for sprite, rect, rotated in page.items:
        image = sprite.image.transpose(Image.Transpose.ROTATE_270) if rotated else sprite.image
        x, y = rect.x + e, rect.y + e
        w, h = image.size
        atlas.paste(image, (x, y))
        if e:
            # The center sprite was pasted above. Fill all eight neighboring regions.
            columns = [(0, 1, x - e, e), (0, w, x, w), (w - 1, w, x + w, e)]
            rows = [(0, 1, y - e, e), (0, h, y, h), (h - 1, h, y + h, e)]
            for col, (left, right, dest_x, out_w) in enumerate(columns):
                for row, (top, bottom, dest_y, out_h) in enumerate(rows):
                    if (col, row) != (1, 1):
                        strip = image.crop((left, top, right, bottom))
                        atlas.paste(strip.resize((out_w, out_h), Image.Resampling.NEAREST),
                                    (dest_x, dest_y))
        sw, sh = sprite.image.size
        ow, oh = sprite.original
        frames[sprite.name] = {
            "frame": dict(x=x, y=y, w=w, h=h),
            "rotated": rotated,
            "trimmed": (sw, sh) != (ow, oh),
            "spriteSourceSize": dict(x=sprite.x, y=sprite.y, w=sw, h=sh),
            "sourceSize": dict(w=ow, h=oh),
        }
    data = {
        "frames": [dict(filename=name, **frame) for name, frame in frames.items()]
        if options.data_format == "JSON Array" else frames,
        "meta": {"app": "TextPacker", "image": image_name, "format": options.pixel_format,
                 "size": dict(w=width, h=height), "scale": f"{scale:g}"},
    }
    return apply_pixel_format(atlas, options.pixel_format), data


def apply_pixel_format(atlas, pixel_format):
    if pixel_format in ("RGBA8888", "BGRA8888"):
        return atlas
    if pixel_format == "ALPHA":
        result = Image.new("RGBA", atlas.size, "white")
        result.putalpha(atlas.getchannel("A"))
        return result
    if pixel_format == "ALPHA_INTENSITY":
        intensity = atlas.convert("L")
        return Image.merge("RGBA", (intensity, intensity, intensity, atlas.getchannel("A")))
    bands = []
    for channel, bits in zip(atlas.split(), PIXEL_FORMATS[pixel_format]):
        if bits == 8:
            bands.append(channel)
        elif bits:
            levels = (1 << bits) - 1
            bands.append(channel.point([round(round(value * levels / 255) * 255 / levels)
                                        for value in range(256)]))
    return Image.merge("RGBA" if len(bands) == 4 else "RGB", bands)


def save_texture(atlas, path, texture_format):
    _, encoder = TEXTURE_FORMATS[texture_format]
    if texture_format == "PNG-8（已索引）":
        atlas = atlas.convert("RGBA").quantize(method=Image.Quantize.FASTOCTREE)
    if encoder in ("JPEG", "BMP"):
        atlas = atlas.convert("RGB")
    settings = {"lossless": True} if encoder == "WEBP" else {}
    atlas.save(path, format=encoder, **settings)


def export(pages, options, output, sources):
    return export_variants([(1, "", pages)], options, output, sources)


def export_variants(groups, options, output, sources, data_output=None):
    output = output.resolve()
    framework = options.data_format
    extension = DATA_EXTENSIONS[framework]
    texture_extension, _ = TEXTURE_FORMATS[options.texture_format]
    data_output = data_output.resolve() if data_output is not None else output

    def filename(base, suffix, index, pages, ext):
        stem = base.name.replace("{v}", suffix) if "{v}" in base.name else base.name + suffix
        stem = f"{stem}-{index}" if len(pages) > 1 else stem
        if not stem:
            raise LocalizedError('变体的输出文件名为空。')
        return base.parent / f"{stem}.{ext}"

    jobs = []
    for scale, suffix, pages in groups:
        for index, page in enumerate(pages):
            texture = filename(output, suffix, index, pages, texture_extension)
            metadata = filename(data_output, suffix, index, pages, extension)
            if framework == "Unity" and texture.with_suffix("") != metadata.with_suffix(""):
                raise LocalizedError('Unity 的纹理文件和 .tpsheet 必须同目录且同名。')
            if not texture.is_relative_to(metadata.parent):
                raise LocalizedError('纹理文件必须位于数据文件所在目录或其子目录。')
            jobs.append((scale, page, texture, metadata))
    files = [path for _, _, texture, metadata in jobs for path in (texture, metadata)]
    if len({str(path.resolve()).casefold() for path in files}) != len(files):
        raise LocalizedError('变体后缀与分页编号产生了同名文件，请修改变体后缀。')
    originals = {path.resolve() for path in sources.values()}
    for path in files:
        if path.resolve() in originals or any(path.exists() and path.samefile(src) for src in originals):
            raise LocalizedError('导出会覆盖源图片，请更换输出路径：{0}', path)
        if path.exists() and not path.is_file():
            raise LocalizedError('导出路径已被目录占用：{0}', path)
    with ExitStack() as stack:
        staging = {}
        for parent in {path.parent for path in files}:
            parent.mkdir(parents=True, exist_ok=True)
            staging[parent] = Path(stack.enter_context(TemporaryDirectory(dir=parent)))
        for scale, page, texture, metadata in jobs:
            image_name = texture.relative_to(metadata.parent).as_posix()
            atlas, data = render(page, options, image_name, scale)
            save_texture(atlas, staging[texture.parent] / texture.name, options.texture_format)
            data_file = staging[metadata.parent] / metadata.name
            if framework == "cocos2d-x":
                data_file.write_bytes(encode_plist(data))
            elif framework == "Unity":
                data_file.write_text(encode_unity(data), encoding="utf-8")
            else:
                payload = encode_json(data, framework)
                data_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                                     encoding="utf-8")
        for path in files:
            (staging[path.parent] / path.name).replace(path)
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, nargs="*")
    parser.add_argument("-o", "--output", type=Path, help="输出路径前缀（不含扩展名）")
    parser.add_argument("--width", type=int, default=2048)
    parser.add_argument("--height", type=int, default=2048)
    parser.add_argument("--padding", type=int, default=2)
    parser.add_argument("--extrude", type=int, default=1)
    parser.add_argument("--no-trim", action="store_true")
    parser.add_argument("--rotate", action="store_true")
    parser.add_argument("--pot", action="store_true")
    formats = parser.add_mutually_exclusive_group()
    formats.add_argument("--framework", choices=list(DATA_EXTENSIONS))
    formats.add_argument("--array", action="store_true")
    formats.add_argument("--plist", action="store_true", help="导出 XML plist")
    parser.add_argument("--variant", action="append", default=[], metavar="倍率[:后缀]",
                        help="添加一个缩放变体，可重复指定")
    args = parser.parse_args()
    if not args.inputs and args.output is None:
        from gui import run
        run()
        return
    if not args.inputs or args.output is None:
        parser.error("命令行打包需要输入路径和 --output")
    options = Options(args.width, args.height, args.padding, args.extrude,
                      not args.no_trim, args.rotate, args.pot, args.array, args.plist,
                      ",".join(args.variant), framework=args.framework or "")
    try:
        sources = collect(args.inputs)
        for path in export_variants(pack_variants(sources, options), options, args.output, sources):
            print(path)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
