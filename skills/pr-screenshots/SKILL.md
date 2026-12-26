---
name: pr-screenshots
description: Add or update screenshots in a GitHub PR or issue comment when the user asks to post them.
---

# Screenshots in einen PR oder ein Issue posten

Bilder als native GitHub-Anhänge hochladen: `gh --attach` (ab gh 2.99.0).
GitHub hostet sie unter `https://github.com/user-attachments/assets/...`, bei
privaten Repos nur für Berechtigte sichtbar.

## Ablauf

1. `gh --version` prüfen. Unter 2.99.0 zuerst gh aktualisieren (im Repo über
   dessen Devbox/Toolchain); der Upload hängt daran.
2. Screenshots erzeugen und ansehen. Nur die gewünschten Ansichten posten;
   Zugangsdaten und private Nutzerdaten vorher aus den Bildern entfernen.
   Dateien mit Leerzeichen oder `@` im Namen auf einfache Namen kopieren.
3. Den Kommentar als Markdown-Datei schreiben. Vor jedem Bild kurz sagen, was es
   zeigt, und das Bild über seinen lokalen Pfad einbinden:
   `![Übersicht nach der Änderung](./shots/01-overview.png)`. gh ersetzt den
   Pfad beim Hochladen durch die Asset-URL.
4. Posten:

```bash
gh pr comment "$PR" --body-file comment.md \
  --attach ./shots/01-overview.png \
  --attach './shots/02-detail.png#Detailansicht'
```

   Gleiches Flag bei `gh pr create`, `gh issue create`, `gh issue comment`.
   Bis 50 Dateien pro Aufruf; PNG, JPEG, GIF, WebP, SVG, MP4, MOV, WebM. Text
   nach `#` ist der Alt-Text. Nicht referenzierte Dateien hängt gh ans Ende.
5. Fertig, wenn der veröffentlichte Kommentar (`gh api .../issues/comments/<id> --jq .body`)
   für jedes Bild eine `user-attachments/assets`-URL zeigt.

## Aktualisieren

Denselben Befehl mit `--edit-last` wiederholen. Er ersetzt deinen neuesten
Kommentar in diesem PR oder Issue; vorher prüfen, dass das der
Screenshot-Kommentar ist. So bleibt eine Bildserie in einem Kommentar.
