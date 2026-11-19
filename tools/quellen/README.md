# Quellen für die lokalen Fotos und den Kopfbereich-Film

Aus diesen Dateien erzeugt `../build_photos.py` die lokalen Fotos in `wach-auf-redesign/media/`:

```
cd tools
python -I build_photos.py quellen ../wach-auf-redesign/media
```

| Datei | Herkunft | Ergebnis |
|---|---|---|
| `lobpreis.jpg` | WordPress-Mediathek von wach-auf.com: `2025/12/Image-ecran-dacceuil-scaled-1.jpg` (Foto auf der bisherigen Über-uns-Seite). | `lobpreis-gemeinsam.jpg` (Abschnitt „Gemeinsam mit Gemeinden vor Ort“) |
| `stephane-profil.png` | Rundes Profilbild von Stéphane (Bildschirmfoto, 285 × 272), am 18. 11. 2026 zum Ausprobieren geschickt. Originaldatei noch erfragen. | `team-stephane.jpg` (Leitungsteam) |
| `stephane.jpg` | WordPress-Mediathek: `2026/11/stephane_changa_profil_image.jpeg` (hochgeladen am 8. 11. 2026, 1066 × 1600). Voriges Porträt, derzeit nicht verwendet. | – |
| `newfire-2024/` | Die 10 Fotos (1440 × 960) aus dem gemeinsamen Instagram-Beitrag von @essen.newfire und @wach_auf_e.v vom 6. 1. 2024 (https://www.instagram.com/p/C1w_djIIqgK/), am 18. 11. 2026 in der Reihenfolge des Beitrags geladen (`newfire-2024-01.jpg` … `-10.jpg`). Fotos: @julialthoff und @holgerkayser – Erlaubnis noch einholen, Originale erfragen. | `newfire-2024-NN.jpg` (unverändert) und `newfire-2024-NN-klein.jpg` (360 × 240), Fotostrecke NEW FIRE im Abschnitt „Gemeinsam mit Gemeinden vor Ort“ |

## Kopfbereich-Film

Aus den beiden Originalen in `fulda-2024/` erzeugt `../build_hero.py` den Film im Kopfbereich der Startseite:

```
cd tools
python -I build_hero.py quellen ../wach-auf-redesign/media
```

| Datei | Herkunft | Ergebnis |
|---|---|---|
| `fulda-2024/TAG 2.mp4`, `fulda-2024/TAG 3.mp4` | Highlight-Videos von Tag 2 und Tag 3 der Erweckungskonferenz Fulda 2024 (Oktober 2024), 4K (3840 × 2160), je 30 s, am 19. 11. 2026 von Arthur als Originale bereitgestellt. Je ~150 MB, deshalb nicht in git (`.gitignore`); bei Bedarf bei Arthur erfragen. | `hero-fulda-2024.mp4` (quer), `hero-fulda-2024-hoch.mp4` (Handy), `hero-poster.jpg`, `hero-poster-hoch.jpg` |

Verwendet wird nur das Filmmaterial zwischen dem roten Titel „FULDA TAG 2/3“ am Anfang und der Schrifttafel am Ende
(„DAS BESTE KOMMT NOCH“ bzw. „SEIN VOLK WIRD ZUSAMMENGEFÜHRT“), erst Tag 2, dann Tag 3, ohne Ton.
