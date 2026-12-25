"""mSIZER, document « Guide » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Chaque réglage de mSIZER, du premier dépôt de photos à la conversion des RAW.",
         "Every mSIZER setting, from the first photo drop to RAW conversion."))
d.toc()
S1, S2, S3, S4, S5 = ("Démarrer", "Start"), ("Image", "Image"), ("Sortie", "Output"), ("RAW → DNG", "RAW → DNG"), ("Appli", "App")

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Prise en main", "Getting started"), ("Installer, ajouter des photos, lancer un premier lot.", "Install, add photos, run a first batch."), "start.jpg", S1)

d.add(title(S1, ("Installer et ajouter", "Install and add")) +
      steps([("Télécharger la dernière version sur <b>github.com/starbudweiser/mSIZER/releases/latest</b>, la décompresser et placer <b>mSIZER.app</b> dans Applications. Il faut macOS 15 ou plus sur un Mac Apple Silicon.",
              "Download the latest release from <b>github.com/starbudweiser/mSIZER/releases/latest</b>, unzip it and move <b>mSIZER.app</b> to Applications. It needs macOS 15 or later on an Apple Silicon Mac."),
             ("Glisser des photos ou des dossiers sur la fenêtre, ou cliquer sur « Ajouter des photos » (<kbd>⌘O</kbd>). Les dossiers sont parcourus avec leurs sous-dossiers.",
              "Drag photos or folders onto the window, or click “Add photos” (<kbd>⌘O</kbd>). Folders are searched including their subfolders."),
             ("Cocher les opérations voulues, puis cliquer sur « TRAITER ».",
              "Tick the operations you want, then click “PROCESS”.")]) +
      shot("vide", ("L'écran de départ, avant le premier dépôt.", "The start screen, before the first drop."), width="78%"),
      S1)

d.add(title(("Fenêtre", "Window"), ("La fenêtre principale", "The main window")) +
      shot_marked("principale", [(21.8, 6.2), (27.5, 12.8), (44.5, 12), (66, 12), (76, 96)],
                  [("Onglets « Photos » et « RAW → DNG ».", "“Photos” and “RAW → DNG” tabs."),
                   ("Préréglages, puis une carte par opération.", "Presets, then one card per operation."),
                   ("Liste des photos : dimensions et poids. Une croix au survol en retire une.", "Photo list: size and weight. A cross on hover removes one."),
                   ("Aperçu « Avant » ou « Après », avec la taille du résultat.", "“Before” or “After” preview, with the result size."),
                   ("Lancer le traitement de toute la liste.", "Process the whole list.")]),
      S1)

d.add(title(S1, ("Préréglages", "Presets")) +
      text("Le menu « Choisir un préréglage » remplit les réglages d'un coup. Il garde la destination et le logo déjà choisis.",
           "The “Choose a preset” menu fills in the settings at once. It keeps the destination and logo you already chose.", tags=True) +
      table((["Préréglage", "Effet"], ["Preset", "Effect"]),
            [(["Web", "grand côté 1920 px, qualité 80 %"], ["Web", "long side 1920 px, quality 80%"]),
             (["E-mail", "1280 px, 300 Ko au plus, métadonnées effacées"], ["E-mail", "1280 px, 300 KB max, metadata erased"]),
             (["Instagram portrait", "recadrage 4:5, largeur 1080 px"], ["Instagram portrait", "4:5 crop, 1080 px wide"]),
             (["Carré", "recadrage 1:1, 1080 px"], ["Square", "1:1 crop, 1080 px"]),
             (["WebP léger", "1920 px en WebP"], ["Light WebP", "1920 px in WebP"]),
             (["HEIC léger", "taille d'origine, HEIC 70 %"], ["Light HEIC", "original size, HEIC 70%"]),
             (["Miniatures", "400 px, métadonnées effacées"], ["Thumbnails", "400 px, metadata erased"]),
             (["Effacer les métadonnées", "taille d'origine, qualité 95 %"], ["Erase metadata", "original size, quality 95%"])]) +
      text(["« Enregistrer les réglages actuels » crée votre propre préréglage ; « Mes préréglages » permet de le supprimer.",
            "« Réseaux sociaux » propose les tailles exactes d'Instagram, Facebook, X, LinkedIn, YouTube, TikTok, Pinterest, Snapchat, WhatsApp, Discord et Twitch, en JPEG, sans position GPS, avec un cadrage à ajuster photo par photo. Les photos de profil sont centrées sur le visage."],
           ["“Save current settings” creates your own preset; “My presets” lets you delete it.",
            "“Social networks” has the exact sizes for Instagram, Facebook, X, LinkedIn, YouTube, TikTok, Pinterest, Snapchat, WhatsApp, Discord and Twitch, in JPEG, without GPS location, with a framing you can adjust photo by photo. Profile pictures are centered on the face."]),
      S1)

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Travailler l'image", "Working on the image"), ("Taille, cadrage, fond, rotation, retouches et filigrane.", "Size, framing, background, rotation, adjustments and watermark."), "edit.jpg", S2, right=True)

d.add(title(S2, ("Redimensionner", "Resize")) +
      table((["Mode", "Résultat"], ["Mode", "Result"]),
            [(["Grand côté", "le plus grand côté prend la valeur"], ["Long side", "the longest side takes the value"]),
             (["Largeur / Hauteur", "le côté choisi prend la valeur"], ["Width / Height", "the chosen side takes the value"]),
             (["Pourcentage", "échelle en %"], ["Percentage", "scale in %"]),
             (["Dans un cadre", "la photo tient entière dans le cadre"], ["Fit in box", "the whole photo fits inside the box"]),
             (["Remplir", "le cadre est rempli, l'excédent est coupé"], ["Fill", "the box is filled, the excess is cut off"])]) +
      text("« Ne jamais agrandir » est coché au départ. La réduction utilise un filtre Lanczos ou celui du décodeur, et l'orientation EXIF est appliquée automatiquement.",
           "“Never enlarge” is ticked by default. Downscaling uses a Lanczos filter or the decoder's own, and EXIF orientation is applied automatically.", tags=True) +
      h3(("Rotation et miroir", "Rotate and flip")) +
      text("Rotation de 90° dans les deux sens ou de 180°, miroir horizontal et vertical.", "Rotate 90° either way or 180°, flip horizontally and vertically.") +
      h3(("Retouches", "Adjustments")) +
      text("Amélioration automatique, luminosité, contraste, saturation, netteté, noir et blanc.", "Auto enhance, brightness, contrast, saturation, sharpness, black and white."),
      S2)

d.add(title(S2, ("Recadrer", "Crop")) +
      text("Ratios 1:1, 4:3, 3:2, 16:9, 4:5, 9:16 ou personnalisé, avec neuf zones à conserver. « Manuel » affiche un cadre à poignées sur l'onglet « Avant » : chaque photo garde son cadrage, « Appliquer à toutes » le recopie, et le rapport se verrouille au besoin. « Centrer sur le visage » remplace le cadrage quand un visage est trouvé.",
           "Ratios 1:1, 4:3, 3:2, 16:9, 4:5, 9:16 or custom, with nine areas to keep. “Manual” shows a frame with handles on the “Before” tab: each photo keeps its own framing, “Apply to all” copies it, and the ratio can be locked. “Center on the face” replaces the framing when a face is found.", tags=True) +
      shot("recadrage", ("Recadrage manuel : les dimensions conservées s'affichent dans le cadre.", "Manual crop: the kept size is shown inside the frame."), width="92%"),
      S2)

d.add(title(S2, ("Arrière-plan", "Background")) +
      text("La carte « Arrière-plan » détecte le sujet (personne, animal, objet) et remplace le fond : transparent, blanc, noir, couleur ou flou. « Contraction » et « Adoucissement » règlent les bords. JPEG et BMP ignorent la transparence : le fond est alors blanc. Si aucun sujet n'est trouvé, le fond reste tel quel.",
           "The “Background” card detects the subject (person, animal, object) and replaces the background: transparent, white, black, a color or a blur. “Edge shrink” and “Edge softening” tune the edges. JPEG and BMP have no transparency, so the background turns white. If no subject is found, the background is left as it is.", tags=True) +
      shot("fond", ("Fond transparent, montré par un damier.", "Transparent background, shown as a checkerboard."), width="92%"),
      S2)

d.add(title(S2, ("Filigrane", "Watermark")) +
      text("Un texte (clair ou sombre) ou un logo image, avec sa taille en proportion de la largeur, son opacité et l'une des neuf positions.",
           "A text (light or dark) or an image logo, with its size relative to the width, its opacity and one of nine positions.", tags=True) +
      shot("filigrane", ("Un filigrane texte en bas à droite.", "A text watermark at the bottom right.")),
      S2)

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Écrire les fichiers", "Writing the files"), ("Format, poids, métadonnées, noms et destination.", "Format, weight, metadata, names and destination."), "batch.jpg", S3)

d.add(title(S3, ("Format et métadonnées", "Format and metadata")) +
      text(["Formats : identique à l'original, JPEG, PNG, WebP, HEIC, AVIF, JPEG 2000, TIFF, GIF, BMP, TGA, PSD, PDF, OpenEXR, ICO, ICNS. ICO et ICNS centrent l'image sur un carré transparent.",
            "Le curseur « Qualité » concerne JPEG, HEIC, AVIF, WebP et JPEG 2000. « Poids maximal » (en Ko) baisse la qualité au besoin pour tenir sous la limite ; 0 la désactive. « Convertir en sRGB » est recommandé pour le web et l'e-mail.",
            "Métadonnées : « Conserver », « Sans position GPS » ou « Tout effacer ». Le WebP n'en garde aucune."],
           ["Formats: same as source, JPEG, PNG, WebP, HEIC, AVIF, JPEG 2000, TIFF, GIF, BMP, TGA, PSD, PDF, OpenEXR, ICO, ICNS. ICO and ICNS center the image on a transparent square.",
            "The “Quality” slider applies to JPEG, HEIC, AVIF, WebP and JPEG 2000. “Maximum size” (in KB) lowers the quality as needed to stay under the limit; 0 turns it off. “Convert to sRGB” is recommended for the web and e-mail.",
            "Metadata: “Keep”, “No GPS location” or “Erase all”. WebP keeps none."], tags=True),
      S3)

d.add(title(S3, ("Noms et destination", "Names and destination")) +
      table((["Code", "Remplacé par"], ["Code", "Replaced by"]),
            [(["<code>{name}</code>", "nom d'origine"], ["<code>{name}</code>", "original name"]),
             (["<code>{n}</code>", "numéro sur trois chiffres, à partir du « Premier numéro »"], ["<code>{n}</code>", "three-digit number, starting at “First number”"]),
             (["<code>{date}</code>", "date du jour du traitement (AAAA-MM-JJ)"], ["<code>{date}</code>", "date of the processing day (YYYY-MM-DD)"]),
             (["<code>{w}</code> <code>{h}</code>", "largeur et hauteur du résultat"], ["<code>{w}</code> <code>{h}</code>", "width and height of the result"])]) +
      text(["Destination : sous-dossier « mSIZER » à côté de chaque original (par défaut), un autre dossier, ou « Remplacer », qui envoie l'original à la corbeille une fois la nouvelle version écrite. Un nom déjà pris reçoit un numéro."],
           ["Destination: a “mSIZER” subfolder next to each original (default), another folder, or “Replace”, which sends the original to the Trash once the new version is written. A name already taken gets a number."], tags=True),
      S3)

d.add(title(S3, ("Cartes de sortie", "Output cards")) +
      shot("sortie", ("Format, métadonnées et destination dépliés ; renommage actif.", "Format, metadata and destination open; renaming on.")),
      S3)

d.add(title(S3, ("Lancer le lot", "Running the batch")) +
      text("La barre du bas montre la progression et permet d'annuler. À la fin, elle indique le nombre de photos, la durée et le poids avant et après ; « Afficher dans le Finder » ouvre le résultat. Une photo en échec affiche son message dans la liste ; un avertissement s'affiche aussi sous chaque photo concernée (aucun sujet, aucun visage, poids maximal non atteint). Les photos sont traitées en parallèle sur les cœurs performance.",
           "The bottom bar shows progress and lets you cancel. When done it gives the number of photos, the time and the weight before and after; “Show in Finder” opens the result. A failed photo shows its message in the list; a warning also appears under each photo concerned (no subject, no face, maximum size not reached). Photos are processed in parallel on the performance cores.", tags=True) +
      shot("traite", ("Lot terminé : chaque photo porte son nouveau poids.", "Batch done: each photo shows its new weight."), width="92%"),
      S3)

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("RAW vers DNG", "RAW to DNG"), ("Trier les RAW, puis les convertir sans perte.", "Sort RAW files, then convert them losslessly."), "raw.jpg", S4, right=True)

d.add(title(S4, ("Trier", "Sorting")) +
      text("Dans l'onglet « RAW → DNG », déposer des RAW (RW2, CR2, CR3, NEF, ARW, RAF, ORF, PEF et d'autres) ou des dossiers. Une note posée dans Lightroom ou Bridge (fichier .xmp) est lue sans être modifiée. Filtres : tout, retenues, non triées, rejetées, étoiles. Tri par nom, date ou note.",
           "In the “RAW → DNG” tab, drop RAW files (RW2, CR2, CR3, NEF, ARW, RAF, ORF, PEF and more) or folders. A rating set in Lightroom or Bridge (.xmp file) is read without being changed. Filters: all, picks, unsorted, rejected, stars. Sort by name, date or rating.", tags=True) +
      shot("raw", ("La grille, avec étoiles et drapeaux.", "The grid, with stars and flags.")),
      S4)

d.add(title(S4, ("La visionneuse", "The viewer")) +
      shot("visionneuse", ("Grande image, bande de vignettes, histogramme et informations de prise de vue.", "Large image, filmstrip, histogram and shooting information."), width="92%") +
      table((["Touche", "Action"], ["Key", "Action"]),
            [(["← → ↑ ↓", "parcourir"], ["← → ↑ ↓", "browse"]),
             (["1 à 5, 0", "étoiles"], ["1 to 5, 0", "stars"]),
             (["P / X / U", "retenir, rejeter, effacer"], ["P / X / U", "pick, reject, clear"]),
             (["Espace", "zoom 100 %"], ["Space", "100% zoom"]),
             (["G / E / I", "grille, visionneuse, informations"], ["G / E / I", "grid, viewer, information"])]),
      S4)

d.add(title(S4, ("Convertir", "Converting")) +
      bullets([("Compression sans perte, activée au départ.", "Lossless compression, on by default."),
               ("Aperçu intégré : aucun, 1024, 1600 ou 2560 px.", "Embedded preview: none, 1024, 1600 or 2560 px."),
               ("Étoiles écrites dans le DNG ; une photo rejetée reçoit la note −1.", "Stars written into the DNG; a rejected photo gets rating −1."),
               ("Options : incorporer le RAW d'origine (fichier presque deux fois plus lourd) et vérifier chaque DNG pixel par pixel.", "Options: embed the original RAW (file almost twice as large) and verify every DNG pixel by pixel."),
               ("Destination : sous-dossier « DNG », à côté du RAW ou autre dossier. Fichier existant : numéroter, ignorer ou remplacer.", "Destination: “DNG” subfolder, next to the RAW or another folder. Existing file: number it, skip or replace."),
               ("À convertir : tout sauf les rejetées, les retenues, les affichées ou la sélection.", "To convert: all but rejected, picks, shown or selection."),
               ("Un fichier déjà au format DNG est copié tel quel.", "A file that is already DNG is copied as it is.")]) +
      note(("« Rejetées à la corbeille » déplace les RAW d'origine rejetés, après confirmation. C'est la seule action du module qui touche à vos originaux.",
            "“Rejected to Trash” moves the rejected original RAW files, after a confirmation. It is the only action in this module that touches your originals.")) +
      shot("converti", ("Conversion terminée.", "Conversion finished."), width="70%"),
      S4)

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.opener("5", ("Réglages et aide", "Settings and help"), ("Mises à jour, données enregistrées et questions fréquentes.", "Updates, stored data and common questions."), "more.jpg", S5)

d.add(title(S5, ("Réglages de l'appli", "App settings")) +
      text("La roue dentée (<kbd>⌘,</kbd>) ouvre les réglages. mSIZER cherche une nouvelle version une fois par jour sur GitHub, vérifie sa signature et l'installe hors traitement. La case se décoche, et un bouton lance la recherche à la main.",
           "The gear button (<kbd>⌘,</kbd>) opens the settings. mSIZER checks GitHub for a new version once a day, verifies its signature and installs it when no batch is running. You can untick this, and a button checks on demand.", tags=True) +
      shot("reglages", ("La fenêtre des réglages.", "The settings sheet."), width="68%") +
      text("La langue suit celle du Mac : français, anglais, espagnol ou italien (anglais sinon).",
           "The language follows your Mac: French, English, Spanish or Italian (English otherwise)."),
      S5)

d.add(title(S5, ("Questions fréquentes", "Common questions")) +
      table((["Question", "Réponse"], ["Question", "Answer"]),
            [(["Mes originaux sont-ils modifiés ?", "Non, sauf avec « Remplacer » (original à la corbeille) ou « Rejetées à la corbeille »."], ["Are my originals changed?", "No, except with “Replace” (original to the Trash) or “Rejected to Trash”."]),
             (["Pourquoi mon fond est-il blanc ?", "JPEG et BMP ne gardent pas la transparence. Choisir PNG, WebP, HEIC ou TIFF."], ["Why is my background white?", "JPEG and BMP have no transparency. Choose PNG, WebP, HEIC or TIFF."]),
             (["Où sont mes préréglages et mes notes ?", "Dans <code>~/Library/Application Support/mSIZER</code>."], ["Where are my presets and ratings?", "In <code>~/Library/Application Support/mSIZER</code>."]),
             (["Mes photos sont-elles envoyées ailleurs ?", "Le traitement se fait sur le Mac. La connexion sert à la recherche de mises à jour."], ["Are my photos uploaded anywhere?", "Processing happens on your Mac. The connection is used to look for updates."])]) +
      identity("mSIZER fait partie du DESKTOP MAC TOOLKIT. Licence MIT, sans garantie. Soutien facultatif : github.com/sponsors/starbudweiser.",
               "mSIZER is part of the DESKTOP MAC TOOLKIT. MIT license, no warranty. Optional support: github.com/sponsors/starbudweiser."),
      S5)
