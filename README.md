# TextPacker

简体中文 · [繁體中文](README.zh-TW.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

图形界面可通过「语言」菜单即时切换简体中文、繁體中文、English、日本語、Español、Français、Deutsch 和 Русский。启动时默认使用简体中文，切换语言会保留当前项目、打包设置和预览。

用 `--name` 自定义窗口标题中的程序名，例如 `.\dist\gui.exe --name "我的图集工具"` 或 `python gui.py --name "我的图集工具"`。默认程序名为 TextPacker。

在 Windows 上，可以从资源管理器将图片文件或文件夹拖到主窗口。支持一次拖入多项，文件夹中的图片会被递归读取并生成预览。

用 Python 制作 PNG 纹理图集，提供多语言图形界面和批量打包命令。程序在本地运行，无需账号、授权或联网，也不设素材数量和页数上限。可打包的规模取决于机器内存和所选图集尺寸。

## 安装 uv 

### cd 项目路径 
### >  uv venv

## 激活虚拟环境
### macOS / Linux
### source .venv/bin/activate

### Windows（PowerShell）
### .venv\Scripts\activate

## 启动

使用 Python 3.13 或更新版本，并安装 Pillow。

```powershell
python -m pip install -r requirements.txt
python gui.py
```

在左侧添加图片或文件夹，在右侧调整输出格式和布局。中间预览会自动更新，可翻页、适合窗口显示或以 1:1 查看。点「发布图集」保存。界面默认发布 PNG 和 Cocos2d XML plist（format 3），也可选 JSON Hash 或 JSON Array。「保存项目」和「打开项目」使用本工具的 .tpack 项目文件。文件夹内的子路径会保留为精灵名称。不同素材使用同一个名称时，程序会报错并列出冲突路径。建议将输出放在素材文件夹之外，避免下一次把图集本身读作素材。

## 命令行

```powershell
python textpacker.py .\sprites -o .\build\atlas --width 2048 --height 2048 --padding 2 --extrude 1
python textpacker.py --help
```

命令行默认裁剪透明边并输出 JSON Hash，加 `--plist` 可输出 XML plist。可用 `--array` 输出 JSON Array，`--no-trim` 保留透明边，`--rotate` 允许顺时针旋转 90°，`--pot` 生成 2 的幂尺寸。旋转默认关闭。开启后，读取方应根据 `rotated` 反向旋转采样结果。`frame` 表示精灵在 PNG 中实际占用的矩形，`spriteSourceSize` 和 `sourceSize` 用于恢复裁剪前的位置与尺寸。

单页生成 `atlas.png` 和对应的 `atlas.plist` 或 `atlas.json`，多页从 `atlas-0` 开始编号。重新导出会替换同名输出，旧页数多于新页数时需要手动清理旧文件。输入支持 PNG、JPEG、WebP、BMP、GIF、TIFF 和 TGA。多帧图片读取首帧。

## 拆分图集

点击「拆分图集」，选择一个或多个 plist 或 JSON 文件，再选择输出目录。图集图片按元数据中的文件名从同目录读取。程序根据坐标拆分、反转旋转，并把裁剪后的精灵放回原始透明画布。每个精灵输出为独立 PNG，保留名称中的子目录。输出目录中出现同名文件时会报错。

```powershell
python textpacker.py .\sprites -o .\build\atlas --plist
python unpacker.py .\build\atlas.plist -o .\extracted
python unpacker.py .\build\atlas-0.json .\build\atlas-1.json -o .\extracted
```

拆分支持 JSON Hash 和 JSON Array，以及顺时针旋转、实际占用矩形的坐标约定。使用相同约定的第三方图集也可拆分。

XML plist 导出采用与参考 bg.plist 相同的 format 3 精灵字段，保留原图尺寸、中心偏移和旋转标记。增量发布专用的 TexturePacker smartupdate 字段省略。拆分可读取 format 1、2、3 的矩形图集。

## 缩放变体

在右侧「图片格式」点击「缩放变体」旁的齿轮。添加倍率和文件名后缀，例如 `1`（空后缀）、`0.5`（`@half`）、`2`（`@2x`），再点「应用」。预览底部可切换变体，发布时一次导出全部变体。每个变体缩放素材后独立打包，使用相同的最大宽高，并按需分页。变体设置会保存在项目里。

若输出名包含 `{v}`，发布时会在该位置替换为变体后缀，否则将后缀追加到文件名。命令行可重复传入 `--variant`。

```powershell
python textpacker.py .\sprites -o '.\build\atlas{v}' --plist --variant 1 --variant '0.5:@half' --variant '2:@2x'
```

## 右侧设置

- 「输出文件」可分别设置数据和纹理文件名。纹理文件可放在数据文件的同目录或子目录，元数据会记录相对路径。
- 「图片格式」支持 PNG-32、索引 PNG-8、JPG、BMP、TGA、TIFF、WebP、DDS。像素格式设置可用于颜色量化，并写入元数据；实际文件的通道和位深遵循所选编码器。JPG、BMP 导出为 RGB。
- 「打包」支持基本、网格/条带和 MaxRects。最大尺寸可选择预设或输入自定义值；高级设置可分别修改宽和高。多文件打包为 Off 时超出单页会报错，选择自动可发布多页。界面新项目默认 Off，已有项目沿用保存的设置。
- 「缩放变体」支持预设、排序、精灵路径过滤和每个变体独立的宽高上限。多个过滤词用逗号分隔，匹配任意一项即纳入该变体。
- 当前未实现内容保护、Polygon、强制相同的布局，以及 PVR、PKM、KTX、KTX2、ASTC 和 BASIS 导出。

## 框架

在右侧「输出文件 → 框架」选择导出器。命令行可用 `--framework` 指定同一名称，例如 `--framework Unity`。

| 框架 | 数据文件 | 导入方式 |
| --- | --- | --- |
| cocos2d-x | XML `.plist`，format 3 | 搭配纹理文件使用 |
| Unity | 文本 `.tpsheet`，format 40300 | 安装 TexturePacker Importer，将同名数据文件和 PNG 放入 `Assets` |
| LayaAir2.0 | JSON 结构的 `.atlas` | 按 Atlas 资源加载 |
| Godot | JSON 结构的 `.tpsheet` | 安装并启用对应 Godot 版本的 TexturePacker Importer |
| JSON Hash / JSON Array | `.json` | 通用图集数据 |

Unity、LayaAir2.0、Godot 导出禁用打包旋转。Unity 另保留缩放后精灵的透明边。启用分页时，每页各有一份数据文件。拆分工具支持读取本程序输出的以上格式。

### 紧凑打包

MaxRects 会比较不同的可用宽高、精灵顺序和矩形放置规则。优先减少页数，再减少所有图集的总像素面积，面积相同时优先选择最长边较短的布局。素材形状、边缘扩展和尺寸约束可能留下空白。

右侧「打包」可设置 1–10 px 的「精灵间隔」和「允许精灵旋转」。间隔位于挤出边缘之外，例如间隔为 2 px、挤出为 1 px 时，相邻精灵正文之间至少相隔 4 px。命令行仍可用 `--padding 0 --extrude 0` 生成无间隔的图集。

## 打包 Windows 可执行文件

```powershell
pyinstaller -F -w gui.py
```
