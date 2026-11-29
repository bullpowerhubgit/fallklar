# FallKlar

Unterlagen-Assistent für die Sozialberatung: prüft hochgeladene Dokumente gegen eine frei definierbare Checkliste, zeigt die Fundstellen und lässt einen Menschen entscheiden. Bewusst ohne KI – die Suche ist regelbasiert und damit nachvollziehbar.

**Live:** [Browser-Fassung öffnen](https://bullpowerhubgit.github.io/fallklar/)

> Demonstrator ausschließlich für erfundene Testdaten. Kein produktionsreifes System, keine medizinische oder rechtliche Prüfung.

## Zwei Fassungen

| Fassung | Ort | Technik |
|---|---|---|
| Browser | [`index.html`](index.html) | eine HTML-Datei, reines JavaScript, PDF-Text über pdf.js; Dokumente verlassen das Gerät nicht |
| Lokal | [`FallKlar/`](FallKlar/) | Python 3.11+, Streamlit, pypdf; Suchlogik getrennt in `engine.py` mit automatisierten Tests |

## Was es kann

- PDF (Text) und TXT einlesen, mit Grenzen für Dateigröße und Seitenzahl
- Checkliste mit Suchbegriffen je Prüfpunkt, frei bearbeitbar
- Fundstellen mit Datei, Seite und Textauszug
- Manuelle Entscheidung und Prüfnotiz je Prüfpunkt
- Rückfrage-Entwurf nur für manuell bestätigte fehlende Unterlagen, kein Versand
- Export als JSON (mit Dokument-Hashes) und CSV (gegen Formel-Injektion abgesichert)

## Lokale Fassung starten

```bash
git clone https://github.com/bullpowerhubgit/fallklar.git
cd fallklar/FallKlar
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Windows und weitere Hinweise: [`FallKlar/README.md`](FallKlar/README.md).

## Tests

```bash
cd FallKlar
python -m unittest -v                          # Suchlogik und Start der Oberfläche
python3 ../.github/scripts/check_pages.py      # Browser-Fassung: HTML und Skript-Syntax
```

Beides lässt sich als Workflow „Prüfung" über GitHub Actions starten (Python 3.11 und 3.12, dazu `ruff`).

## Bewusste Grenzen

Keine OCR, keine semantische Erkennung (auch „Einwilligung fehlt" erzeugt einen Treffer), keine Prüfung von Unterschrift, Gültigkeit oder Anspruch, kein Login und keine Datenbank. Die vollständige Liste steht in [`FallKlar/README.md`](FallKlar/README.md).

## Datenschutz

Keine Aufrufe externer KI-Dienste. Die Browser-Fassung lädt einmalig die Bibliothek pdf.js von cdnjs; die Dokumente selbst werden nicht übertragen. Die lokale Fassung läuft nur auf `localhost`, die Streamlit-Nutzungsstatistik ist abgeschaltet.

## Kontakt

AIITEC · Rudolf Sarkany · <aiitecbuuss@gmail.com> · [aiitec.online](https://www.aiitec.online/)

© 2026 Rudolf Sarkany. Alle Rechte vorbehalten. Der Quelltext ist einsehbar, aber nicht zur Weiterverwendung freigegeben.
