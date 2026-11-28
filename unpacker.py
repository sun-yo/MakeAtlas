"""Extract individual sprites from JSON Hash or JSON Array atlases."""
import argparse
import json
import ntpath
import plistlib
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from atlas_plist import decode as decode_plist
from localization import LocalizedError
from engine_formats import decode_unity, sheets


def child(directory, name):
    parts = name.replace("\\", "/").split("/")
    if any(not part or part in {".", ".."} or ":" in part or ntpath.isreserved(part)
           for part in parts):
        raise LocalizedError('无效的图集路径：{0!r}', name)
    path = directory.joinpath(*parts)
    if not path.resolve().is_relative_to(directory):
        raise LocalizedError('路径超出目录：{0!r}', name)
    return path


def read_pair(record, keys, minimum):
    values = tuple(record[key] for key in keys)
    if any(type(value) is not int or value < minimum for value in values):
        raise LocalizedError('图集中存在无效的坐标或尺寸：{0}', values)
    return values


def extract(atlas, entry):
    frame = entry["frame"]
    x, y = read_pair(frame, "xy", 0)
    w, h = read_pair(frame, "wh", 1)
    if x + w > atlas.width or y + h > atlas.height:
        raise LocalizedError('精灵矩形超出图集边界。')
    image = atlas.crop((x, y, x + w, y + h))
    if entry.get("rotated"):
        image = image.transpose(Image.Transpose.ROTATE_90)
    if entry.get("trimmed"):
        placement = entry["spriteSourceSize"]
        left, top = read_pair(placement, "xy", 0)
        width, height = read_pair(entry["sourceSize"], "wh", 1)
        if (image.size != read_pair(placement, "wh", 1)
                or left + image.width > width or top + image.height > height):
            raise LocalizedError('裁剪尺寸或偏移与原图尺寸不一致。')
        original = Image.new("RGBA", (width, height))
        original.paste(image, (left, top))
        return original
    return image


def unpack(metadata_files, destination):
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    outputs = {}
    with TemporaryDirectory(dir=destination) as staging:
        for metadata in metadata_files:
            metadata = metadata.resolve()
            try:
                if metadata.suffix.lower() == ".plist":
                    data = decode_plist(metadata)
                else:
                    raw = metadata.read_text(encoding="utf-8-sig")
                    data = (decode_unity(raw) if metadata.suffix.lower() == ".tpsheet"
                            and raw.lstrip().startswith(("#", ":")) else json.loads(raw))
                for image_name, entries in sheets(data):
                    image_path = child(metadata.parent, image_name)
                    with Image.open(image_path) as source:
                        atlas = source.convert("RGBA")
                    for entry in entries:
                        name = entry["filename"]
                        if Path(name).suffix.lower() != ".png":
                            name += ".png"
                        target = child(destination, name)
                        key = str(target.resolve()).casefold()
                        if key in outputs or target.exists() or target.is_symlink():
                            raise LocalizedError('输出路径已存在或重复：{0}', target)
                        staged = Path(staging) / f"{len(outputs)}.png"
                        extract(atlas, entry).save(staged)
                        outputs[key] = target, staged
            except (KeyError, IndexError, TypeError, AttributeError, OSError, ValueError, plistlib.InvalidFileException) as error:
                raise LocalizedError('无法拆分 {0}：{1}', metadata, error) from error
        if not outputs:
            raise LocalizedError('图集数据内没有精灵。')
        for target, _ in outputs.values():
            if any(str(parent.resolve()).casefold() in outputs for parent in target.parents):
                raise LocalizedError('精灵名称与输出目录冲突：{0}', target)
            target.parent.mkdir(parents=True, exist_ok=True)
        for target, staged in outputs.values():
            with staged.open("rb") as source, target.open("xb") as output:
                shutil.copyfileobj(source, output)
    return len(outputs)


def main():
    parser = argparse.ArgumentParser(description="将 JSON 或 plist 图集拆分为独立 PNG")
    parser.add_argument("metadata", nargs="+", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        count = unpack(args.metadata, args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"已拆分 {count} 张图片到 {args.output.resolve()}")


if __name__ == "__main__":
    main()



