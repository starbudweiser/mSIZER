"""mSIZER, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Redimensionner, recadrer, filigraner et convertir des photos par lots sur Mac, et passer des RAW en DNG.",
         "Resize, crop, watermark and convert photos in batches on Mac, and turn RAW files into DNG."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Pourquoi mSIZER", "Why mSIZER"),
         ("Préparer cinquante photos pour un site ou un envoi revient à répéter les mêmes gestes cinquante fois. mSIZER les règle une fois et les applique à toute la liste.",
          "Getting fifty photos ready for a website or an e-mail means doing the same steps fifty times. mSIZER lets you set them once and runs them on the whole list."),
         "start.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mSIZER", "What mSIZER does")) +
      cards([("Traitement par lots", "Taille, recadrage, rotation, retouches, filigrane, format, métadonnées et nom des fichiers, appliqués à des centaines de photos en un clic.",
              "Batch processing", "Size, crop, rotation, adjustments, watermark, format, metadata and file names, applied to hundreds of photos in one click."),
             ("Aperçu avant et après", "La photo choisie montre le résultat en direct, avec ses dimensions en pixels, avant que quoi que ce soit soit écrit.",
              "Before and after preview", "The selected photo shows the result live, with its pixel size, before anything is written."),
             ("Fond et visage", "Vision d'Apple détecte le sujet pour remplacer le fond, et le visage pour centrer un portrait. Il n'y a rien à télécharger.",
              "Background and face", "Apple Vision finds the subject to replace the background, and the face to center a portrait. Nothing to download."),
             ("RAW vers DNG", "Un second onglet trie les RAW (étoiles, retenues, rejets) puis les convertit en DNG sans perte.",
              "RAW to DNG", "A second tab sorts RAW files (stars, picks, rejects) and converts them to lossless DNG.")]),
      ("Présentation", "Overview"))

d.add(title(("Fenêtre", "Window"), ("La fenêtre principale", "The main window")) +
      shot("principale", ("À gauche les réglages, au centre la liste des photos, à droite l'aperçu.",
                          "Settings on the left, the photo list in the middle, the preview on the right.")),
      ("Présentation", "Overview"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Comment ça marche", "How it works"),
         ("Déposer, régler, traiter.", "Drop, set, process."),
         "batch.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Déposer les photos.</b> Des fichiers ou des dossiers entiers, ou le bouton « Ajouter des photos » (<kbd>⌘O</kbd>).",
              "<b>Drop your photos.</b> Files or whole folders, or the “Add photos” button (<kbd>⌘O</kbd>)."),
             ("<b>Choisir les opérations.</b> Cocher les cartes utiles, ou partir d'un préréglage ou d'un format de réseau social.",
              "<b>Pick the operations.</b> Tick the cards you need, or start from a preset or a social network format."),
             ("<b>Vérifier l'aperçu.</b> Passer de « Avant » à « Après » pour contrôler une photo.",
              "<b>Check the preview.</b> Switch between “Before” and “After” to check a photo."),
             ("<b>Traiter.</b> Par défaut, les nouvelles versions vont dans un sous-dossier « mSIZER » et les originaux restent en place.",
              "<b>Process.</b> By default the new versions go to a “mSIZER” subfolder and the originals stay where they are.")]) +
      note(("Un nom déjà pris reçoit un numéro : aucun fichier existant n'est écrasé. L'option « Remplacer » envoie l'original à la corbeille.",
            "A name already taken gets a number: no existing file is overwritten. The “Replace” option sends the original to the Trash.")),
      ("Fonctionnement", "How it works"))

d.add(title(("Arrière-plan", "Background"), ("Remplacer le fond", "Replacing the background")) +
      shot("fond", ("Le sujet est détouré et le fond devient transparent, blanc, noir, uni ou flouté. Le damier montre la transparence.",
                    "The subject is cut out and the background becomes transparent, white, black, a color or a blur. The checkerboard shows transparency.")),
      ("Fonctionnement", "How it works"))

d.add(title(("RAW → DNG", "RAW → DNG"), ("Trier et convertir", "Sort and convert")) +
      shot("raw", ("La grille du module RAW, avec étoiles, photos retenues et photos rejetées.",
                   "The RAW module grid, with stars, picks and rejects.")),
      ("Fonctionnement", "How it works"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites de mSIZER.", "Facts and limits of mSIZER."),
         "more.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.4.0 · licence MIT"], ["Version", "1.4.0 · MIT license"]),
             (["Système", "macOS 15 ou plus · Apple Silicon"], ["System", "macOS 15 or later · Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Sorties", "JPEG, PNG, WebP, HEIC, AVIF, JPEG 2000, TIFF, GIF, BMP, TGA, PSD, PDF, OpenEXR, ICO, ICNS"], ["Outputs", "JPEG, PNG, WebP, HEIC, AVIF, JPEG 2000, TIFF, GIF, BMP, TGA, PSD, PDF, OpenEXR, ICO, ICNS"]),
             (["Moteurs", "Core Image, ImageIO, Vision, libwebp, LibRaw"], ["Engines", "Core Image, ImageIO, Vision, libwebp, LibRaw"])]) +
      h3(("Les limites", "The limits")) +
      bullets([("Les fichiers SVG et PDF ne sont pas acceptés en entrée.", "SVG and PDF files are not accepted as input."),
               ("Le WebP ne conserve pas les métadonnées.", "WebP output does not keep metadata."),
               ("Les capteurs Foveon ne sont pas convertis en DNG.", "Foveon sensors are not converted to DNG."),
               ("Fourni sans garantie : gardez une copie de vos originaux avant de les remplacer.", "Provided without warranty: keep a copy of your originals before replacing them.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mSIZER fait partie du DESKTOP MAC TOOLKIT.", "mSIZER is part of the DESKTOP MAC TOOLKIT.") +
      text(["mSIZER est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mSIZER</b>. Il s'inspire de Photo Bulk Editor, sans lien avec ce logiciel."],
           ["mSIZER is released under the <b>MIT license</b>, as is and without warranty. Source code is at <b>github.com/starbudweiser/mSIZER</b>. It is inspired by Photo Bulk Editor and not affiliated with it."], tags=True) +
      note(("<b>Soutenir le projet</b> : facultatif, sans contrepartie. github.com/sponsors/starbudweiser",
            "<b>Support the project</b>: optional, no reward expected. github.com/sponsors/starbudweiser")) +
      stats([("15", ("formats de sortie", "output formats")), ("11", ("réseaux sociaux", "social networks")), ("4", ("langues", "languages")), ("1.4.0", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
