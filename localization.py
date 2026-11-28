"""TextPacker interface translations."""

LANGUAGES = {
    "zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English", "ja": "日本語",
    "es": "Español", "fr": "Français", "de": "Deutsch", "ru": "Русский",
}

# Simplified Chinese | Traditional Chinese | English | Japanese | Spanish | French | German | Russian
_ROWS = r"""纹理图集打包|紋理圖集打包|Texture atlas packer|テクスチャアトラス作成|Empaquetador de atlas|Créateur d’atlas de textures|Texturatlas-Packer|Упаковщик атласов текстур
语言|語言|Language|言語|Idioma|Langue|Sprache|Язык
文件|檔案|File|ファイル|Archivo|Fichier|Datei|Файл
打开项目|開啟專案|Open project|プロジェクトを開く|Abrir proyecto|Ouvrir le projet|Projekt öffnen|Открыть проект
保存项目|儲存專案|Save project|プロジェクトを保存|Guardar proyecto|Enregistrer le projet|Projekt speichern|Сохранить проект
发布图集|發佈圖集|Export atlas|アトラスを書き出す|Exportar atlas|Exporter l’atlas|Atlas exportieren|Экспорт атласа
拆分图集|拆分圖集|Split atlas|アトラスを分割|Dividir atlas|Découper l’atlas|Atlas zerlegen|Разделить атлас
退出|結束|Exit|終了|Salir|Quitter|Beenden|Выход
添加图片|新增圖片|Add images|画像を追加|Añadir imágenes|Ajouter des images|Bilder hinzufügen|Добавить изображения
添加文件夹|新增資料夾|Add folder|フォルダーを追加|Añadir carpeta|Ajouter un dossier|Ordner hinzufügen|Добавить папку
移除所选|移除所選|Remove selected|選択項目を除去|Quitar selección|Retirer la sélection|Auswahl entfernen|Удалить выбранное
清空|清空|Clear|すべて消去|Vaciar|Tout retirer|Leeren|Очистить
生成预览|產生預覽|Generate preview|プレビューを生成|Generar vista previa|Générer l’aperçu|Vorschau erstellen|Создать предпросмотр
素材路径（文件夹会递归读取）|素材路徑（會讀取子資料夾）|Source paths (includes subfolders)|素材パス（サブフォルダーを含む）|Rutas de origen (incluye subcarpetas)|Sources (sous-dossiers inclus)|Quellpfade (mit Unterordnern)|Пути к ресурсам (с подпапками)
设置|設定|Settings|設定|Ajustes|Paramètres|Einstellungen|Настройки
输出文件|輸出檔案|Output files|出力ファイル|Archivos de salida|Fichiers de sortie|Ausgabedateien|Выходные файлы
框架|框架|Framework|フレームワーク|Framework|Framework|Framework|Фреймворк
数据文件|資料檔案|Data file|データファイル|Archivo de datos|Fichier de données|Datendatei|Файл данных
纹理文件|紋理檔案|Texture file|テクスチャファイル|Archivo de textura|Fichier de texture|Texturdatei|Файл текстуры
内容保护|內容保護|Content protection|コンテンツ保護|Protección de contenido|Protection du contenu|Inhaltsschutz|Защита содержимого
图片格式|圖片格式|Image format|画像形式|Formato de imagen|Format d’image|Bildformat|Формат изображения
纹理格式|紋理格式|Texture format|テクスチャ形式|Formato de textura|Format de texture|Texturformat|Формат текстуры
像素格式|像素格式|Pixel format|ピクセル形式|Formato de píxel|Format de pixel|Pixelformat|Формат пикселей
缩放变体|縮放變體|Scale variants|倍率バリエーション|Variantes de escala|Variantes d’échelle|Skalierungsvarianten|Варианты масштаба
原尺寸|原始尺寸|Original size|元のサイズ|Tamaño original|Taille d’origine|Originalgröße|Исходный размер
打包|打包|Packing|パッキング|Empaquetado|Empaquetage|Packen|Упаковка
算法|演算法|Algorithm|アルゴリズム|Algoritmo|Algorithme|Algorithmus|Алгоритм
基本|基本|Basic|基本|Básico|Basique|Einfach|Базовый
网格/条带|網格／條帶|Grid/strip|グリッド／帯|Cuadrícula/tira|Grille/bande|Raster/Streifen|Сетка/полоса
未支持|不支援|unsupported|未対応|no compatible|non pris en charge|nicht unterstützt|не поддерживается
最大尺寸|最大尺寸|Maximum size|最大サイズ|Tamaño máximo|Taille maximale|Maximale Größe|Максимальный размер
修剪模式|修剪模式|Trim mode|トリミングモード|Modo de recorte|Mode de rognage|Zuschnittmodus|Режим обрезки
无|無|None|なし|Ninguno|Aucun|Kein|Нет
修剪|修剪|Trim|トリミング|Recortar bordes|Rogner|Ränder entfernen|Убрать поля
裁剪|裁切|Crop|切り抜き|Cortar|Découper|Zuschneiden|Вырезать
多文件打包|多檔打包|Multipack|複数ページ|Varios archivos|Plusieurs pages|Mehrseitiger Atlas|Несколько страниц
Off|關閉|Off|オフ|Desactivado|Désactivé|Aus|Выкл.
自动|自動|Auto|自動|Automático|Automatique|Automatisch|Авто
挤出|邊緣延伸|Extrude|縁の拡張|Extrusión|Extrusion|Randextrusion|Расширение краёв
精灵间隔|精靈間距|Sprite spacing|スプライト間隔|Espacio entre sprites|Espacement des sprites|Sprite-Abstand|Интервал между спрайтами
允许精灵旋转|允許旋轉精靈|Allow sprite rotation|スプライトの回転を許可|Permitir rotación|Autoriser la rotation|Sprite-Drehung erlauben|Разрешить поворот спрайтов
高级设置|進階設定|Advanced settings|詳細設定|Ajustes avanzados|Paramètres avancés|Erweiterte Einstellungen|Дополнительные настройки
最大宽度|最大寬度|Maximum width|最大幅|Ancho máximo|Largeur maximale|Maximale Breite|Максимальная ширина
最大高度|最大高度|Maximum height|最大高さ|Alto máximo|Hauteur maximale|Maximale Höhe|Максимальная высота
2 的幂尺寸|2 的冪次尺寸|Power-of-two dimensions|サイズを2の累乗にする|Dimensiones de potencia de dos|Dimensions en puissances de deux|Abmessungen als Zweierpotenzen|Размеры — степени двойки
上一页|上一頁|Previous|前のページ|Anterior|Précédent|Zurück|Назад
下一页|下一頁|Next|次のページ|Siguiente|Suivant|Weiter|Далее
适合窗口|符合視窗|Fit window|ウィンドウに合わせる|Ajustar a ventana|Ajuster à la fenêtre|Ans Fenster anpassen|Вписать в окно
添加图片或文件夹后生成预览。|新增圖片或資料夾後產生預覽。|Add images or folders to generate a preview.|画像またはフォルダーを追加してプレビューを生成します。|Añade imágenes o carpetas para generar una vista previa.|Ajoutez des images ou des dossiers pour générer un aperçu.|Bilder oder Ordner für eine Vorschau hinzufügen.|Добавьте изображения или папки для предпросмотра.
当前纹理格式需要专用编码器。|目前的紋理格式需要專用編碼器。|This texture format requires a dedicated encoder.|このテクスチャ形式には専用エンコーダーが必要です。|Este formato de textura requiere un codificador específico.|Ce format de texture nécessite un encodeur dédié.|Dieses Texturformat benötigt einen speziellen Encoder.|Для этого формата текстуры нужен специальный кодировщик.
选择数据文件|選擇資料檔案|Choose data file|データファイルを選択|Elegir archivo de datos|Choisir le fichier de données|Datendatei auswählen|Выберите файл данных
选择纹理文件|選擇紋理檔案|Choose texture file|テクスチャファイルを選択|Elegir archivo de textura|Choisir le fichier de texture|Texturdatei auswählen|Выберите файл текстуры
{count} 个变体|變體數：{count}|Variants: {count}|バリエーション数：{count}|Variantes: {count}|Variantes : {count}|Varianten: {count}|Вариантов: {count}
预设|預設|Preset|プリセット|Preajuste|Préréglage|Vorlage|Предустановка
没有缩放变体|無縮放變體|No scale variants|倍率バリエーションなし|Sin variantes de escala|Sans variantes d’échelle|Keine Skalierungsvarianten|Без вариантов масштаба
应用预设|套用預設|Apply preset|プリセットを適用|Aplicar preajuste|Appliquer le préréglage|Vorlage anwenden|Применить предустановку
变体名称|變體名稱|Variant name|バリエーション名|Nombre de variante|Nom de variante|Variantenname|Имя варианта
缩放|縮放|Scale|倍率|Escala|Échelle|Skalierung|Масштаб
精灵过滤器|精靈篩選器|Sprite filter|スプライトフィルター|Filtro de sprites|Filtre de sprites|Sprite-Filter|Фильтр спрайтов
最大纹理大小|最大紋理尺寸|Max texture size|最大テクスチャサイズ|Tamaño máx. de textura|Taille max. de texture|Max. Texturgröße|Макс. размер текстуры
上移|上移|Up|上へ|Subir|Monter|Nach oben|Вверх
下移|下移|Down|下へ|Bajar|Descendre|Nach unten|Вниз
删除|刪除|Delete|削除|Eliminar|Supprimer|Löschen|Удалить
倍率和变体名称不能含逗号或冒号。|倍率和變體名稱不可包含逗號或冒號。|Scale and variant names cannot contain commas or colons.|倍率と名前にコンマやコロンは使えません。|La escala y el nombre no pueden contener comas ni dos puntos.|L’échelle et le nom ne peuvent contenir ni virgule ni deux-points.|Skalierung und Name dürfen keine Kommas oder Doppelpunkte enthalten.|Масштаб и имя не могут содержать запятые или двоеточия.
最大纹理尺寸必须是正整数。|最大紋理尺寸必須是正整數。|Maximum texture dimensions must be positive integers.|最大テクスチャサイズには正の整数を指定してください。|Las dimensiones máximas deben ser enteros positivos.|Les dimensions maximales doivent être des entiers positifs.|Maximale Texturabmessungen müssen positive Ganzzahlen sein.|Максимальные размеры текстуры должны быть положительными целыми числами.
添加|新增|Add|追加|Añadir|Ajouter|Hinzufügen|Добавить
关闭|關閉|Close|閉じる|Cerrar|Fermer|Schließen|Закрыть
应用|套用|Apply|適用|Aplicar|Appliquer|Anwenden|Применить
过滤器按精灵路径匹配，可用逗号分隔。尺寸留空时使用主面板设置。|依精靈路徑篩選，可用逗號分隔。尺寸留空時採用主面板設定。|Filters match sprite paths and can be comma-separated. Blank dimensions use the main settings.|パスで絞り込みます。複数指定はコンマ区切りです。サイズが空欄ならメイン設定を使います。|Separa los filtros de ruta con comas. Si dejas las dimensiones vacías, se usan los ajustes principales.|Séparez les filtres de chemin par des virgules. Laissez les dimensions vides pour utiliser les réglages principaux.|Pfadfilter mit Kommas trennen. Leere Größenfelder übernehmen die Haupteinstellungen.|Разделяйте фильтры путей запятыми. Пустые размеры берутся из основных настроек.
强制相同的布局（未支持）|強制使用相同版面配置（不支援）|Force identical layout (unsupported)|同一レイアウトを強制（未対応）|Forzar diseño idéntico (no compatible)|Forcer la même disposition (non pris en charge)|Gleiches Layout erzwingen (nicht unterstützt)|Одинаковая компоновка (не поддерживается)
尺寸、间距和边缘扩展必须为整数。|尺寸、間距與邊緣延伸必須是整數。|Dimensions, spacing and extrusion must be integers.|サイズ、間隔、縁の拡張は整数で指定してください。|Las dimensiones, el espaciado y la extrusión deben ser enteros.|Les dimensions, l’espacement et l’extrusion doivent être des entiers.|Abmessungen, Abstand und Randextrusion müssen Ganzzahlen sein.|Размеры, интервал и расширение краёв должны быть целыми числами.
TextPacker 项目|TextPacker 專案|TextPacker project|TextPacker プロジェクト|Proyecto de TextPacker|Projet TextPacker|TextPacker-Projekt|Проект TextPacker
无法打开项目|無法開啟專案|Cannot open project|プロジェクトを開けません|No se puede abrir el proyecto|Impossible d’ouvrir le projet|Projekt konnte nicht geöffnet werden|Не удалось открыть проект
项目已保存到 {filename}|專案已儲存至 {filename}|Project saved to {filename}|プロジェクトを {filename} に保存しました|Proyecto guardado en {filename}|Projet enregistré dans {filename}|Projekt gespeichert unter {filename}|Проект сохранён в {filename}
无法保存项目|無法儲存專案|Cannot save project|プロジェクトを保存できません|No se puede guardar el proyecto|Impossible d’enregistrer le projet|Projekt konnte nicht gespeichert werden|Не удалось сохранить проект
图片|圖片|Images|画像|Imágenes|Images|Bilder|Изображения
所有文件|所有檔案|All files|すべてのファイル|Todos los archivos|Tous les fichiers|Alle Dateien|Все файлы
选择图集数据文件（可多选）|選擇圖集資料檔案（可複選）|Select atlas data files|アトラスデータを選択（複数可）|Seleccionar archivos de datos del atlas|Sélectionner les fichiers de données d’atlas|Atlas-Datendateien auswählen|Выберите файлы данных атласа
图集数据|圖集資料|Atlas data|アトラスデータ|Datos de atlas|Données d’atlas|Atlas-Daten|Данные атласа
选择拆分输出目录|選擇拆分輸出目錄|Choose output folder for sprites|分割画像の出力先を選択|Elegir carpeta de salida de sprites|Choisir le dossier de sortie des sprites|Ausgabeordner für Sprites auswählen|Выберите папку для спрайтов
已拆分 {count} 张图片到 {destination}|已拆分 {count} 張圖片至 {destination}|Images extracted: {count}. Output: {destination}|{count} 枚の画像を {destination} に出力しました|Imágenes extraídas: {count}. Destino: {destination}|Images extraites : {count}. Destination : {destination}|Extrahierte Bilder: {count}. Ziel: {destination}|Извлечено изображений: {count}. Папка: {destination}
参数错误|參數錯誤|Invalid settings|設定エラー|Ajustes no válidos|Paramètres invalides|Ungültige Einstellungen|Неверные параметры
已导出 {count} 个文件到 {destination}|已匯出 {count} 個檔案至 {destination}|Files exported: {count}. Output: {destination}|{count} 個のファイルを {destination} に出力しました|Archivos exportados: {count}. Destino: {destination}|Fichiers exportés : {count}. Destination : {destination}|Exportierte Dateien: {count}. Ziel: {destination}|Экспортировано файлов: {count}. Папка: {destination}
拆分完成|拆分完成|Atlas split complete|分割完了|División completada|Découpage terminé|Atlas erfolgreich zerlegt|Разделение завершено
发布成功|發佈成功|Export complete|書き出し完了|Exportación completada|Exportation terminée|Export abgeschlossen|Экспорт завершён
已生成文件：{count}|已產生檔案：{count}|Files generated: {count}|生成ファイル数：{count}|Archivos generados: {count}|Fichiers générés : {count}|Erstellte Dateien: {count}|Создано файлов: {count}
已生成 {variants} 个变体，共 {pages} 页。|已產生 {variants} 個變體，共 {pages} 頁。|Preview ready. Variants: {variants}, pages: {pages}.|プレビューを生成しました。バリエーション数：{variants}、ページ数：{pages}。|Vista previa lista. Variantes: {variants}, páginas: {pages}.|Aperçu prêt. Variantes : {variants}, pages : {pages}.|Vorschau fertig. Varianten: {variants}, Seiten: {pages}.|Предпросмотр готов. Вариантов: {variants}, страниц: {pages}.
正在处理图片…|正在處理圖片…|Processing images…|画像を処理中…|Procesando imágenes…|Traitement des images…|Bilder werden verarbeitet…|Обработка изображений…
处理失败|處理失敗|Processing failed|処理に失敗しました|Error de procesamiento|Échec du traitement|Verarbeitung fehlgeschlagen|Ошибка обработки
参数错误：{detail}|參數錯誤：{detail}|Invalid settings: {detail}|設定エラー：{detail}|Ajustes no válidos: {detail}|Paramètres invalides : {detail}|Ungültige Einstellungen: {detail}|Неверные параметры: {detail}
处理失败：{detail}|處理失敗：{detail}|Processing failed: {detail}|処理に失敗しました：{detail}|Error de procesamiento: {detail}|Échec du traitement : {detail}|Verarbeitung fehlgeschlagen: {detail}|Ошибка обработки: {detail}
无效的缩放倍率：{0!r}|無效的縮放倍率：{0!r}|Invalid scale factor: {0!r}|無効な倍率：{0!r}|Factor de escala no válido: {0!r}|Facteur d’échelle invalide : {0!r}|Ungültiger Skalierungsfaktor: {0!r}|Недопустимый масштаб: {0!r}
缩放倍率必须为正数：{0!r}|縮放倍率必須為正數：{0!r}|Scale factor must be positive: {0!r}|倍率は正の数にしてください：{0!r}|El factor de escala debe ser positivo: {0!r}|Le facteur d’échelle doit être positif : {0!r}|Der Skalierungsfaktor muss positiv sein: {0!r}|Масштаб должен быть положительным: {0!r}
无效的变体后缀：{0!r}|無效的變體後綴：{0!r}|Invalid variant suffix: {0!r}|無効なバリエーション接尾辞：{0!r}|Sufijo de variante no válido: {0!r}|Suffixe de variante invalide : {0!r}|Ungültiges Variantensuffix: {0!r}|Недопустимый суффикс варианта: {0!r}
变体后缀重复：{0!r}|變體後綴重複：{0!r}|Duplicate variant suffix: {0!r}|バリエーション接尾辞が重複しています：{0!r}|Sufijo de variante duplicado: {0!r}|Suffixe de variante en double : {0!r}|Doppeltes Variantensuffix: {0!r}|Повторяющийся суффикс варианта: {0!r}
变体 {0} 的过滤器未匹配任何精灵。|變體 {0} 的篩選條件未符合任何精靈。|The filter for variant {0} matched no sprites.|バリエーション {0} のフィルターに一致するスプライトがありません。|El filtro de la variante {0} no coincide con ningún sprite.|Le filtre de la variante {0} ne correspond à aucun sprite.|Der Filter für Variante {0} passt auf kein Sprite.|Фильтр варианта {0} не нашёл спрайтов.
路径不存在：{0}|路徑不存在：{0}|Path does not exist: {0}|パスが存在しません：{0}|La ruta no existe: {0}|Le chemin n’existe pas : {0}|Pfad existiert nicht: {0}|Путь не существует: {0}
精灵名称重复：{0}\n{1}\n{2}|精靈名稱重複：{0}\n{1}\n{2}|Duplicate sprite name: {0}\n{1}\n{2}|スプライト名が重複しています：{0}\n{1}\n{2}|Nombre de sprite duplicado: {0}\n{1}\n{2}|Nom de sprite en double : {0}\n{1}\n{2}|Doppelter Sprite-Name: {0}\n{1}\n{2}|Повторяющееся имя спрайта: {0}\n{1}\n{2}
没有找到支持的图片。|找不到支援的圖片。|No supported images found.|対応画像が見つかりません。|No se encontraron imágenes compatibles.|Aucune image compatible trouvée.|Keine unterstützten Bilder gefunden.|Поддерживаемые изображения не найдены.
无法读取图片：{0}\n{1}|無法讀取圖片：{0}\n{1}|Cannot read image: {0}\n{1}|画像を読み込めません：{0}\n{1}|No se puede leer la imagen: {0}\n{1}|Impossible de lire l’image : {0}\n{1}|Bild kann nicht gelesen werden: {0}\n{1}|Не удалось прочитать изображение: {0}\n{1}
缩放后的图片尺寸超出 Pillow 支持范围：{0}|縮放後的圖片尺寸超出 Pillow 支援範圍：{0}|Scaled image dimensions exceed Pillow limits: {0}|拡大縮小後の画像が Pillow の上限を超えています：{0}|La imagen escalada supera los límites de Pillow: {0}|L’image redimensionnée dépasse les limites de Pillow : {0}|Skalierte Bildgröße überschreitet Pillow-Grenzen: {0}|Размер после масштабирования превышает пределы Pillow: {0}
Polygon 需要多边形网格打包，当前版本未实现。|此版本尚未實作 Polygon 多邊形網格打包。|Polygon mesh packing is unavailable in this version.|このバージョンはポリゴンメッシュパッキングに対応していません。|Esta versión no admite el empaquetado de mallas poligonales.|Cette version ne gère pas l’empaquetage des maillages polygonaux.|Diese Version unterstützt kein Polygon-Mesh-Packing.|Эта версия не поддерживает упаковку полигональных сеток.
{0} 需要专用纹理编码器，当前版本不可导出。|{0} 需要專用紋理編碼器，此版本無法匯出。|Exporting {0} requires a dedicated texture encoder.|{0} の書き出しには専用エンコーダーが必要です。|Exportar {0} requiere un codificador de textura específico.|L’export de {0} nécessite un encodeur de texture dédié.|Der Export von {0} benötigt einen speziellen Texturencoder.|Для экспорта {0} нужен специальный кодировщик текстур.
未知像素格式：{0}|未知像素格式：{0}|Unknown pixel format: {0}|不明なピクセル形式：{0}|Formato de píxel desconocido: {0}|Format de pixel inconnu : {0}|Unbekanntes Pixelformat: {0}|Неизвестный формат пикселей: {0}
最大宽高必须为正数，间距和边缘扩展必须为非负数。|最大寬高必須為正數，間距和邊緣延伸不得為負數。|Maximum dimensions must be positive. Spacing and extrusion must be nonnegative.|最大幅と高さは正数、間隔と縁の拡張は0以上にしてください。|Las dimensiones máximas deben ser positivas. El espaciado y la extrusión no pueden ser negativos.|Les dimensions maximales doivent être positives. L’espacement et l’extrusion doivent être positifs ou nuls.|Maximalmaße müssen positiv sein. Abstand und Randextrusion dürfen nicht negativ sein.|Максимальные размеры должны быть положительными, а интервал и расширение краёв — неотрицательными.
精灵（含边缘扩展）超出图集尺寸：{0}（{1} × {2}）|精靈（含邊緣延伸）超出圖集尺寸：{0}（{1} × {2}）|Sprite with extrusion exceeds atlas size: {0} ({1} × {2})|縁の拡張を含むスプライトがアトラスに収まりません：{0}（{1} × {2}）|El sprite con extrusión supera el tamaño del atlas: {0} ({1} × {2})|Le sprite avec extrusion dépasse la taille de l’atlas : {0} ({1} × {2})|Sprite mit Randextrusion ist größer als der Atlas: {0} ({1} × {2})|Спрайт с расширением краёв больше атласа: {0} ({1} × {2})
精灵无法放入一张图集，请增大最大尺寸或启用自动多文件打包。|精靈無法放入單張圖集，請增大最大尺寸或啟用自動多檔打包。|Sprites do not fit on one page. Increase the maximum size or enable automatic multipack.|スプライトが1ページに収まりません。最大サイズを増やすか複数ページを自動にしてください。|Los sprites no caben en una página. Aumenta el tamaño máximo o activa el empaquetado automático en varios archivos.|Les sprites ne tiennent pas sur une page. Augmentez la taille maximale ou activez le mode multipage automatique.|Die Sprites passen nicht auf eine Seite. Maximale Größe erhöhen oder automatische Mehrseitigkeit aktivieren.|Спрайты не помещаются на одной странице. Увеличьте максимальный размер или включите автоматическую разбивку.
变体的输出文件名为空。|變體的輸出檔名為空。|The variant output filename is empty.|バリエーションの出力ファイル名が空です。|El nombre del archivo de salida de la variante está vacío.|Le nom du fichier de sortie de la variante est vide.|Der Ausgabedateiname der Variante ist leer.|Имя выходного файла варианта пустое.
Unity 的纹理文件和 .tpsheet 必须同目录且同名。|Unity 的紋理檔和 .tpsheet 必須位於同一資料夾且同名。|Unity texture and .tpsheet files must share a directory and base name.|Unity のテクスチャと .tpsheet は同じフォルダーとベース名を使用してください。|Los archivos de textura y .tpsheet de Unity deben compartir carpeta y nombre base.|Les fichiers de texture et .tpsheet de Unity doivent partager le dossier et le nom de base.|Unity-Textur und .tpsheet benötigen denselben Ordner und Basisnamen.|Текстура Unity и файл .tpsheet должны иметь общую папку и одинаковое базовое имя.
纹理文件必须位于数据文件所在目录或其子目录。|紋理檔必須位於資料檔的資料夾或其子資料夾。|The texture must be in the data file’s directory or a subdirectory.|テクスチャはデータファイルと同じフォルダーかその下に置いてください。|La textura debe estar en la carpeta del archivo de datos o en una subcarpeta.|La texture doit se trouver dans le dossier du fichier de données ou un sous-dossier.|Die Textur muss im Ordner der Datendatei oder einem Unterordner liegen.|Текстура должна находиться в папке файла данных или в её подпапке.
变体后缀与分页编号产生了同名文件，请修改变体后缀。|變體後綴與頁碼產生同名檔案，請修改變體後綴。|Variant suffixes and page numbers create duplicate filenames. Change the suffixes.|接尾辞とページ番号が重複ファイル名を作ります。接尾辞を変更してください。|Los sufijos y números de página generan nombres duplicados. Cambia los sufijos.|Les suffixes et numéros de page créent des doublons. Modifiez les suffixes.|Suffixe und Seitennummern erzeugen doppelte Dateinamen. Suffixe ändern.|Суффиксы и номера страниц создают одинаковые имена файлов. Измените суффиксы.
导出会覆盖源图片，请更换输出路径：{0}|匯出會覆寫來源圖片，請變更輸出路徑：{0}|Export would overwrite a source image. Choose a different path: {0}|元画像が上書きされます。出力先を変更してください：{0}|La exportación sobrescribiría una imagen de origen. Cambia la ruta: {0}|L’export écraserait une image source. Changez le chemin : {0}|Der Export würde ein Quellbild überschreiben. Anderen Pfad wählen: {0}|Экспорт перезапишет исходное изображение. Выберите другой путь: {0}
导出路径已被目录占用：{0}|匯出路徑已被資料夾占用：{0}|A directory already exists at the export path: {0}|出力先にフォルダーが存在します：{0}|Ya existe una carpeta en la ruta de exportación: {0}|Un dossier existe déjà au chemin d’export : {0}|Am Exportpfad existiert bereits ein Ordner: {0}|По пути экспорта уже существует папка: {0}
LayaAir 的纹理文件名不能含逗号。|LayaAir 的紋理檔名不可包含逗號。|LayaAir texture filenames cannot contain commas.|LayaAir のテクスチャファイル名にコンマは使えません。|Los nombres de textura de LayaAir no pueden contener comas.|Les noms de texture LayaAir ne peuvent pas contenir de virgule.|LayaAir-Texturdateinamen dürfen keine Kommas enthalten.|Имена файлов текстур LayaAir не могут содержать запятые.
Unity 精灵名称含有 .tpsheet 保留字符：{0!r}|Unity 精靈名稱含有 .tpsheet 保留字元：{0!r}|Unity sprite name contains reserved .tpsheet characters: {0!r}|Unity のスプライト名に .tpsheet の予約文字があります：{0!r}|El nombre de sprite de Unity contiene caracteres reservados de .tpsheet: {0!r}|Le nom du sprite Unity contient des caractères réservés par .tpsheet : {0!r}|Unity-Sprite-Name enthält reservierte .tpsheet-Zeichen: {0!r}|Имя спрайта Unity содержит зарезервированные символы .tpsheet: {0!r}
Unity 精灵去掉扩展名后重名：{0}|Unity 精靈移除副檔名後重名：{0}|Duplicate Unity sprite name without extension: {0}|拡張子を除いた Unity のスプライト名が重複しています：{0}|Nombre de sprite de Unity duplicado sin extensión: {0}|Nom de sprite Unity en double sans extension : {0}|Doppelter Unity-Sprite-Name ohne Dateiendung: {0}|Повторяющееся имя спрайта Unity без расширения: {0}
无效的图集页编号：{0}|無效的圖集頁碼：{0}|Invalid atlas page number: {0}|無効なアトラスページ番号：{0}|Número de página de atlas no válido: {0}|Numéro de page d’atlas invalide : {0}|Ungültige Atlasseitennummer: {0}|Недопустимый номер страницы атласа: {0}
无效的图集路径：{0!r}|無效的圖集路徑：{0!r}|Invalid atlas path: {0!r}|無効なアトラスパス：{0!r}|Ruta de atlas no válida: {0!r}|Chemin d’atlas invalide : {0!r}|Ungültiger Atlaspfad: {0!r}|Недопустимый путь атласа: {0!r}
路径超出目录：{0!r}|路徑超出資料夾：{0!r}|Path escapes its directory: {0!r}|パスがフォルダーの外を指しています：{0!r}|La ruta sale de su carpeta: {0!r}|Le chemin sort de son dossier : {0!r}|Pfad liegt außerhalb des Ordners: {0!r}|Путь выходит за пределы папки: {0!r}
图集中存在无效的坐标或尺寸：{0}|圖集中有無效的座標或尺寸：{0}|The atlas contains invalid coordinates or dimensions: {0}|アトラスに無効な座標またはサイズがあります：{0}|El atlas contiene coordenadas o dimensiones no válidas: {0}|L’atlas contient des coordonnées ou dimensions invalides : {0}|Der Atlas enthält ungültige Koordinaten oder Abmessungen: {0}|Атлас содержит недопустимые координаты или размеры: {0}
精灵矩形超出图集边界。|精靈矩形超出圖集邊界。|Sprite rectangle extends beyond the atlas.|スプライトの矩形がアトラスの境界を超えています。|El rectángulo del sprite rebasa los límites del atlas.|Le rectangle du sprite dépasse les limites de l’atlas.|Das Sprite-Rechteck reicht über den Atlas hinaus.|Прямоугольник спрайта выходит за границы атласа.
裁剪尺寸或偏移与原图尺寸不一致。|裁切尺寸或偏移與原圖尺寸不符。|Crop size or offset does not match the original image dimensions.|切り抜きサイズまたはオフセットが元画像の寸法と一致しません。|El tamaño o desplazamiento del recorte no coincide con la imagen original.|La taille ou le décalage du découpage ne correspond pas à l’image d’origine.|Zuschnittgröße oder Versatz passt nicht zu den Originalmaßen.|Размер или смещение обрезки не соответствует размерам исходного изображения.
输出路径已存在或重复：{0}|輸出路徑已存在或重複：{0}|Output path already exists or is duplicated: {0}|出力パスが既に存在するか重複しています：{0}|La ruta de salida ya existe o está duplicada: {0}|Le chemin de sortie existe déjà ou est en double : {0}|Ausgabepfad existiert bereits oder ist doppelt: {0}|Выходной путь уже существует или повторяется: {0}
无法拆分 {0}：{1}|無法拆分 {0}：{1}|Cannot split {0}: {1}|{0} を分割できません：{1}|No se puede dividir {0}: {1}|Impossible de découper {0} : {1}|{0} kann nicht zerlegt werden: {1}|Не удалось разделить {0}: {1}
图集数据内没有精灵。|圖集資料中沒有精靈。|The atlas data contains no sprites.|アトラスデータにスプライトがありません。|Los datos del atlas no contienen sprites.|Les données d’atlas ne contiennent aucun sprite.|Die Atlasdaten enthalten keine Sprites.|В данных атласа нет спрайтов.
精灵名称与输出目录冲突：{0}|精靈名稱與輸出資料夾衝突：{0}|Sprite name conflicts with an output directory: {0}|スプライト名が出力フォルダーと競合しています：{0}|El nombre del sprite coincide con una carpeta de salida: {0}|Le nom du sprite entre en conflit avec un dossier de sortie : {0}|Sprite-Name kollidiert mit einem Ausgabeordner: {0}|Имя спрайта конфликтует с выходной папкой: {0}
无效的 plist 坐标：{0!r}|無效的 plist 座標：{0!r}|Invalid plist coordinates: {0!r}|無効な plist 座標：{0!r}|Coordenadas plist no válidas: {0!r}|Coordonnées plist invalides : {0!r}|Ungültige plist-Koordinaten: {0!r}|Недопустимые координаты plist: {0!r}
暂不支持 plist format {0}。|目前不支援 plist format {0}。|Unsupported plist format: {0}.|未対応の plist 形式：{0}。|Formato plist no compatible: {0}.|Format plist non pris en charge : {0}.|Nicht unterstütztes plist-Format: {0}.|Неподдерживаемый формат plist: {0}.
精灵 {0} 的像素矩形必须使用整数。|精靈 {0} 的像素矩形必須使用整數。|The pixel rectangle for sprite {0} must use integers.|スプライト {0} のピクセル矩形には整数を指定してください。|El rectángulo de píxeles del sprite {0} debe usar enteros.|Le rectangle de pixels du sprite {0} doit utiliser des entiers.|Das Pixelrechteck für Sprite {0} muss ganzzahlig sein.|Пиксельный прямоугольник спрайта {0} должен иметь целочисленные значения.
PNG-8（已索引）|PNG-8（索引色）|PNG-8 (indexed)|PNG-8（インデックスカラー）|PNG-8 (indexado)|PNG-8 (indexé)|PNG-8 (indiziert)|PNG-8 (индексированный)
PVR（版本3）|PVR（版本 3）|PVR (version 3)|PVR（バージョン3）|PVR (versión 3)|PVR (version 3)|PVR (Version 3)|PVR (версия 3)
PVR GZip（.pvr.gz）|PVR GZip (.pvr.gz)|PVR GZip (.pvr.gz)|PVR GZip (.pvr.gz)|PVR GZip (.pvr.gz)|PVR GZip (.pvr.gz)|PVR GZip (.pvr.gz)|PVR GZip (.pvr.gz)
PVR zlib（.pvr.ccz）|PVR zlib (.pvr.ccz)|PVR zlib (.pvr.ccz)|PVR zlib (.pvr.ccz)|PVR zlib (.pvr.ccz)|PVR zlib (.pvr.ccz)|PVR zlib (.pvr.ccz)|PVR zlib (.pvr.ccz)
"""

_MESSAGES = {}
for row in _ROWS.splitlines():
    values = row.replace(r"\n", "\n").split("|")
    _MESSAGES[values[0]] = dict(zip(LANGUAGES, values, strict=True))


def translate(language, key, *args, **values):
    return _MESSAGES[key][language].format(*args, **values)


class LocalizedError(ValueError):
    """Keep error parameters available until the interface displays them."""

    def __init__(self, key, *values):
        self.key = key
        self.values = values
        super().__init__(self.message("zh-CN"))

    def message(self, language):
        values = [error_message(language, value) if isinstance(value, Exception) else value
                  for value in self.values]
        return translate(language, self.key, *values)


def error_message(language, error):
    if isinstance(error, LocalizedError):
        return error.message(language)
    return str(error)
