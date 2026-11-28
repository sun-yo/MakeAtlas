# TextPacker

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · [English](README.en.md) · [日本語](README.ja.md) · Español · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

TextPacker crea atlas de texturas PNG con Python. Ofrece una interfaz multilingüe y una línea de comandos para empaquetar por lotes. Funciona localmente sin cuenta, activación ni conexión a Internet. La memoria disponible y las dimensiones del atlas determinan cuántos recursos y páginas se pueden procesar.

El menú **Idioma** permite alternar entre chino simplificado, chino tradicional, inglés, japonés, español, francés, alemán y ruso. La interfaz se inicia en chino simplificado. El cambio conserva el proyecto, los ajustes y la vista previa.

Usa `--name` (por ejemplo `.\dist\gui.exe --name "Mi herramienta de atlas"` o `python gui.py --name "Mi herramienta de atlas"`) para personalizar el nombre de la aplicación en el título de la ventana. El valor predeterminado es TextPacker.

En Windows puedes arrastrar varias imágenes y carpetas desde el Explorador de archivos hasta la ventana principal. Las imágenes de las carpetas se leen de forma recursiva y la vista previa se actualiza automáticamente.

## Inicio

Usa Python 3.13 o posterior e instala Pillow.

```powershell
python -m pip install -r requirements.txt
python gui.py
```

Añade imágenes o carpetas a la izquierda y ajusta la salida y la disposición a la derecha. En la vista previa central puedes cambiar de página, ajustar la imagen a la ventana o verla a escala 1:1. Pulsa **Exportar atlas** para guardar. Por defecto se generan PNG y Cocos2d XML plist (format 3). También puedes elegir JSON Hash o JSON Array. **Guardar proyecto** y **Abrir proyecto** usan archivos .tpack. Los nombres de sprites conservan la ruta relativa a la carpeta. Si hay nombres duplicados, el programa indica las rutas en conflicto. Guarda el resultado fuera de la carpeta de origen para evitar incluir el atlas en el siguiente empaquetado.

## Línea de comandos

```powershell
python textpacker.py .\sprites -o .\build\atlas --width 2048 --height 2048 --padding 2 --extrude 1
python textpacker.py --help
```

Por defecto se eliminan los bordes transparentes y se exporta JSON Hash. Usa `--plist` para XML plist, `--array` para JSON Array, `--no-trim` para conservar los bordes, `--rotate` para permitir rotaciones de 90° en sentido horario y `--pot` para dimensiones que sean potencias de dos. La rotación está desactivada por defecto. El lector debe invertirla según `rotated`. `frame` indica el rectángulo ocupado en el PNG. `spriteSourceSize` y `sourceSize` permiten recuperar la posición y las dimensiones originales.

Una página genera `atlas.png` y `atlas.plist` o `atlas.json`. Varias páginas se numeran desde `atlas-0`. La exportación reemplaza los archivos del mismo nombre. Si quedan páginas de una exportación anterior, elimínalas manualmente. Se admiten PNG, JPEG, WebP, BMP, GIF, TIFF y TGA. En imágenes con varios fotogramas se lee el primero.

## Dividir un atlas

Pulsa **Dividir atlas**, selecciona uno o varios archivos plist o JSON y elige la carpeta de salida. Se carga la textura desde la misma carpeta con el nombre indicado en los metadatos. El programa extrae cada rectángulo, invierte la rotación y coloca los sprites recortados en su lienzo transparente original. Cada sprite se guarda en un PNG independiente y conserva las subcarpetas de su nombre. Si ya existe un archivo con el mismo nombre, se produce un error.

```powershell
python textpacker.py .\sprites -o .\build\atlas --plist
python unpacker.py .\build\atlas.plist -o .\extracted
python unpacker.py .\build\atlas-0.json .\build\atlas-1.json -o .\extracted
```

La división admite JSON Hash y JSON Array, rotación en sentido horario y coordenadas del rectángulo ocupado. También funciona con atlas de terceros que sigan esas convenciones.

