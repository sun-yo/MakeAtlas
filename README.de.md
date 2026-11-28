# TextPacker

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · Deutsch · [Français](README.fr.md) · [Русский](README.ru.md)

TextPacker erstellt PNG-Texturatlanten mit Python und bietet eine mehrsprachige Oberfläche sowie eine Kommandozeile für die Stapelverarbeitung. Das Programm läuft lokal ohne Konto, Lizenzaktivierung oder Internetverbindung. Arbeitsspeicher und Atlasgröße bestimmen, wie viele Ressourcen und Seiten verarbeitet werden können.

Über **Sprache** lässt sich zwischen vereinfachtem Chinesisch, traditionellem Chinesisch, Englisch, Japanisch, Spanisch, Französisch, Deutsch und Russisch wechseln. Die Oberfläche startet auf vereinfachtem Chinesisch. Beim Wechsel bleiben Projekt, Einstellungen und Vorschau erhalten.

Mit `--name` (zum Beispiel `.\dist\gui.exe --name "Mein Atlas-Tool"` oder `python gui.py --name "Mein Atlas-Tool"`) kannst du den Anwendungsnamen im Fenstertitel festlegen. Standardmäßig lautet er TextPacker.

Unter Windows kannst du mehrere Bilder und Ordner aus dem Datei-Explorer ins Hauptfenster ziehen. Bilder in Unterordnern werden ebenfalls eingelesen und die Vorschau wird automatisch aktualisiert.

## Start

Verwende Python 3.13 oder neuer und installiere Pillow.

```powershell
python -m pip install -r requirements.txt
python gui.py
```

Füge links Bilder oder Ordner hinzu und stelle rechts Ausgabe und Layout ein. Die Vorschau in der Mitte aktualisiert sich automatisch. Du kannst durch die Seiten blättern, die Vorschau ans Fenster anpassen oder sie im Maßstab 1:1 anzeigen. Wähle **Atlas exportieren** zum Speichern. Standardmäßig entstehen PNG und Cocos2d XML plist (Format 3). JSON Hash und JSON Array stehen ebenfalls zur Auswahl. **Projekt speichern** und **Projekt öffnen** verwenden .tpack-Dateien. Relative Ordnerpfade bleiben in Sprite-Namen erhalten. Bei doppelten Namen meldet das Programm die betroffenen Pfade. Speichere die Ausgabe außerhalb des Quellordners, damit der Atlas beim nächsten Packen nicht als Eingabe eingelesen wird.

## Kommandozeile

```powershell
python textpacker.py .\sprites -o .\build\atlas --width 2048 --height 2048 --padding 2 --extrude 1
python textpacker.py --help
```

Standardmäßig entfernt das Programm transparente Ränder und exportiert JSON Hash. `--plist` erzeugt XML plist, `--array` JSON Array, `--no-trim` erhält transparente Ränder, `--rotate` erlaubt 90°-Drehungen im Uhrzeigersinn und `--pot` erzeugt Abmessungen als Zweierpotenzen. Drehung ist standardmäßig aus. Beim Einlesen muss sie anhand von `rotated` rückgängig gemacht werden. `frame` beschreibt das belegte Rechteck im PNG. `spriteSourceSize` und `sourceSize` dienen zur Wiederherstellung von Position und Originalgröße.

Bei einer Seite entstehen `atlas.png` und `atlas.plist` oder `atlas.json`. Mehrere Seiten werden ab `atlas-0` nummeriert. Der Export ersetzt gleichnamige Dateien. Wenn sich die Seitenzahl verringert, müssen übrig gebliebene Dateien manuell gelöscht werden. Unterstützte Eingaben sind PNG, JPEG, WebP, BMP, GIF, TIFF und TGA. Bei Bildern mit mehreren Frames wird der erste gelesen.

## Atlas zerlegen

Wähle **Atlas zerlegen**, dann eine oder mehrere plist- oder JSON-Dateien und den Ausgabeordner. Die Textur wird anhand des in den Metadaten gespeicherten Namens aus demselben Ordner gelesen. Das Programm schneidet die Rechtecke aus, dreht sie zurück und setzt zugeschnittene Sprites auf ihre ursprüngliche transparente Fläche. Jedes Sprite erhält eine eigene PNG-Datei. Unterordner im Namen bleiben erhalten. Eine bereits vorhandene gleichnamige Datei führt zu einem Fehler.

```powershell
python textpacker.py .\sprites -o .\build\atlas --plist
python unpacker.py .\build\atlas.plist -o .\extracted
python unpacker.py .\build\atlas-0.json .\build\atlas-1.json -o .\extracted
```

Das Zerlegen unterstützt JSON Hash, JSON Array, Drehung im Uhrzeigersinn und Koordinaten des belegten Rechtecks. Fremde Atlanten mit denselben Konventionen lassen sich ebenfalls zerlegen.

