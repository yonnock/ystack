---
name: pr-screenshots
description: Add or update screenshots in a GitHub PR body or an issue comment when the user asks to post them.
---

# Screenshots in einen PR oder ein Issue posten

Bilder als native GitHub-Anhänge hochladen: `gh --attach` (ab gh 2.99.0).
GitHub hostet sie unter `https://github.com/user-attachments/assets/...`, bei
privaten Repos nur für Berechtigte sichtbar.

**Ort:** In einem PR stehen die Bilder im PR-Text unter `## Screenshots`, damit
jeder sie an derselben Stelle findet. Ein Kommentar ist richtig bei Issues, bei
PRs anderer Autoren und wenn der User ihn verlangt. Schreibt das Repo etwas
anderes vor, gilt das Repo.

## Ablauf

1. `gh --version` prüfen. Unter 2.99.0 zuerst gh aktualisieren (im Repo über
   dessen Devbox/Toolchain); der Upload hängt daran.
2. Screenshots erzeugen und ansehen. Nur die gewünschten Ansichten posten;
   Zugangsdaten und private Nutzerdaten vorher aus den Bildern entfernen.
   Dateien mit Leerzeichen oder `@` im Namen auf einfache Namen kopieren.
3. Den aktuellen PR-Text holen und den Abschnitt darin schreiben. Vor jedem Bild
   kurz sagen, was es zeigt, und das Bild über seinen lokalen Pfad einbinden:
   `![Übersicht nach der Änderung](./shots/01-overview.png)`. gh ersetzt den
   Pfad beim Hochladen durch die Asset-URL.
4. Hochladen. `gh pr edit` ersetzt den ganzen Text, deshalb direkt davor prüfen,
   dass ihn niemand geändert hat:

```bash
gh pr view "$PR" --json body --jq .body > base.md && cp base.md body.md
# body.md bearbeiten, dann:
gh pr view "$PR" --json body --jq .body | cmp - base.md &&
  gh pr edit "$PR" --body-file body.md \
    --attach ./shots/01-overview.png --attach ./shots/02-detail.png
```

   Gleiches Flag bei `gh pr create`, `gh issue create`, `gh issue comment`.
   Bis 50 Dateien pro Aufruf; PNG, JPEG, GIF, WebP, SVG, MP4, MOV, WebM. Nicht
   referenzierte Dateien hängt gh ans Ende, außerhalb des Abschnitts.
5. Fertig, wenn der veröffentlichte Text (`gh pr view "$PR" --json body --jq .body`)
   für jedes Bild eine `user-attachments/assets`-URL zeigt.

## Aktualisieren

Schritte 3 bis 5 wiederholen und nur die veralteten Bilder an ihrer Stelle
ersetzen. Unveränderte Bilder behalten ihre URL.
