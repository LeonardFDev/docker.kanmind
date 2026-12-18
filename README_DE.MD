# KanMind

[🇬🇧 English version](README.MD)

## Beschreibung

Dieses Projekt wurde als Lernprojekt entwickelt, um die Entwicklung einer Webanwendung mit Django und Django REST Framework praktisch zu erlernen und anzuwenden. Der Schwerpunkt liegt auf der Entwicklung einer REST API, der Umsetzung einer tokenbasierten Authentifizierung sowie der Verarbeitung von HTTP-Anfragen.

Das Projekt stellt eine auf Django basierende REST API bereit, die die Kommunikation zwischen einem Frontend und dem Backend ermöglicht. Zur Demonstration der API wird ein bereitgestelltes Frontend verwendet, das die implementierten Endpunkte nutzt. Der Fokus dieses Projekts liegt auf der Entwicklung und Implementierung des Backends.

Die API wurde mit Django REST Framework umgesetzt und verwendet rest_framework.authentication.TokenAuthentication zur Authentifizierung geschützter Endpunkte.


zur Website: [KanMind](https://leonard-fritzmann.developerakademie.net/kanmind/index.html)

---

# Features

* REST API auf Basis von Django REST Framework
* Token-basierte Authentifizierung über `rest_framework.authtoken`
* Verwendung von Django REST Framework `TokenAuthentication`
* SQLite Datenbank für lokale Entwicklung
* Modulare Django-Struktur mit eigenen Django-Apps
* Erweiterbare API-Struktur über Django Views und URL-Routing

---

# Technologien

| Technologie           | Version             |
| --------------------- | ------------------- |
| Python                | 3.13.3              |
| Django                | 6.0.6               |
| Django REST Framework | 3.17.1              |
| Django Cors Headers   | 4.9.0               |
| Datenbank             | SQLite3             |
| Authentifizierung     | TokenAuthentication |

---

# Voraussetzungen

Folgende Software wird benötigt:

* Python 3.13.3 oder höher
* pip
* Git

Das Projekt wurde unter Windows entwickelt.

Da es sich um eine Django Web API handelt, sollte die Anwendung grundsätzlich auch unter anderen Betriebssystemen mit Python-Unterstützung lauffähig sein.

Mögliche Betriebssysteme:

* Windows
* Linux
* macOS

---

# Installation

## 1. Repository herunterladen

Repository klonen:

```bash
git clone [REPOSITORY_URL]
```

In das Projektverzeichnis wechseln:

```bash
cd [PROJECT_DIRECTORY]
```

---

## 2. Virtuelle Umgebung erstellen

Es wird empfohlen, eine virtuelle Python-Umgebung zu verwenden.

Erstellen:

```bash
python -m venv venv
```

Aktivieren unter Windows:

```bash
venv\Scripts\activate
```

Aktivieren unter Linux/macOS:

```bash
source venv/bin/activate
```

---

## 3. Abhängigkeiten installieren

Die benötigten Python-Pakete installieren:

```bash
pip install -r requirements.txt
```

---

# Projektkonfiguration

## Umgebungsvariablen

Aktuell werden keine zusätzlichen Umgebungsvariablen benötigt.

Die vorhandene `.env` Datei ist derzeit leer und enthält keine projektrelevanten Einstellungen.

---

# Django Apps

Das Projekt verwendet folgende Django Apps:

| App          | Beschreibung                                                                                          |
| ------------ | ----------------------------------------------------------------------------------------------------- |
| `auth_app`   | Stellt API-Endpunkte für Benutzerregistrierung, Anmeldung und tokenbasierte Authentifizierung bereit. |
| `kanban_app` | Stellt API-Endpunkte für Board, Task und Kommentar bereit.                                            |

Zusätzlich werden folgende Django-Komponenten verwendet:

* `rest_framework`
* `rest_framework.authtoken`

---

# Datenbank

Das Projekt verwendet die von Django standardmäßig unterstützte SQLite-Datenbank.

SQLite wird verwendet, da das Projekt als Lernprojekt entwickelt wird und aktuell keine Anforderungen an eine externe oder produktionsorientierte Datenbank bestehen.

Die Datenbank wird lokal über folgende Datei verwaltet:

db.sqlite3

---

# Migrationen

Migrationen verwalten Änderungen an der Datenbankstruktur.

Aktueller Stand:

* Es existieren aktuell keine eigenen Datenbankmigrationen.

Sobald Django Models erstellt oder verändert werden, müssen Migrationen erzeugt werden.

Neue Migration erstellen:

```bash
python manage.py makemigrations
```

Migrationen anwenden:

```bash
python manage.py migrate
```

---

# Superuser erstellen

Für den Zugriff auf das Django Admin Interface kann ein Administrator erstellt werden:

```bash
python manage.py createsuperuser
```

Danach ist der Admin-Bereich erreichbar unter:

```
admin/
```

---

# Entwicklungsserver starten

Der lokale Entwicklungsserver wird gestartet mit:

```bash
python manage.py runserver
```

Standardmäßig ist die Anwendung erreichbar unter:

```
http://127.0.0.1:8000/
```

---

# Authentifizierung

Die API verwendet eine Token-basierte Authentifizierung.

Verwendetes Django REST Framework Modul:

```
rest_framework.authtoken
```

Authentifizierung:

```
rest_framework.authentication.TokenAuthentication
```

Geschützte API-Anfragen müssen einen gültigen Token im Header senden.

Beispiel:

```http
Authorization: Token [USER_TOKEN]
```

---

# API Endpunkte

Die Anwendung stellt folgende API-Endpunkte bereit:

| Nr. | Methode  | Endpunkt                              | Name                   | Beschreibung                                                                            |
| --- | -------- | ------------------------------------- | ---------------------- | --------------------------------------------------------------------------------------- |
| 1   | POST     | `api/registration/`                   | registration           | User registrieren                                                                       |
| 2   | POST     | `api/login/`                          | login                  | User einloggen                                                                          |
| 3   | GET      | `api/boards/`                         | board-list             | Ruft alle Boards ab                                                                     |
| 4   | POST     | `api/boards/`                         | board-list             | Erstellt ein neues Board                                                                |
| 5   | GET      | `api/boards/<pk>/`                    | board-detail           | Gibt die Daten eines einzelnen Boards zurück                                            | 
| 6   | PATCH    | `api/boards/<pk>/`                    | board-detail           | Aktualisiert einen bestehenden Board                                                    |
| 7   | DELETE   | `api/boards/<pk>/`                    | board-detail           | Löscht einen Board                                                                      |
| 8   | GET      | `api/email-check/`                    | email-check            | Gibt den User mit der E-Mail aus                                                        |
| 9   | GET      | `api/tasks/assigned-to-me/`           | tasks-assigned-list    | Ruft alle Boards ab, für die der Benutzer als Bearbeiter (`assignee`) eingetragen ist   |
| 10  | GET      | `api/tasks/reviewing/`                | tasks-reviewing-list   | Ruft alle Boards ab, für die der Benutzer als Prüfer (`reviewer`) eingetragen ist       |
| 11  | POST     | `api/tasks/`                          | task-list              | Erstellt eine neue Task                                                                 |
| 12  | PATCH    | `api/tasks/<pk>/`                     | task-detail            | Aktualisiert eine bestehende Task                                                       |
| 13  | DELETE   | `api/tasks/<pk>/`                     | task-detail            | Löscht eine Task                                                                        |
| 14  | GET      | `api/tasks/<task_id>/comments/`       | task-comment-list      | Ruft alle Kommentare ab                                                                 |
| 15  | POST     | `api/tasks/<task_id>/comments/`       | task-comment-list      | Erstellt ein neuer Kommentar                                                            |
| 16  | DELETE   | `api/tasks/<task_id>/comments/<pk>/`  | task-comment-detail    | Löscht ein Kommentar                                                                    |

---

# Projektstruktur

```
KanMind
│
├── .gitignore
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── core
│   ├── settings.py
│   └── urls.py
│
├── auth_app
│   ├── models.py
|   ├── admin.py
│   ├── migrations/
|   └── api
|       ├── serializers.py
|       ├── urls.py
|       └── views.py
│
└── kanban_app
    ├── models.py
    ├── admin.py
    ├── migrations/
    └── api
        ├── permissions.py
        ├── serializers.py
        ├── urls.py
        └── views.py

```

---

# Tests

Aktuell sind keine automatisierten Tests vorhanden.

Falls zukünftig Tests hinzugefügt werden, können diese ausgeführt werden mit:

```bash
python manage.py test
```

---

# Django Management Commands

Es wurden keine eigenen Django Management Commands implementiert.

---

# Deployment

Aktuell ist kein produktives Deployment eingerichtet.

Das Projekt befindet sich derzeit in einer lokalen Entwicklungsumgebung.

---

# Sicherheitshinweise

Das Projekt befindet sich aktuell in einer Entwicklungsumgebung und dient zu Lern- und Demonstrationszwecken.

Bei einer Weiterentwicklung zu einer öffentlich betriebenen Anwendung müssten unter anderem folgende Punkte berücksichtigt werden:

* sichere Verwaltung des `SECRET_KEY`
* Konfiguration von `ALLOWED_HOSTS`
* Aktivierung von HTTPS
* Überprüfung der Datenbankwahl
* sichere Verwaltung von Authentifizierungs-Tokens

---

# Entwicklungshinweise

Bei Änderungen an Django Models müssen neue Migrationen erstellt und angewendet werden.

1. Neue Migrationen erstellen:

```bash
python manage.py makemigrations
```

2. Migrationen anwenden:

```bash
python manage.py migrate
```

Aktuell sind keine eigenen automatisierten Tests implementiert.

Falls zukünftig Tests hinzugefügt werden, können diese mit folgendem Befehl ausgeführt werden:

```bash
python manage.py test
```

---

# Bekannte Besonderheiten

- REST API Architektur mit Django REST Framework
- Verwendung von Django REST Framework Views (`generics` und `APIView`)
- Token-basierte Authentifizierung über `rest_framework.authtoken`
- Nutzung der SQLite-Datenbank für die lokale Entwicklung
- Modulare Struktur durch eigene Django Apps
- API-Endpunkte über Django URL-Routing und DRF Views

---

# Lizenz

© 2026 Leonard Fritzmann

Alle Rechte vorbehalten.

Dieses Projekt dient ausschließlich Lern- und Portfoliozwecken. Eine Nutzung, Vervielfältigung oder Weitergabe des Quellcodes ist ohne ausdrückliche Genehmigung nicht gestattet.

---

# Kontakt

Bei Fragen oder Anmerkungen:

* E-Mail: contact@leonard-fritzmann.de