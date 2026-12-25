# mSIZER : guide utilisateur

Version 1.4.0 · macOS 15 ou plus (Apple Silicon) · DESKTOP MAC TOOLKIT

mSIZER redimensionne, recadre, retouche, filigrane, renomme et convertit des photos par lots. Un second onglet trie des fichiers RAW et les convertit en DNG.

## 1. Installation

Téléchargez la [dernière version](https://github.com/starbudweiser/mSIZER/releases/latest), décompressez-la et placez `mSIZER.app` dans Applications.

## 2. Prise en main

1. Glissez des photos ou des dossiers sur la fenêtre, ou cliquez sur « Ajouter des photos » (⌘O). Les sous-dossiers sont parcourus. Tous les formats image sont acceptés, sauf SVG et PDF.
2. Cochez les opérations voulues ou choisissez un préréglage.
3. Contrôlez l'aperçu avec « Avant » et « Après ». La taille du résultat est affichée en pixels.
4. Cliquez sur « TRAITER ».

![Fenêtre principale](img/principale-fr.png)

Une croix au survol retire une photo de la liste ; « Vider la liste » les retire toutes.

## 3. Préréglages

| Préréglage | Effet |
| --- | --- |
| Web | grand côté 1920 px, qualité 80 % |
| E-mail | 1280 px, 300 Ko au plus, métadonnées effacées |
| Instagram portrait | recadrage 4:5, 1080 px de large |
| Carré | recadrage 1:1, 1080 px |
| WebP léger | 1920 px en WebP |
| HEIC léger | taille d'origine, HEIC 70 % |
| Miniatures | 400 px, métadonnées effacées |
| Effacer les métadonnées | taille d'origine, qualité 95 % |

« Enregistrer les réglages actuels » crée un préréglage personnel, supprimable dans « Mes préréglages ». Un préréglage ne change ni la destination ni le logo choisis.

« Réseaux sociaux » donne les tailles exactes d'Instagram, Facebook, X, LinkedIn, YouTube, TikTok, Pinterest, Snapchat, WhatsApp, Discord et Twitch : sortie en JPEG à 90 %, sans position GPS, cadrage manuel au bon rapport. Les photos de profil sont centrées sur le visage.

## 4. Opérations sur l'image

### Redimensionner
Grand côté, largeur, hauteur, pourcentage, « Dans un cadre » (photo entière) ou « Remplir » (excédent coupé). « Ne jamais agrandir » est coché au départ.

### Recadrer
Ratios 1:1, 4:3, 3:2, 16:9, 4:5, 9:16 ou personnalisé, avec neuf zones à conserver. En mode « Manuel », tirez les poignées sur l'onglet « Avant ». Chaque photo garde son cadrage ; « Appliquer à toutes » le recopie, « Tout le cadre » le réinitialise, et le rapport peut être verrouillé. « Centrer sur le visage » remplace le cadrage quand un visage est détecté.

![Recadrage manuel](img/recadrage-fr.png)

### Arrière-plan
Le sujet est détecté par Vision d'Apple, sans téléchargement. Le fond devient transparent, blanc, noir, d'une couleur ou flouté. « Contraction des bords » et « Adoucissement des bords » affinent le détourage. JPEG et BMP ne gardent pas la transparence : le fond est blanc. Sans sujet détecté, le fond est conservé.

![Suppression de l'arrière-plan](img/fond-fr.png)

### Rotation, retouches, filigrane
- Rotation de 90° ou 180°, miroir horizontal ou vertical. L'orientation EXIF est appliquée automatiquement.
- Amélioration automatique, luminosité, contraste, saturation, netteté, noir et blanc.
- Filigrane texte (clair ou sombre) ou logo image : taille, opacité, neuf positions.

![Filigrane](img/filigrane-fr.png)

## 5. Sortie

**Formats** : identique à l'original, JPEG, PNG, WebP, HEIC, AVIF, JPEG 2000, TIFF, GIF, BMP, TGA, PSD, PDF, OpenEXR, ICO, ICNS. ICO et ICNS centrent l'image sur un carré transparent.

**Qualité et poids** : la qualité se règle pour JPEG, HEIC, AVIF, WebP et JPEG 2000. « Poids maximal (Ko) » la baisse au besoin ; 0 désactive la limite. « Convertir en sRGB » est conseillé pour le web et l'e-mail.

**Métadonnées** : conserver, sans position GPS, ou tout effacer. Le WebP ne les conserve pas.

**Renommage** : `{name}` (nom d'origine), `{n}` (numéro sur trois chiffres), `{date}` (date du jour du traitement), `{w}` et `{h}` (dimensions).

**Destination** : sous-dossier « mSIZER » à côté de chaque original (par défaut), autre dossier, ou « Remplacer » (l'original part à la corbeille après écriture). Aucun fichier existant n'est écrasé : un numéro est ajouté au nom.

![Cartes de sortie](img/sortie-fr.png)

Pendant le lot, la barre du bas affiche la progression et permet d'annuler. À la fin : nombre de photos, durée, poids avant et après, et « Afficher dans le Finder ». Après le traitement, un avertissement s'affiche sous chaque photo concernée : aucun sujet détecté (fond conservé), aucun visage détecté (cadrage normal) ou poids maximal non atteint.

## 6. RAW vers DNG

Ouvrez l'onglet « RAW → DNG » et déposez des RAW (RW2, CR2, CR3, NEF, ARW, RAF, ORF, PEF et d'autres) ou des dossiers. Le décodage est assuré par LibRaw ; les capteurs Foveon ne sont pas convertis.

![Grille RAW](img/raw-fr.png)

### Trier
- Grille et visionneuse (histogramme, ombres bouchées, hautes lumières brûlées, informations de prise de vue).
- Étoiles, photos retenues ou rejetées ; filtres et tri par nom, date ou note.
- Les notes de Lightroom ou Bridge (fichiers .xmp) sont lues sans être modifiées.

| Touche | Action |
| --- | --- |
| Flèches | parcourir |
| 1 à 5, 0 | étoiles |
| P, X, U | retenir, rejeter, effacer |
| Espace | zoom 100 % |
| G, E, I | grille, visionneuse, informations |
| Entrée, Échap | ouvrir, revenir à la grille |

![Visionneuse](img/visionneuse-fr.png)

### Convertir
Compression sans perte, aperçu intégré (aucun, 1024, 1600 ou 2560 px), étoiles dans le DNG (une photo rejetée reçoit −1), RAW d'origine incorporé, vérification pixel par pixel. Destination : sous-dossier « DNG », à côté du RAW ou autre dossier. Fichier existant : numéroter, ignorer ou remplacer. Portée : tout sauf les rejetées, les retenues, les affichées ou la sélection. Un DNG déjà présent dans la liste est copié tel quel.

« Rejetées à la corbeille » déplace les originaux rejetés après confirmation.

## 7. Réglages et données

La roue dentée (⌘,) gère les mises à jour : recherche quotidienne sur GitHub, vérification de la signature, installation hors traitement. L'installation automatique se désactive.

![Réglages](img/reglages-fr.png)

Préréglages personnels et notes des RAW : `~/Library/Application Support/mSIZER`. La langue suit celle du Mac (français, anglais, espagnol, italien ; anglais sinon).

## 8. À propos

Starbudweiser & Claude Code (Anthropic). Licence MIT, © 2026 Starbudweiser. Fourni en l'état, sans garantie : gardez une copie de vos originaux. Inspiré de Photo Bulk Editor, sans lien avec lui. Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