Der XML-plist-Export nutzt die Sprite-Felder aus Format 3 der Referenzdatei bg.plist. Er speichert Originalgröße, Mittelpunktversatz und Drehstatus. Das TexturePacker-Feld smartupdate für inkrementelle Exporte entfällt. Rechteckige Atlanten der Formate 1, 2 und 3 können zerlegt werden.

## Skalierungsvarianten

Öffne unter **Bildformat** das Zahnrad neben **Skalierungsvarianten**. Gib Faktoren und Dateinamenssuffixe ein, etwa `1` (ohne Suffix), `0.5` (`@half`) oder `2` (`@2x`), und klicke auf **Anwenden**. Unterhalb der Vorschau kannst du die Variante wechseln. Der Export schreibt alle Varianten auf einmal. Jede Variante skaliert und packt ihre Ressourcen separat. Standardmäßig gelten dieselbe maximale Breite und Höhe. Bei Bedarf entstehen zusätzliche Seiten. Das Projekt speichert die Einstellungen.

`{v}` im Ausgabenamen wird durch das Suffix ersetzt. Ohne Platzhalter wird das Suffix an den Dateinamen angehängt. Gib `--variant` auf der Kommandozeile mehrfach an, um mehrere Varianten anzulegen.

```powershell
python textpacker.py .\sprites -o '.\build\atlas{v}' --plist --variant 1 --variant '0.5:@half' --variant '2:@2x'
```

## Einstellungen rechts

- Unter **Ausgabedateien** kannst du Daten und Textur getrennt benennen. Die Textur darf neben der Datendatei oder in einem Unterordner liegen. Die Metadaten speichern den relativen Pfad.
- **Bildformat** unterstützt PNG-32, indiziertes PNG-8, JPG, BMP, TGA, TIFF, WebP und DDS. Das Pixelformat steuert die Farbquantisierung und wird in den Metadaten gespeichert. Der Encoder bestimmt Kanäle und Bittiefe. JPG und BMP werden als RGB exportiert.
- **Packen** bietet Einfach, Raster/Streifen und MaxRects. Die maximale Größe ist frei wählbar oder aus einer Vorgabe zu übernehmen. In den erweiterten Einstellungen sind Breite und Höhe separat einstellbar. Bei neuen Projekten ist der mehrseitige Atlas ausgeschaltet. Passt das Ergebnis nicht auf eine Seite, erscheint ein Fehler. **Automatisch** exportiert mehrere Seiten. Bestehende Projekte verwenden die gespeicherten Einstellungen.
- **Skalierungsvarianten** bietet Vorgaben, Sortierung, Pfadfilter und separate Grenzen für Breite und Höhe. Trenne Filter durch Kommas. Eine Übereinstimmung genügt, um das Sprite aufzunehmen.
- Inhaltsschutz, Polygon, erzwungene identische Layouts und Exporte nach PVR, PKM, KTX, KTX2, ASTC und BASIS sind derzeit nicht verfügbar.

## Frameworks

Wähle unter **Ausgabedateien → Framework** einen Exporter. Die Kommandozeile akzeptiert dieselben Namen über `--framework`, etwa `--framework Unity`.

| Framework | Datendatei | Import |
| --- | --- | --- |
| cocos2d-x | XML `.plist`, Format 3 | Zusammen mit der Textur verwenden |
| Unity | Text `.tpsheet`, Format 40300 | TexturePacker Importer installieren und Daten sowie PNG mit gleichem Basisnamen in `Assets` ablegen |
| LayaAir2.0 | `.atlas` mit JSON-Struktur | Als Atlas-Ressource laden |
| Godot | `.tpsheet` mit JSON-Struktur | TexturePacker Importer für die verwendete Godot-Version installieren und aktivieren |
| JSON Hash / JSON Array | `.json` | Allgemeine Atlasdaten |

Für Unity, LayaAir2.0 und Godot werden Sprites beim Packen nicht gedreht. Unity erhält zudem transparente Ränder nach der Skalierung. Jede Seite erhält eine eigene Datendatei. Das Zerlegen unterstützt alle obigen Exportformate.

### Kompaktes Packen

MaxRects vergleicht Atlasgrößen, Sprite-Reihenfolgen und Platzierungsregeln. Es bevorzugt weniger Seiten, dann eine kleinere Gesamtpixelfläche und bei Gleichstand die kürzere längste Seite. Sprite-Formen, Randextrusion und Größenlimits können Lücken verursachen.

Unter **Packen** stellst du den Sprite-Abstand auf 1–10 px ein und kannst Drehung erlauben. Der Abstand wird außerhalb der extrudierten Ränder gemessen. Bei 2 px Abstand und 1 px Randextrusion liegen mindestens 4 px zwischen den Originalrändern. `--padding 0 --extrude 0` erzeugt einen Atlas ohne Abstand.

## Windows-Programm erstellen

```powershell
pyinstaller -F -w gui.py
```
