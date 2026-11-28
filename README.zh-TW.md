# MakeAtlas

[简体中文](README.md) · 繁體中文 · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

圖形介面可透過「語言」選單即時切換簡體中文、繁體中文、English、日本語、Español、Français、Deutsch 和 Русский。啟動時預設使用簡體中文，切換語言會保留目前專案、打包設定和預覽。

用 `--name` 自訂視窗標題中的程式名，例如 `.\dist\gui.exe --name "我的圖集工具"` 或 `python gui.py --name "我的圖集工具"`。預設程式名為 TextPacker。

在 Windows 上，可以從檔案總管將圖片檔案或資料夾拖到主視窗。支援一次拖入多項，資料夾中的圖片會被遞迴讀取並產生預覽。

用 MakeAtlas 製作 PNG 紋理圖集，提供多語言圖形介面和批次打包指令。程式在本機執行，無需帳號、授權或聯網，也不設素材數量和頁數上限。可打包的規模取決於機器記憶體和所選圖集尺寸。

## 啟動

使用 Python 3.13 或更新版本，並安裝 Pillow。

```powershell
python -m pip install -r requirements.txt
python gui.py
```

在左側新增圖片或資料夾，在右側調整輸出格式和版面配置。中間預覽會自動更新，可翻頁、符合視窗大小或以 1:1 查看。點「發佈圖集」儲存。介面預設發佈 PNG 和 Cocos2d XML plist（format 3），也可選 JSON Hash 或 JSON Array。「儲存專案」和「開啟專案」使用本工具的 .tpack 專案檔案。資料夾內的子路徑會保留為精靈名稱。不同素材使用相同名稱時，程式會報錯並列出衝突路徑。建議將輸出放在素材資料夾之外，避免下一次把圖集本身讀作素材。

## 命令列

```powershell
python textpacker.py .\sprites -o .\build\atlas --width 2048 --height 2048 --padding 2 --extrude 1
python textpacker.py --help
```

命令列預設裁剪透明邊並輸出 JSON Hash，加 `--plist` 可輸出 XML plist。可用 `--array` 輸出 JSON Array，`--no-trim` 保留透明邊，`--rotate` 允許順時針旋轉 90°，`--pot` 產生 2 的冪尺寸。旋轉預設關閉。開啟后，讀取方應根據 `rotated` 反向旋轉采樣結果。`frame` 表示精靈在 PNG 中實際占用的矩形，`spriteSourceSize` 和 `sourceSize` 用于恢復裁剪前的位置與尺寸。

單頁產生 `atlas.png` 和對應的 `atlas.plist` 或 `atlas.json`，多頁從 `atlas-0` 開始編號。重新匯出會替換同名輸出，舊頁數多于新頁數時需要手動清理舊檔案。輸入支援 PNG、JPEG、WebP、BMP、GIF、TIFF 和 TGA。多幀圖片讀取首幀。

## 拆分圖集

點擊「拆分圖集」，選擇一個或多個 plist 或 JSON 檔案，再選擇輸出目錄。圖集圖片按元資料中的檔名從同一目錄讀取。程式根據座標拆分、反轉旋轉，並把裁剪后的精靈放回原始透明畫布。每個精靈輸出為獨立 PNG，保留名稱中的子目錄。輸出目錄中出現同名檔案時會報錯。

```powershell
python textpacker.py .\sprites -o .\build\atlas --plist
python unpacker.py .\build\atlas.plist -o .\extracted
python unpacker.py .\build\atlas-0.json .\build\atlas-1.json -o .\extracted
```

拆分支援 JSON Hash 和 JSON Array，以及順時針旋轉、實際占用矩形的座標約定。使用相同約定的第三方圖集也可拆分。

XML plist 匯出採用與參考 bg.plist 相同的 format 3 精靈字段，保留原圖尺寸、中心偏移和旋轉標記。增量發佈專用的 TexturePacker smartupdate 字段省略。拆分可讀取 format 1、2、3 的矩形圖集。

## 縮放變體

在右側「圖片格式」點擊「縮放變體」旁的齒輪。新增倍率和檔名后綴，例如 `1`（空后綴）、`0.5`（`@half`）、`2`（`@2x`），再點「套用」。預覽底部可切換變體，發佈時一次匯出全部變體。每個變體縮放素材后獨立打包，使用相同的最大寬高，並按需分頁。變體設定會儲存在專案里。

若輸出名包含 `{v}`，發佈時會在該位置替換為變體后綴，否則將后綴追加到檔名。命令列可重復傳入 `--variant`。

```powershell
python textpacker.py .\sprites -o '.\build\atlas{v}' --plist --variant 1 --variant '0.5:@half' --variant '2:@2x'
```

## 右側設定

- 「輸出檔案」可分別設定資料和紋理檔名。紋理檔案可放在資料檔案的同一目錄或子目錄，元資料會記錄相對路徑。
- 「圖片格式」支援 PNG-32、索引 PNG-8、JPG、BMP、TGA、TIFF、WebP、DDS。像素格式設定可用于顏色量化，並寫入元資料；實際檔案的色彩通道和位元深度遵循所選編碼器。JPG、BMP 匯出為 RGB。
- 「打包」支援基本、網格／條帶和 MaxRects。最大尺寸可選擇預設或輸入自訂值；進階設定可分別修改寬和高。多檔打包為 Off 時超出單頁會報錯，選擇自動可發佈多頁。介面新專案預設 Off，已有專案沿用儲存的設定。
- 「縮放變體」支援預設、排序、精靈路徑篩選和每個變體獨立的寬高上限。多個篩選詞用逗號分隔，匹配任意一項即納入該變體。
- 目前未實現內容保護、Polygon、強制相同的版面配置，以及 PVR、PKM、KTX、KTX2、ASTC 和 BASIS 匯出。

## 框架

在右側「輸出檔案 → 框架」選擇匯出器。命令列可用 `--framework` 指定同一名稱，例如 `--framework Unity`。

| 框架 | 資料檔案 | 匯入方式 |
| --- | --- | --- |
| cocos2d-x | XML `.plist`，format 3 | 搭配紋理檔案使用 |
| Unity | 文本 `.tpsheet`，format 40300 | 安裝 TexturePacker Importer，將同名資料檔案和 PNG 放入 `Assets` |
| LayaAir2.0 | JSON 結構的 `.atlas` | 按 Atlas 資源加載 |
| Godot | JSON 結構的 `.tpsheet` | 安裝並啟用對應 Godot 版本的 TexturePacker Importer |
| JSON Hash / JSON Array | `.json` | 通用圖集資料 |

Unity、LayaAir2.0、Godot 匯出禁用打包旋轉。Unity 另保留縮放后精靈的透明邊。啟用分頁時，每頁各有一份資料檔案。拆分工具支援讀取本程式輸出的以上格式。

### 緊湊打包

MaxRects 會比較不同的可用寬高、精靈順序和矩形放置規則。優先減少頁數，再減少所有圖集的總像素面積，面積相同時優先選擇最長邊較短的版面配置。素材形狀、邊緣擴展和尺寸約束可能留下空白。

右側「打包」可設定 1–10 px 的「精靈間距」和「允許精靈旋轉」。間隔位于邊緣延伸邊緣之外，例如間隔為 2 px、邊緣延伸為 1 px 時，相鄰精靈正文之間至少相隔 4 px。命令列仍可用 `--padding 0 --extrude 0` 產生無間隔的圖集。

## 打包 Windows 執行檔

```powershell
pyinstaller -F -w gui.py
```
