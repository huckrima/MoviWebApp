# MoviWebApp

Python/Flask-Lernprojekt: lokale Filmlisten für mehrere Benutzerprofile mit SQLite und Film-Metadaten aus OMDb.

## Lokal starten

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OMDB_API_KEY="DEIN_EIGENER_SCHLUESSEL"
python app.py
```

Danach http://127.0.0.1:5001 öffnen. Ein eigener OMDb-Schlüssel ist nur für die Filmsuche nötig. Schlüssel nicht in Git einchecken. Der zuvor im Repository eingecheckte Schlüssel ist nicht mehr in der aktuellen Konfiguration enthalten; er muss beim Anbieter rotiert werden.

## Projektstatus

Lernprojekt für die lokale Ausführung. Die Benutzerprofile sind keine authentifizierten Konten. Nicht als öffentliche Mehrbenutzer-Anwendung bereitstellen; Authentifizierung, CSRF-Schutz und produktive Konfiguration fehlen.
