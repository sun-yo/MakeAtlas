"""Read and write Cocos2d sprite-sheet property lists."""
import plistlib
import re
from localization import LocalizedError


def pair(x, y):
    return f"{{{x:g},{y:g}}}"


def encode(data):
    frames = {}
    for name, frame in data["frames"].items():
        rect = frame["frame"]
        source = frame["sourceSize"]
        trim = frame["spriteSourceSize"]
        w, h = trim["w"], trim["h"]
        ow, oh = source["w"], source["h"]
        frames[name] = {
            "aliases": [],
            "spriteOffset": pair(trim["x"] + (w - ow) / 2, (oh - h) / 2 - trim["y"]),
            "spriteSize": pair(w, h),
            "spriteSourceSize": pair(ow, oh),
            "textureRect": "{" + pair(rect["x"], rect["y"]) + "," + pair(w, h) + "}",
            "textureRotated": frame["rotated"],
        }
    meta = data["meta"]
    return plistlib.dumps({
        "frames": frames,
        "metadata": {
            "format": 3,
            "pixelFormat": meta["format"],
            "premultiplyAlpha": False,
            "realTextureFileName": meta["image"],
            "textureFileName": meta["image"],
            "size": pair(meta["size"]["w"], meta["size"]["h"]),
        },
    }, fmt=plistlib.FMT_XML, sort_keys=False)


def numbers(value, count):
    parts = re.findall(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)", value)
    if len(parts) != count:
        raise LocalizedError('无效的 plist 坐标：{0!r}', value)
    return tuple(float(part) for part in parts)


def decode(path):
    with path.open("rb") as stream:
        data = plistlib.load(stream)
    meta = data.get("metadata", {})
    version = meta.get("format", 3)
    if version not in (1, 2, 3):
        raise LocalizedError('暂不支持 plist format {0}。', version)
    image = meta.get("textureFileName") or meta.get("realTextureFileName") or path.with_suffix(".png").name
    frames = []
    for name, entry in data["frames"].items():
        if version == 3:
            x, y, _, _ = numbers(entry["textureRect"], 4)
            w, h = numbers(entry["spriteSize"], 2)
            dx, dy = numbers(entry["spriteOffset"], 2)
            ow, oh = numbers(entry["spriteSourceSize"], 2)
            rotated = entry.get("textureRotated", False)
        else:
            x, y, w, h = numbers(entry["frame"], 4)
            dx, dy = numbers(entry["offset"], 2)
            ow, oh = numbers(entry["sourceSize"], 2)
            rotated = entry.get("rotated", False)
        if not all(value.is_integer() for value in (x, y, w, h, ow, oh)):
            raise LocalizedError('精灵 {0} 的像素矩形必须使用整数。', name)
        x, y, w, h, ow, oh = map(int, (x, y, w, h, ow, oh))
        left = round(dx + (ow - w) / 2)
        top = round((oh - h) / 2 - dy)
        for filename in [name, *entry.get("aliases", [])]:
            frames.append(dict(
                filename=filename, rotated=rotated,
                frame=dict(x=x, y=y, w=h if rotated else w, h=w if rotated else h),
                trimmed=(w, h) != (ow, oh),
                spriteSourceSize=dict(x=left, y=top, w=w, h=h),
                sourceSize=dict(w=ow, h=oh),
            ))
    return {"meta": {"image": image}, "frames": frames}
