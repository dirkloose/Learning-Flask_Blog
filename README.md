# Flask Blog

Ein kleiner Blog mit [Flask](https://flask.palletsprojects.com/), entstanden als Lernprojekt.
Posts lassen sich anzeigen, hinzufügen, bearbeiten, löschen und liken. Gespeichert wird in einer JSON-Datei, eine Datenbank ist nicht nötig.

## Funktionen

- **Übersicht:** Alle Posts auf der Startseite, jeweils mit Autor, Titel und Inhalt
- **Hinzufügen:** Formular unter `/add`
- **Bearbeiten:** Vorausgefülltes Formular unter `/update/<id>`
- **Löschen:** Delete-Button mit Rückfrage im Browser
- **Liken:** Like-Button, der die Likes pro Post zählt
- **Speicherung:** Alle Posts liegen in `posts.json` und bleiben nach einem Neustart erhalten

## Voraussetzungen

- Python 3.12 oder neuer
- [uv](https://docs.astral.sh/uv/) für Abhängigkeiten und virtuelle Umgebung

## Installation

```bash
git clone https://github.com/dirkloose/Learning-Flask_Blog.git
cd Learning-Flask_Blog
uv sync
```

`uv sync` legt die virtuelle Umgebung `.venv` an und installiert die Pakete genau in den Versionen aus `uv.lock`.

## Starten

```bash
uv run app.py
```

Der Blog läuft dann unter http://localhost:5000 im Debug-Modus, Änderungen am Code werden automatisch neu geladen.

Einen anderen Port wählst du über die Umgebungsvariable `PORT`. Das ist auf macOS oft nötig, weil dort der AirPlay-Empfänger Port 5000 belegt.

Am einfachsten legst du dafür eine Datei `.env` im Projektordner an (sie ist in `.gitignore` und landet nicht im Repo):

```bash
PORT=8080
```

und startest mit:

```bash
uv run --env-file .env app.py
```

Damit du `--env-file` nicht jedes Mal angeben musst, kannst du `export UV_ENV_FILE=.env` in deine `~/.zshrc` eintragen. Ohne `.env` geht es auch einmalig mit `PORT=8080 uv run app.py`.

In PyCharm trägst du die Datei in der Run-Konfiguration ein: **Edit Configurations…** → **Paths to ".env" files** → `.env` auswählen. Danach nutzt jeder Run und Debug den Port aus `.env`.

Alternativ mit dem Flask-Befehl:

```bash
uv run flask --app app run --debug
```

### In Codio

```bash
pip install flask
python3 app.py
```

Danach die App über den Button „Open Flask Application“ öffnen. Codio erwartet Port 5000, deshalb dort `PORT` nicht setzen.

## Projektstruktur

```
.
├── app.py                  # Flask-App: Routen und Lesen/Schreiben von posts.json
├── posts.json              # Gespeicherte Posts
├── pyproject.toml          # Projektdaten und Abhängigkeiten
├── uv.lock                 # Fest gepinnte Paketversionen
├── static/
│   └── style.css           # Styles für alle Seiten
└── templates/
    ├── layout.html         # Grundgerüst: <head>, Navigation, Inhaltsbereich
    ├── index.html          # Startseite mit allen Posts
    ├── add.html            # Seite "Post hinzufügen"
    ├── update.html         # Seite "Post bearbeiten"
    ├── _post_form.html     # Gemeinsames Formular für add.html und update.html
    └── _icons.html         # Makro icon() mit SVG-Icons für die Buttons
```

Templates mit `_` am Anfang sind Bausteine, die in andere Templates eingebunden werden, und keine eigenen Seiten.

## Routen

| Route | Methode | Funktion |
|---|---|---|
| `/` | GET | Alle Posts anzeigen |
| `/add` | GET | Formular für einen neuen Post |
| `/add` | POST | Neuen Post speichern |
| `/update/<id>` | GET | Formular mit den Daten des Posts |
| `/update/<id>` | POST | Änderungen speichern |
| `/delete/<id>` | POST | Post löschen |
| `/like/<id>` | GET | Likes des Posts um 1 erhöhen |

Gibt es keinen Post mit der angegebenen `id`, antworten `update`, `delete` und `like` mit **404 Not Found**.

## Datenformat

`posts.json` enthält eine Liste von Posts:

```json
[
    {
        "id": 1,
        "author": "John Doe",
        "title": "First Post",
        "content": "This is my first post.",
        "likes": 1
    }
]
```

- **`id`:** Wird beim Hinzufügen vergeben, als höchste vorhandene `id` plus 1.
- **`likes`:** Ist optional. Posts ohne dieses Feld zählen ab 0.
- **Fehlende Datei:** Gibt es `posts.json` nicht, startet der Blog mit einer leeren Liste.

## Hinweise

Der Blog ist ein Lernprojekt und nicht für den öffentlichen Betrieb gedacht:

- **Kein Login:** Jeder Besucher kann Posts anlegen, ändern und löschen.
- **Likes:** Jeder Aufruf von `/like/<id>` zählt als Like, auch mehrfach von derselben Person.
- **Gleichzeitige Zugriffe:** Die JSON-Datei wird bei jeder Änderung komplett neu geschrieben. Schicken zwei Leute exakt gleichzeitig etwas ab, kann eine Änderung verloren gehen.
- **Debug-Modus:** `app.py` startet mit `debug=True`. Das ist nur für die Entwicklung gedacht.
