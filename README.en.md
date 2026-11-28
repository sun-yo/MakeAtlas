# TextPacker

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · English · [日本語](README.ja.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

TextPacker builds PNG texture atlases in Python and provides a multilingual GUI and a command line for batch packing. It runs locally without an account, license activation, or internet access. There is no fixed limit on the number of assets or pages. Capacity depends on available memory and the selected atlas dimensions.

Use the Language menu to switch between Simplified Chinese, Traditional Chinese, English, Japanese, Spanish, French, German, and Russian. The GUI starts in Simplified Chinese. Switching languages preserves the current project, packing settings, and preview.

Use `--name` (such as `.\dist\gui.exe --name "My Atlas Tool"` or `python gui.py --name "My Atlas Tool"`) to set the application name in the window title. It defaults to TextPacker.

On Windows, drag image files and folders from File Explorer into the main window. You can drop several items together. Images in folders are read recursively and the preview updates automatically.

install uv
cd xxx
>  uv venv

active venv
# macOS / Linux
source .venv/bin/activate

# Windows（PowerShell）
.venv\Scripts\activate

## Getting started

Use Python 3.13 or later and install Pillow.

```powershell
python -m pip install -r requirements.txt
python gui.py
```

Add images or folders on the left and adjust output and layout on the right. The center preview updates automatically. You can browse pages, fit the preview to the window, or view it at 1:1. Select **Export atlas** to save. The GUI defaults to PNG and Cocos2d XML plist (format 3). JSON Hash and JSON Array are also available. **Save project** and **Open project** use .tpack files. Folder-relative paths are preserved in sprite names. If assets share a name, the program reports the conflicting paths. Put the output outside the source folder to avoid including the atlas in the next pack.

## Command line

```powershell
python textpacker.py .\sprites -o .\build\atlas --width 2048 --height 2048 --padding 2 --extrude 1
python textpacker.py --help
```

The CLI trims transparent borders and exports JSON Hash by default. Use `--plist` for XML plist, `--array` for JSON Array, `--no-trim` to keep transparent borders, `--rotate` to allow 90° clockwise rotation, or `--pot` for power-of-two dimensions. Rotation is off by default. Readers should undo it according to `rotated`. The `frame` field describes the rectangle occupied in the PNG. The `spriteSourceSize` and `sourceSize` fields restore the original position and dimensions.

A single page produces `atlas.png` and its `atlas.plist` or `atlas.json`. Multiple pages are numbered starting at `atlas-0`. Export replaces files of the same name. If the new export has fewer pages, remove leftover files manually. Inputs can be PNG, JPEG, WebP, BMP, GIF, TIFF, or TGA. Only the first frame of a multi-frame image is read.

## Splitting atlases

Select **Split atlas**, choose one or more plist or JSON files, and then choose an output folder. The program reads the texture from the same folder using the filename in the metadata. It extracts each rectangle, reverses rotation, and places trimmed sprites on their original transparent canvases. Each sprite becomes a separate PNG, with subfolders from its name preserved. An existing file with the same name causes an error.

```powershell
python textpacker.py .\sprites -o .\build\atlas --plist
python unpacker.py .\build\atlas.plist -o .\extracted
python unpacker.py .\build\atlas-0.json .\build\atlas-1.json -o .\extracted
```

The splitter supports JSON Hash and JSON Array, clockwise rotation, and coordinates that describe the rectangle actually occupied by the sprite. It can also split third-party atlases that follow these conventions.

XML plist export uses the same format 3 sprite fields as the reference bg.plist, including original dimensions, center offsets, and rotation flags. It omits the TexturePacker smartupdate field used for incremental publishing. The splitter reads rectangular atlases in formats 1, 2, and 3.

## Scale variants

In **Image format**, click the gear next to **Scale variants**. Enter scales and filename suffixes such as `1` (empty suffix), `0.5` (`@half`), and `2` (`@2x`), then click **Apply**. Use the selector below the preview to switch variants. Export writes all variants at once. Each variant scales and packs its assets independently, uses the same maximum width and height by default, and creates extra pages as needed. Variant settings are saved in the project.

If the output name contains `{v}`, export replaces it with the variant suffix. Otherwise, it appends the suffix to the filename. Repeat `--variant` on the command line to specify several variants.

```powershell
python textpacker.py .\sprites -o '.\build\atlas{v}' --plist --variant 1 --variant '0.5:@half' --variant '2:@2x'
```

## Settings panel

- **Output files** lets you name data and texture files separately. The texture can be in the same directory as the data file or a subdirectory. Metadata stores a relative path.
- **Image format** supports PNG-32, indexed PNG-8, JPG, BMP, TGA, TIFF, WebP, and DDS. The pixel format controls color quantization and is recorded in metadata. The chosen encoder determines actual channels and bit depth. JPG and BMP export in RGB.
- **Packing** offers Basic, Grid/strip, and MaxRects. Choose a maximum size preset or enter a custom value. Advanced settings let you set width and height independently. Multipack defaults to Off in new GUI projects, which raises an error if sprites exceed one page. Select Auto to export multiple pages. Existing projects use their saved settings.
- **Scale variants** supports presets, reordering, sprite path filters, and per-variant width and height limits. Separate filters with commas. A match on any filter includes the sprite.
- Content protection, Polygon, forced identical layouts, and exports to PVR, PKM, KTX, KTX2, ASTC, and BASIS are currently unavailable.

## Frameworks

Choose an exporter under **Output files → Framework**. The CLI accepts the same names with `--framework`, for example `--framework Unity`.

| Framework | Data file | Import |
| --- | --- | --- |
| cocos2d-x | XML `.plist`, format 3 | Use with the texture file |
| Unity | Text `.tpsheet`, format 40300 | Install TexturePacker Importer and put the data file and PNG with matching base names in `Assets` |
| LayaAir2.0 | JSON-structured `.atlas` | Load as an Atlas resource |
| Godot | JSON-structured `.tpsheet` | Install and enable TexturePacker Importer for your Godot version |
| JSON Hash / JSON Array | `.json` | Generic atlas data |

Unity, LayaAir2.0, and Godot exports disable packing rotation. Unity also preserves transparent borders on scaled sprites. Each page has its own data file. The splitter reads all the formats exported above.

### Compact packing

MaxRects compares atlas dimensions, sprite ordering, and rectangle placement rules. It minimizes the page count first, then the total pixel area. When the area is equal, it favors a shorter longest side. Sprite shapes, extrusion, and size constraints can leave empty space.

In **Packing**, set **Sprite spacing** to 1–10 px and optionally enable **Allow sprite rotation**. Spacing is measured outside the extruded edges. For example, 2 px of spacing and 1 px of extrusion leave at least 4 px between the original sprite edges. Use `--padding 0 --extrude 0` on the command line for a gapless atlas.

## Building the Windows executable

```powershell
pyinstaller -F -w gui.py
```
