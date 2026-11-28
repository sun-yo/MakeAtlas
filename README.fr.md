# TextPacker

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Deutsch](README.de.md) · Français · [Русский](README.ru.md)

TextPacker crée des atlas de textures PNG avec Python. Il propose une interface multilingue et une ligne de commande pour le traitement par lots. Il fonctionne localement, sans compte, activation ni accès à Internet. La mémoire disponible et les dimensions de l’atlas déterminent le nombre de ressources et de pages qu’il peut traiter.

Le menu **Langue** permet de choisir le chinois simplifié, le chinois traditionnel, l’anglais, le japonais, l’espagnol, le français, l’allemand ou le russe. L’interface démarre en chinois simplifié. Le projet, ses réglages et l’aperçu sont conservés lors du changement.

Utilisez `--name` (par exemple `.\dist\gui.exe --name "Mon outil d’atlas"` ou `python gui.py --name "Mon outil d’atlas"`) pour personnaliser le nom de l’application dans le titre de la fenêtre. Par défaut, ce nom est TextPacker.

Sous Windows, faites glisser plusieurs images ou dossiers depuis l’Explorateur de fichiers vers la fenêtre principale. Les sous-dossiers sont parcourus et l’aperçu se met à jour automatiquement.

## Démarrage

Utilisez Python 3.13 ou une version ultérieure et installez Pillow.

```powershell
python -m pip install -r requirements.txt
python gui.py
```

Ajoutez des images ou des dossiers à gauche, puis réglez la sortie et la disposition à droite. L’aperçu central se met à jour automatiquement. Vous pouvez changer de page, ajuster l’image à la fenêtre ou l’afficher à l’échelle 1:1. Cliquez sur **Exporter l’atlas** pour enregistrer. La sortie par défaut est un PNG accompagné d’un plist XML Cocos2d (format 3). JSON Hash et JSON Array sont également disponibles. **Enregistrer le projet** et **Ouvrir le projet** utilisent des fichiers .tpack. Les noms des sprites conservent les chemins relatifs au dossier source. En cas de doublon, le programme indique les chemins concernés. Enregistrez la sortie hors du dossier source pour éviter de réintégrer l’atlas au prochain empaquetage.

## Ligne de commande

```powershell
python textpacker.py .\sprites -o .\build\atlas --width 2048 --height 2048 --padding 2 --extrude 1
python textpacker.py --help
```

Par défaut, la commande rogne les bords transparents et exporte en JSON Hash. `--plist` produit un plist XML, `--array` du JSON Array, `--no-trim` conserve les bords, `--rotate` autorise une rotation de 90° dans le sens horaire et `--pot` impose des dimensions en puissances de deux. La rotation est désactivée par défaut. Le lecteur doit l’inverser selon `rotated`. `frame` indique le rectangle occupé dans le PNG. `spriteSourceSize` et `sourceSize` permettent de restaurer la position et les dimensions originales.

Une page produit `atlas.png` et `atlas.plist` ou `atlas.json`. Les sorties multipages sont numérotées à partir de `atlas-0`. Un nouvel export remplace les fichiers de même nom. Supprimez manuellement les fichiers restants si le nombre de pages diminue. Les formats d’entrée sont PNG, JPEG, WebP, BMP, GIF, TIFF et TGA. Seule la première image d’un fichier multiframe est lue.

## Découper un atlas

Cliquez sur **Découper l’atlas**, choisissez un ou plusieurs fichiers plist ou JSON, puis le dossier de sortie. Le programme charge la texture dans le même dossier, sous le nom indiqué dans les métadonnées. Il extrait les rectangles, inverse les rotations et replace les sprites rognés sur leur canevas transparent d’origine. Chaque sprite devient un PNG distinct et conserve les sous-dossiers indiqués dans son nom. Un fichier de même nom déjà présent provoque une erreur.

```powershell
python textpacker.py .\sprites -o .\build\atlas --plist
python unpacker.py .\build\atlas.plist -o .\extracted
python unpacker.py .\build\atlas-0.json .\build\atlas-1.json -o .\extracted
```

Le découpage gère JSON Hash, JSON Array, les rotations dans le sens horaire et les coordonnées du rectangle occupé. Les atlas tiers qui suivent ces conventions peuvent aussi être découpés.

