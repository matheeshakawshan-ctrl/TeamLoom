# TeamLoom — Final Version Two

[![Python application](https://github.com/matheeshakawshan-ctrl/TeamLoom/actions/workflows/python-app.yml/badge.svg)](https://github.com/matheeshakawshan-ctrl/TeamLoom/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Project ID:** #CIT310_01_26_13  
**Course:** CIT310 Information Technology Project

Web-based collaboration platform for non-commercial skill sharing, project teaming, and team coordination.

## Proposal features (complete)

| Feature | Status |
|---------|--------|
| User registration & authentication | Done |
| User profiles (skills, interests, bio) | Done |
| Project creation & search | Done |
| Collaboration (join) requests | Done |
| Project discussion board | Done |
| Milestone tracking | Done |
| Automated in-app notifications | Done |

## Stack

- Django + SQLite
- HTML, CSS, Bootstrap 5
- GitHub (version control)

## Quick start

See [How to Run.txt](How%20to%20Run.txt).

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Tests

```powershell
python manage.py test
```

25 automated tests (auth, projects, join flow, discussion, milestones, notifications).

## Team

- H. A. M. Kawshan (Group Leader)
- W. M. Nethmi Himasha Aberathna
- W. M. Hiruni Shehara Aberathna
- W. A. Hasini Sadunika Weerasinghe
