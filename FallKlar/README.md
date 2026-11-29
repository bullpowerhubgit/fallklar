# FallKlar – lokaler Demonstrator

Ausschließlich für erfundene Daten. Kein produktionsreifes System, keine zugesicherte Datenschutzkonformität, kein Medizinproduktversprechen.

## Start
Voraussetzung: Python 3.11 oder 3.12 und Internetzugang für die erstmalige Paketinstallation.
ZIP entpacken, Terminal im entpackten Ordner öffnen.

Windows:
```
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

macOS / Linux:
```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```
Im Browser die vom Terminal angezeigte lokale Adresse öffnen. Terminal geöffnet lassen. Beenden mit Strg+C. Den Server nicht öffentlich freigeben. App immer aus diesem Ordner starten, damit die lokale Streamlit-Konfiguration geladen wird.

## Testablauf
1. Bestätigen, dass nur erfundene Daten verwendet werden.
2. Beide TXT-Dateien aus beispiele hochladen.
3. Anmeldeformular und Musternachweis liefern Suchhinweise; Einwilligung wird nicht gefunden.
4. Fundstellen ansehen und Entscheidungen manuell setzen.
5. Einwilligung als manuell bestätigt fehlend markieren; Rückfrageentwurf erscheint.
6. JSON und CSV exportieren.

## Enthalten
- PDF-Textextraktion und UTF-8-TXT, begrenzte Uploadgröße.
- Frei bearbeitbare JSON-Checkliste und regelbasierte Suchbegriffe.
- Fundstellen mit Datei, Seite, Textauszug; keine KI-Inferenz.
- Manuelle Entscheidung und Prüfnotiz pro Checklistenpunkt.
- Rückfrageentwurf nur für manuell bestätigte fehlende Unterlagen; kein Versand.
- JSON-Bericht mit Dokument-Hashes und CSV-Export.
- Sechs automatisierte Tests der Suchlogik und zwei Starttests der Oberfläche.

## Tests
```
python -m unittest -v
```
Den Python-Befehl der virtuellen Umgebung verwenden, falls notwendig.

## Bewusste Grenzen
Keine OCR: Bildscans ohne Text können nicht geprüft werden. Keine semantische Erkennung: Auch 'Einwilligung fehlt' enthält den Suchbegriff und erzeugt einen Hinweis. Keine Unterschrifts-, Gültigkeits-, Identitäts- oder Anspruchsprüfung. Keine automatische Erkennung widersprüchlicher Adressen. Kein Ersatz für Fachsoftware. Kein PDF-Bericht, keine Schnittstellen, keine automatische Nachricht.

Kein Login, keine Rollen, keine Datenbank, kein revisionssicheres Auditlog, keine geprüfte Mandantentrennung. Prüfentscheidungen liegen in der Browsersitzung; geänderte Dokumente oder Regeln setzen die Zuordnung zurück. Keine dauerhafte Speicherung durch Anwendungscode, aber Streamlit/Browser und Betriebssystem können temporäre Daten, Speicherabbilder oder Downloads vorhalten. Zurücksetzen ist keine garantierte sichere Löschung; Sitzung schließen und Prozess beenden. Keine Zusicherung für fremdes Hosting.

Keine Aufrufe externer KI-Anbieter. Streamlit-Nutzungsstatistik ist in der Konfiguration deaktiviert. Abhängigkeiten müssen vor produktivem Einsatz sicherheitsgeprüft, fixiert und regelmäßig aktualisiert werden. PDF-Verarbeitung ist nicht in einer Sandbox isoliert; ausschließlich selbst erstellte Testdateien verwenden.

## Vor einem echten Pilotbetrieb
Fachliche Anforderungen, Datenschutz und KDG/DSGVO-Anwendbarkeit, Verträge, Berechtigungen, Verschlüsselung, Protokollierung, Löschung, Sicherheitsprüfung, Betriebsverantwortung und regulatorische Zweckbestimmung mit qualifizierten Verantwortlichen klären. Das Paket ist keine Rechtsberatung.

## Validierungsstatus
Suchlogik wird durch sechs mitgelieferte Tests geprüft; zwei weitere Tests prüfen, dass die Oberfläche fehlerfrei startet und eine ungültige Checkliste meldet. Datei-Upload, PDF-Verarbeitung und Export in der Oberfläche müssen nach Installation vor Ort getestet werden. Nicht als vollständig end-to-end-getestet ausgeben.
