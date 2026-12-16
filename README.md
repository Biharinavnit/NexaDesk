# NexaDesk

**NexaDesk** is a modern, full-featured IT support & ticket management platform built with **Python** and **Django**. It streamlines issue tracking, team collaboration, knowledge base management, and customer support from one unified web interface.

---

## Features

- **Ticket Management:** Create, assign, prioritize, merge, escalate, and track support tickets with file attachments, internal notes, and ticket dependencies.
- **Staff Dashboard & Kanban Board:** Overview of open, unassigned, and resolved tickets with drag-and-drop Kanban workflow and timeline visualization.
- **Public Support Portal:** Allow users to submit tickets publicly, check ticket status, and browse support resources.
- **Knowledge Base (KB):** Organize FAQs and troubleshooting articles into searchable categories.
- **Saved Queries & Reports:** Filter tickets with custom saved searches and view visual analytics charts.
- **Email & REST API Integration:** Process incoming/outgoing ticket emails and integrate externally via Django REST Framework endpoints (`/api/auth/`).
- **Modern UI:** Responsive Bootstrap 5 interface with Light / Dark / Auto theme switcher and multi-language (`i18n`) support.

---

## Tech Stack

- **Backend:** Python 3.11+ (tested on 3.15), Django, Django REST Framework
- **Frontend:** Bootstrap 5, DataTables, Chart.js, Font Awesome, jQuery / jQuery UI
- **Database:** SQLite (default for local development) / PostgreSQL (Docker / production)
- **Tooling:** `uv` (Python dependency & virtual environment manager), `yarn` (frontend assets)

---

## Quick Start (Local Development)

### Prerequisites
- Python `>= 3.11`
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- Node.js & Yarn

### 1. Clone the repository
```bash
git clone https://github.com/Biharinavnit/NexaDesk.git
cd NexaDesk
```

### 2. First-time setup & run (with demo data)
```bash
make rundemo
```
This installs frontend assets (`yarn install` + `make static-vendor`), syncs Python dependencies (`uv sync`), runs database migrations, and loads sample queues, users, and tickets.

### 3. Run the server (subsequent runs)
```bash
uv run manage.py runserver 8080
```
Open your browser at **http://127.0.0.1:8080/**.

---

## Key URLs & Demo Credentials

| Section | URL |
|---|---|
| Public Support Portal | http://127.0.0.1:8080/ |
| NexaDesk Login | http://127.0.0.1:8080/login/ |
| Staff Dashboard | http://127.0.0.1:8080/dashboard/ |
| Kanban Board | http://127.0.0.1:8080/kanban/ |
| Knowledge Base | http://127.0.0.1:8080/kb/ |
| Django Admin Panel | http://127.0.0.1:8080/admin/ |

### Demo Accounts (Password: `Pa33w0rd`)
- **Admin (Superuser):** `admin`
- **Staff Agents:** `alice`, `bruno`, `chloe`, `kenji`
- **Customer:** `sam`

To reset the demo dataset back to a clean state:
```bash
uv run manage.py demo_data --reset
```

---

## Useful Commands

```bash
# Run Django system checks
uv run manage.py check

# Run test suite
uv run quicktest.py
# or
make test

# Check / fix code formatting
make checkformat
make format

# Create a new superuser
uv run manage.py createsuperuser
```

---

## Docker Setup

To run NexaDesk with Docker Compose and PostgreSQL:
```bash
cd dockerized
./setup.sh
docker compose up
```

---

## Author & License

- **Maintainer:** Navnit Bihari ([GitHub](https://github.com/Biharinavnit/NexaDesk))
- **License:** BSD 3-Clause — see [LICENSE](LICENSE) and [LICENSE.3RDPARTY](LICENSE.3RDPARTY) for details.
