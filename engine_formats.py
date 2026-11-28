"""Engine-specific atlas metadata."""
from pathlib import PurePosixPath
from localization import LocalizedError
EXTENSIONS = {"cocos2d-x": "plist", "Unity": "tpsheet", "LayaAir2.0": "atlas",
              "Godot": "tpsheet", "JSON Hash": "json", "JSON Array": "json"}


def encode_json(data, framework):
    if framework == "LayaAir2.0":
        if "," in data["meta"]["image"]:
            raise LocalizedError('LayaAir 的纹理文件名不能含逗号。')
        return {
            "frames": {name: {
                "frame": dict(idx=0, **entry["frame"]),
                "sourceSize": entry["sourceSize"],
                "spriteSourceSize": entry["spriteSourceSize"],
            } for name, entry in data["frames"].items()},
            "meta": {"image": data["meta"]["image"], "prefix": PurePosixPath(data["meta"]["image"]).stem + "/",
                     "scale": data["meta"]["scale"]},
        }
    if framework == "Godot":
        sprites = []
        for name, entry in data["frames"].items():
            region = entry["frame"]
            trim, original = entry["spriteSourceSize"], entry["sourceSize"]
            sprites.append({"filename": name, "region": region,
                            "margin": dict(x=trim["x"], y=trim["y"],
                                           w=original["w"] - region["w"],
                                           h=original["h"] - region["h"])})
        meta = data["meta"]
        return {"textures": [{"image": meta["image"], "size": meta["size"], "sprites": sprites}],
                "meta": {"app": "TextPacker", "version": "1.0"}}
    return data


def encode_unity(data):
    meta = data["meta"]
    width, height = meta["size"]["w"], meta["size"]["h"]
    lines = [":format=40300", f':texture={meta["image"]}', f":size={width}x{height}",
             ":pivotpoints=enabled", ":borders=disabled", ":alphahandling=ClearTransparentPixels", ""]
    names = set()
    for filename, entry in data["frames"].items():
        name = PurePosixPath(filename).with_suffix("").as_posix()
        if any(char in name for char in ";\r\n") or name.startswith(("#", ":")):
            raise LocalizedError('Unity 精灵名称含有 .tpsheet 保留字符：{0!r}', name)
        if name in names:
            raise LocalizedError('Unity 精灵去掉扩展名后重名：{0}', name)
        names.add(name)
        rect = entry["frame"]
        x, w, h = rect["x"], rect["w"], rect["h"]
        y = height - rect["y"] - h
        lines.append(f"{name};{x};{y};{w};{h};0.5;0.5;0;0;0;0;"
                     f"4;{w};0;0;0;0;{h};{w};{h};2;1;2;3;0;1;3")
    return "\n".join(lines) + "\n"


def decode_unity(text):
    properties = {}
    rows = []
    for line in text.splitlines():
        if line.startswith(":"):
            key, _, value = line[1:].partition("=")
            properties[key] = value
        elif line.strip() and not line.startswith("#"):
            rows.append(line.split(";"))
    height = int(properties["size"].split("x")[1])
    frames = []
    for row in rows:
        name, x, y, w, h = row[:5]
        x, y, w, h = map(int, (x, y, w, h))
        frames.append({"filename": name, "frame": dict(x=x, y=height-y-h, w=w, h=h)})
    return {"meta": {"image": properties["texture"]}, "frames": frames}


def sheets(data):
    """Yield a texture name and the normalized frames for each atlas page."""
    if "textures" in data:
        for texture in data["textures"]:
            frames = []
            for sprite in texture["sprites"]:
                region = sprite["region"]
                margin = sprite.get("margin", dict(x=0, y=0, w=0, h=0))
                frames.append(dict(
                    filename=sprite["filename"], frame=region,
                    trimmed=any(margin.values()),
                    spriteSourceSize=dict(x=margin["x"], y=margin["y"], w=region["w"], h=region["h"]),
                    sourceSize=dict(w=region["w"] + margin["w"], h=region["h"] + margin["h"]),
                ))
            yield texture["image"], frames
        return

    frames = data["frames"]
    entries = ([dict(entry, filename=name) for name, entry in frames.items()]
               if isinstance(frames, dict) else frames)
    image = data["meta"]["image"]
    images = image.split(",") if "prefix" in data["meta"] else [image]
    grouped = [[] for _ in images]
    for entry in entries:
        if "trimmed" not in entry and "spriteSourceSize" in entry:
            trim, source = entry["spriteSourceSize"], entry["sourceSize"]
            entry["trimmed"] = bool(trim["x"] or trim["y"] or trim["w"] != source["w"]
                                    or trim["h"] != source["h"])
        index = entry["frame"].get("idx", 0)
        if type(index) is not int or not 0 <= index < len(images):
            raise LocalizedError('无效的图集页编号：{0}', index)
        grouped[index].append(entry)
    yield from zip(images, grouped)