L’export plist XML reprend les champs de sprites du format 3 du fichier de référence bg.plist. Il conserve les dimensions d’origine, les décalages du centre et les indicateurs de rotation. Il omet le champ TexturePacker smartupdate utilisé pour les exports incrémentaux. Le découpage lit les atlas rectangulaires aux formats 1, 2 et 3.

## Variantes d’échelle

Dans **Format d’image**, cliquez sur l’engrenage à côté de **Variantes d’échelle**. Entrez des facteurs et suffixes comme `1` (suffixe vide), `0.5` (`@half`) et `2` (`@2x`), puis cliquez sur **Appliquer**. Changez de variante sous l’aperçu. L’export écrit toutes les variantes à la fois. Chacune redimensionne et empaquette ses ressources séparément. Par défaut, elles partagent les mêmes limites de largeur et de hauteur et créent des pages supplémentaires au besoin. Le projet conserve les réglages.

Le suffixe remplace `{v}` dans le nom de sortie ou s’ajoute au nom en l’absence de ce marqueur. Répétez `--variant` en ligne de commande pour définir plusieurs variantes.

```powershell
python textpacker.py .\sprites -o '.\build\atlas{v}' --plist --variant 1 --variant '0.5:@half' --variant '2:@2x'
```

## Réglages à droite

- **Fichiers de sortie** permet de nommer séparément les données et la texture. Placez la texture à côté du fichier de données ou dans un sous-dossier. Les métadonnées enregistrent le chemin relatif.
- **Format d’image** propose PNG-32, PNG-8 indexé, JPG, BMP, TGA, TIFF, WebP et DDS. Le format de pixel pilote la quantification des couleurs et figure dans les métadonnées. L’encodeur détermine les canaux et la profondeur réelle. JPG et BMP sont exportés en RGB.
- **Empaquetage** propose Basique, Grille/bande et MaxRects. Choisissez une taille maximale prédéfinie ou personnalisée. Les paramètres avancés règlent la largeur et la hauteur séparément. Le mode multipage est désactivé dans les nouveaux projets et une erreur apparaît si les sprites dépassent une page. **Automatique** autorise plusieurs pages. Les projets existants utilisent leurs réglages enregistrés.
- **Variantes d’échelle** permet de choisir des préréglages, de modifier l’ordre, de filtrer les chemins et de fixer des limites par variante. Séparez les filtres par des virgules. Une seule correspondance suffit pour inclure un sprite.
- La protection du contenu, Polygon, la disposition identique forcée et l’export vers PVR, PKM, KTX, KTX2, ASTC et BASIS sont indisponibles.

## Frameworks

Choisissez un exportateur dans **Fichiers de sortie → Framework**. La ligne de commande accepte les mêmes noms via `--framework`, par exemple `--framework Unity`.

| Framework | Fichier de données | Importation |
| --- | --- | --- |
| cocos2d-x | XML `.plist`, format 3 | Utiliser avec la texture |
| Unity | Texte `.tpsheet`, format 40300 | Installer TexturePacker Importer et placer les données et le PNG de même nom de base dans `Assets` |
| LayaAir2.0 | `.atlas` de structure JSON | Charger comme ressource Atlas |
| Godot | `.tpsheet` de structure JSON | Installer et activer TexturePacker Importer pour la version de Godot utilisée |
| JSON Hash / JSON Array | `.json` | Données d’atlas génériques |

Les exports Unity, LayaAir2.0 et Godot désactivent la rotation lors de l’empaquetage. Unity conserve aussi les bords transparents après redimensionnement. Chaque page possède son fichier de données. L’outil de découpage lit tous les formats ci-dessus.

### Empaquetage compact

MaxRects compare les dimensions, l’ordre des sprites et les règles de placement. Il minimise d’abord le nombre de pages, puis la surface totale en pixels. À surface égale, il préfère le côté le plus long de moindre longueur. La forme des ressources, l’extrusion et les limites de taille peuvent laisser des espaces vides.

Dans **Empaquetage**, réglez l’espacement des sprites de 1 à 10 px et autorisez leur rotation si nécessaire. L’espacement se mesure au-delà des bords extrudés. Avec 2 px d’espacement et 1 px d’extrusion, les bords d’origine sont séparés d’au moins 4 px. Utilisez `--padding 0 --extrude 0` en ligne de commande pour supprimer l’espacement.

## Créer l’exécutable Windows

```powershell
pyinstaller -F -w gui.py
```
