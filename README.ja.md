# TextPacker

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · [English](README.en.md) · 日本語 · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

TextPacker は Python 製のテクスチャアトラス作成ツールです。多言語 GUI と一括処理用 CLI を備えています。アカウント、ライセンス認証、インターネット接続は不要です。素材数やページ数に固定の上限はなく、処理できる規模はメモリとアトラスの寸法によって決まります。

「言語」メニューでは簡体字中国語、繁体字中国語、英語、日本語、スペイン語、フランス語、ドイツ語、ロシア語を切り替えられます。初期設定は簡体字中国語です。切り替えてもプロジェクト、設定、プレビューは維持されます。

`--name`（例 `.\dist\gui.exe --name "アトラスツール"` または `python gui.py --name "アトラスツール"`） でウィンドウタイトルのアプリ名を指定できます。既定値は TextPacker です。

Windows ではエクスプローラーから複数の画像やフォルダーをメインウィンドウにドラッグできます。フォルダー内の画像は再帰的に読み込まれ、プレビューが自動更新されます。

## 起動

Python 3.13 以降と Pillow を使用します。

```powershell
python -m pip install -r requirements.txt
python gui.py
```

左側で画像やフォルダーを追加し、右側で出力形式とレイアウトを調整します。中央のプレビューは自動更新され、ページ移動、ウィンドウに合わせた表示、1:1 表示が可能です。「アトラスを書き出す」で保存します。既定は PNG と Cocos2d XML plist（format 3）です。JSON Hash と JSON Array も選択できます。「プロジェクトを保存」と「プロジェクトを開く」は .tpack ファイルを使用します。スプライト名にはフォルダー内の相対パスが残ります。名前が重複すると競合するパスが表示されます。次回の入力にアトラスが混ざらないよう、素材フォルダーの外に出力してください。

## コマンドライン

```powershell
python textpacker.py .\sprites -o .\build\atlas --width 2048 --height 2048 --padding 2 --extrude 1
python textpacker.py --help
```

既定では透明な余白を取り除き、JSON Hash を出力します。`--plist` は XML plist、`--array` は JSON Array、`--no-trim` は余白を保持、`--rotate` は時計回りの 90° 回転を許可、`--pot` は寸法を 2 の累乗にします。回転は既定で無効です。読み込み時に `rotated` に従って回転を戻してください。`frame` は PNG 内で占有する矩形、`spriteSourceSize` と `sourceSize` は元の位置と寸法の復元に使います。

1 ページなら `atlas.png` と `atlas.plist` または `atlas.json` が生成されます。複数ページは `atlas-0` から連番になります。同名ファイルは上書きされ、ページが減った場合は余ったファイルを手動で削除してください。PNG、JPEG、WebP、BMP、GIF、TIFF、TGA に対応し、複数フレーム画像は先頭フレームを読み込みます。

## アトラスの分割

「アトラスを分割」で plist または JSON を選び、出力先を指定します。複数選択できます。メタデータに記載された画像を同じフォルダーから読み込み、矩形を抽出して回転を戻し、元の透明キャンバスに配置します。スプライトは個別の PNG になり、名前に含まれるサブフォルダーを保持します。同名ファイルが出力先にある場合はエラーになります。

```powershell
python textpacker.py .\sprites -o .\build\atlas --plist
python unpacker.py .\build\atlas.plist -o .\extracted
python unpacker.py .\build\atlas-0.json .\build\atlas-1.json -o .\extracted
```

JSON Hash、JSON Array、時計回りの回転、占有矩形の座標に対応します。同じ規約に従う他のツールのアトラスも分割できます。

XML plist は参照ファイル bg.plist と同じ format 3 のフィールドを使い、元の寸法、中心オフセット、回転フラグを記録します。差分出力用の TexturePacker smartupdate フィールドは省略します。分割は format 1、2、3 の矩形アトラスに対応します。

## 倍率バリエーション

「画像形式」の「倍率バリエーション」横の歯車を開き、`1`（接尾辞なし）、`0.5`（`@half`）、`2`（`@2x`）などを入力して「適用」を押します。プレビュー下部で切り替えられ、書き出しは全バリエーションをまとめて行います。各バリエーションは素材を拡大縮小して個別にパッキングし、既定では共通の最大幅と高さを使い、必要に応じてページを分けます。設定はプロジェクトに保存されます。

出力名の `{v}` は接尾辞で置換されます。`{v}` がない場合はファイル名に追加されます。CLI では `--variant` を繰り返し指定できます。

```powershell
python textpacker.py .\sprites -o '.\build\atlas{v}' --plist --variant 1 --variant '0.5:@half' --variant '2:@2x'
```

## 右側の設定

- 「出力ファイル」でデータとテクスチャの名前を個別に指定します。テクスチャはデータと同じフォルダーまたはその下に配置でき、メタデータに相対パスが記録されます。
- 「画像形式」は PNG-32、インデックス PNG-8、JPG、BMP、TGA、TIFF、WebP、DDS に対応します。ピクセル形式は色の量子化に使われ、メタデータに記録されます。チャンネルとビット深度はエンコーダーに従い、JPG と BMP は RGB です。
- 「パッキング」は基本、グリッド／帯、MaxRects に対応します。最大サイズはプリセットまたは任意の値を選べ、詳細設定で幅と高さを個別に指定できます。新規プロジェクトでは複数ページがオフで、1 ページに収まらないとエラーになります。「自動」で複数ページを書き出します。既存プロジェクトは保存済み設定を使います。
- 「倍率バリエーション」にはプリセット、並べ替え、パスフィルター、個別の幅と高さの上限があります。フィルターはコンマで区切り、いずれかに一致するスプライトを含めます。
- コンテンツ保護、Polygon、同一レイアウトの強制、PVR、PKM、KTX、KTX2、ASTC、BASIS の書き出しは未対応です。

## フレームワーク

「出力ファイル → フレームワーク」で選びます。CLI でも `--framework Unity` のように `--framework` に同じ名前を指定できます。

| フレームワーク | データファイル | インポート方法 |
| --- | --- | --- |
| cocos2d-x | XML `.plist`（format 3） | テクスチャと一緒に使用 |
| Unity | テキスト `.tpsheet`（format 40300） | TexturePacker Importer を導入し、同じベース名のデータと PNG を `Assets` に配置 |
| LayaAir2.0 | JSON 構造の `.atlas` | Atlas リソースとして読み込み |
| Godot | JSON 構造の `.tpsheet` | Godot のバージョンに合う TexturePacker Importer を導入して有効化 |
| JSON Hash / JSON Array | `.json` | 汎用アトラスデータ |

Unity、LayaAir2.0、Godot ではパッキング時の回転が無効です。Unity では拡大縮小後の透明な余白も保持します。ページごとにデータファイルがあり、分割ツールは上記の全出力形式に対応します。

### コンパクトなパッキング

MaxRects はアトラスの寸法、スプライトの順序、矩形の配置ルールを比較します。ページ数、総ピクセル面積、最長辺の順に小さいものを優先します。素材形状、縁の拡張、寸法制限によって空白が残る場合があります。

「パッキング」でスプライト間隔を 1～10 px に設定し、回転を許可できます。間隔は拡張した縁の外側で測ります。間隔 2 px、縁の拡張 1 px なら、元のスプライトの間は最低 4 px です。CLI の `--padding 0 --extrude 0` で間隔なしにできます。

## Windows 実行ファイルの作成

```powershell
pyinstaller -F -w gui.py
```
