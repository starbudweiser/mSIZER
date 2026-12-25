# mSIZER: user guide

Version 1.4.0 · macOS 15 or later (Apple Silicon) · DESKTOP MAC TOOLKIT

mSIZER resizes, crops, retouches, watermarks, renames and converts photos in batches. A second tab sorts RAW files and converts them to DNG.

## 1. Install

Download the [latest release](https://github.com/starbudweiser/mSIZER/releases/latest), unzip it and move `mSIZER.app` to Applications.

## 2. Getting started

1. Drag photos or folders onto the window, or click "Add photos" (⌘O). Subfolders are included. All image formats are accepted except SVG and PDF.
2. Tick the operations you want, or choose a preset.
3. Check the preview with "Before" and "After". The result size is shown in pixels.
4. Click "PROCESS".

![Main window](img/principale-en.png)

A cross on hover removes a photo from the list; "Clear list" removes them all.

## 3. Presets

| Preset | Effect |
| --- | --- |
| Web | long side 1920 px, quality 80% |
| E-mail | 1280 px, 300 KB max, metadata erased |
| Instagram portrait | 4:5 crop, 1080 px wide |
| Square | 1:1 crop, 1080 px |
| Light WebP | 1920 px in WebP |
| Light HEIC | original size, HEIC 70% |
| Thumbnails | 400 px, metadata erased |
| Erase metadata | original size, quality 95% |

"Save current settings" creates your own preset, which you can delete under "My presets". A preset does not change the destination or logo you chose.

"Social networks" has the exact sizes for Instagram, Facebook, X, LinkedIn, YouTube, TikTok, Pinterest, Snapchat, WhatsApp, Discord and Twitch: JPEG at 90%, no GPS location, manual framing locked to the right ratio. Profile pictures are centered on the face.

## 4. Image operations

### Resize
Long side, width, height, percentage, "Fit in box" (whole photo) or "Fill" (excess cut off). "Never enlarge" is ticked by default.

### Crop
Ratios 1:1, 4:3, 3:2, 16:9, 4:5, 9:16 or custom, with nine areas to keep. In "Manual" mode, drag the handles on the "Before" tab. Each photo keeps its own framing; "Apply to all" copies it, "Whole frame" resets it, and the ratio can be locked. "Center on the face" replaces the crop when a face is detected.

![Manual crop](img/recadrage-en.png)

### Background
Apple Vision detects the subject, with nothing to download. The background becomes transparent, white, black, a color or a blur. "Edge shrink" and "Edge softening" refine the cut-out. JPEG and BMP have no transparency, so the background is white. If no subject is detected, the background is kept.

![Background removal](img/fond-en.png)

### Rotation, adjustments, watermark
- Rotate 90° or 180°, flip horizontally or vertically. EXIF orientation is applied automatically.
- Auto enhance, brightness, contrast, saturation, sharpness, black and white.
- Text watermark (light or dark) or image logo: size, opacity, nine positions.

![Watermark](img/filigrane-en.png)

## 5. Output

**Formats**: same as source, JPEG, PNG, WebP, HEIC, AVIF, JPEG 2000, TIFF, GIF, BMP, TGA, PSD, PDF, OpenEXR, ICO, ICNS. ICO and ICNS center the image on a transparent square.

**Quality and weight**: quality applies to JPEG, HEIC, AVIF, WebP and JPEG 2000. "Maximum size (KB)" lowers it as needed; 0 turns the limit off. "Convert to sRGB" is recommended for the web and e-mail.

**Metadata**: keep, no GPS location, or erase all. WebP does not keep metadata.

**Renaming**: `{name}` (original name), `{n}` (three-digit number), `{date}` (date of the processing day), `{w}` and `{h}` (dimensions).

**Destination**: a "mSIZER" subfolder next to each original (default), another folder, or "Replace" (the original goes to the Trash once the new file is written). No existing file is overwritten: a number is added to the name.

![Output cards](img/sortie-en.png)

While a batch runs, the bottom bar shows progress and lets you cancel. When done: number of photos, time, weight before and after, and "Show in Finder". After processing, a warning appears under each photo concerned: no subject detected (background kept), no face detected (normal crop) or maximum size not reached.

## 6. RAW to DNG

Open the "RAW → DNG" tab and drop RAW files (RW2, CR2, CR3, NEF, ARW, RAF, ORF, PEF and more) or folders. LibRaw does the decoding; Foveon sensors are not converted.

![RAW grid](img/raw-en.png)

### Sorting
- Grid and viewer (histogram, clipped shadows, blown highlights, shooting information).
- Stars, picks and rejects; filters, and sorting by name, date or rating.
- Lightroom or Bridge ratings (.xmp files) are read without being changed.

| Key | Action |
| --- | --- |
| Arrows | browse |
| 1 to 5, 0 | stars |
| P, X, U | pick, reject, clear |
| Space | 100% zoom |
| G, E, I | grid, viewer, information |
| Return, Esc | open, back to grid |

![Viewer](img/visionneuse-en.png)

### Converting
Lossless compression, embedded preview (none, 1024, 1600 or 2560 px), stars in the DNG (a rejected photo gets −1), embedded original RAW, pixel by pixel verification. Destination: "DNG" subfolder, next to the RAW or another folder. Existing file: number it, skip or replace. Scope: all but rejected, picks, shown or selection. A file that is already DNG is copied as it is.

"Rejected to Trash" moves the rejected originals after a confirmation.

## 7. Settings and data

The gear button (⌘,) handles updates: a daily check on GitHub, signature verification, installation when no batch is running. Automatic installation can be turned off.

![Settings](img/reglages-en.png)

Your presets and RAW ratings: `~/Library/Application Support/mSIZER`. The language follows your Mac (French, English, Spanish, Italian; English otherwise).

## 8. About

Starbudweiser & Claude Code (Anthropic). MIT License, © 2026 Starbudweiser. Provided as is, without warranty: keep a copy of your originals. Inspired by Photo Bulk Editor, not affiliated with it. Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