La exportación XML plist usa los campos de sprites de format 3 del archivo de referencia bg.plist. Conserva dimensiones originales, desplazamientos del centro e indicadores de rotación. Omite el campo TexturePacker smartupdate de publicación incremental. La división admite atlas rectangulares de format 1, 2 y 3.

## Variantes de escala

En **Formato de imagen**, pulsa el engranaje junto a **Variantes de escala**. Introduce escalas y sufijos como `1` (sin sufijo), `0.5` (`@half`) y `2` (`@2x`) y pulsa **Aplicar**. El selector bajo la vista previa cambia la variante. La exportación guarda todas a la vez. Cada variante escala y empaqueta sus recursos por separado. Por defecto usa el mismo ancho y alto máximos y añade páginas según sea necesario. Los ajustes se guardan en el proyecto.

Si el nombre de salida contiene `{v}`, se sustituye por el sufijo. En caso contrario, se añade al nombre de archivo. Repite `--variant` en la línea de comandos para indicar varias variantes.

```powershell
python textpacker.py .\sprites -o '.\build\atlas{v}' --plist --variant 1 --variant '0.5:@half' --variant '2:@2x'
```

## Ajustes del panel derecho

- **Archivos de salida** permite nombrar por separado los archivos de datos y de textura. La textura puede estar junto a los datos o en una subcarpeta. Los metadatos guardan la ruta relativa.
- **Formato de imagen** admite PNG-32, PNG-8 indexado, JPG, BMP, TGA, TIFF, WebP y DDS. El formato de píxel controla la cuantización de color y se guarda en los metadatos. El codificador determina los canales y la profundidad de bits. JPG y BMP se exportan en RGB.
- **Empaquetado** ofrece Básico, Cuadrícula/tira y MaxRects. Elige un tamaño máximo predefinido o personalizado. En los ajustes avanzados puedes fijar ancho y alto por separado. Los proyectos nuevos tienen desactivada la opción de varios archivos y se muestra un error si los sprites no caben en una página. El modo Automático permite exportar varias páginas. Los proyectos existentes usan los ajustes guardados.
- **Variantes de escala** admite preajustes, reordenación, filtros de ruta y límites de ancho y alto por variante. Separa los filtros por comas. Basta con que coincida uno para incluir el sprite.
- La protección de contenido, Polygon, el diseño idéntico forzado y la exportación a PVR, PKM, KTX, KTX2, ASTC y BASIS no están disponibles.

## Frameworks

Elige un exportador en **Archivos de salida → Framework**. La CLI admite los mismos nombres con `--framework`, por ejemplo `--framework Unity`.

| Framework | Archivo de datos | Importación |
| --- | --- | --- |
| cocos2d-x | XML `.plist`, format 3 | Usar con la textura |
| Unity | Texto `.tpsheet`, format 40300 | Instalar TexturePacker Importer y colocar los datos y el PNG con el mismo nombre base en `Assets` |
| LayaAir2.0 | `.atlas` con estructura JSON | Cargar como recurso Atlas |
| Godot | `.tpsheet` con estructura JSON | Instalar y activar TexturePacker Importer para tu versión de Godot |
| JSON Hash / JSON Array | `.json` | Datos de atlas genéricos |

La exportación para Unity, LayaAir2.0 y Godot desactiva la rotación al empaquetar. Unity conserva además los bordes transparentes tras el escalado. Cada página tiene su propio archivo de datos. La herramienta de división admite todos estos formatos de salida.

### Empaquetado compacto

MaxRects compara dimensiones, órdenes de sprites y reglas de colocación. Prioriza el menor número de páginas, después el área total en píxeles y, en caso de empate, el lado más largo de menor longitud. La forma de los recursos, la extrusión y los límites de tamaño pueden dejar espacios vacíos.

En **Empaquetado**, ajusta el espacio entre sprites de 1 a 10 px y activa la rotación si lo necesitas. El espacio se mide fuera de los bordes extruidos. Con 2 px de espacio y 1 px de extrusión, los bordes originales quedan separados por al menos 4 px. Usa `--padding 0 --extrude 0` para empaquetar sin separación.

## Generar el ejecutable de Windows

```powershell
pyinstaller -F -w gui.py
```
