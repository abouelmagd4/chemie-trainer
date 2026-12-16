# Medizin-Trainer Bochum

Quiz-Website für das 1. Semester Medizin (RUB, WS 2026/27): mehrere Fächer, Altfragen ★ und neue Varianten, Skript-PDFs (Deutsch + Ägyptisch) und arabische Übersetzung jeder Frage.

- Chemie: Stunde 1–12
- Anatomie I: Vorlesung 1–4 (weitere folgen)
- Terminologie für die Klausur: ganzes Lernbuch unter `/termi-klausur/` (offline, eigener Home-Bildschirm-Eintrag)

Live: https://chemie-1semester-abouelmagd.pages.dev

## Chemie neu (Lernbuch)

Web-Buch unter `pdf/chemie-neu/` (nur mit Anmeldung, wie alle Skripte), Kachel „Chemie neu“ neben Chemie.
Prüfungsmodus pro Kapitel (`src/chemie_neu/quiz.js` + `quiz.css`, von `patch.py` eingebaut): liest die Altfragen beim Laden aus dem Buch, Ergebnisse in `localStorage.chnQ` und in der Cloud unter `user_data.data.chn`.
Originalfragen: `src/chemie_neu/altshots.py` schneidet jede zitierte Altfrage aus dem Klausur-PDF aus (`pdf/chemie-neu/alt/*.webp` + `map.json`, Scans per tesseract). Braucht `pip install pymupdf` und `apt install tesseract-ocr-deu`.
Aktualisieren, wenn neue Kapitel fertig sind:

```bash
bash src/chemie_neu/update.sh          # kopiert web/index.html + Chemie_Buch.pdf aus /mnt/project-files/chemie
bash src/chemie_neu/update.sh --build  # baut das Buch vorher neu
```
