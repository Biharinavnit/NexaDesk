# NexaDesk

**NexaDesk** is a modern, full-featured IT support & ticket management platform built with **Python** and **Django**. It streamlines issue tracking, team collaboration, knowledge base management, and customer support from one unified web interface.

**Live Website:** https://nexadesk-exl3.onrender.com  
**Admin Panel:** https://nexadesk-exl3.onrender.com/admin/  
*(Free Render tier may take ~30–60s to wake up after inactivity.)*

---

## Features

- **Ticket Management & SLA Tracking:** Create, assign, prioritize, merge, escalate, and track support tickets with priority-based automatic SLA due dates (`HELPDESK_SLA_BY_PRIORITY`), **Overdue** badges, and one-click Overdue filtering.
- **Staff Dashboard & Kanban Board:** Overview of open, unassigned, and overdue tickets with drag-and-drop Kanban workflow and timeline visualization.
- **Public Support Portal:** Allow users to submit tickets publicly, check ticket status, and browse support resources.
- **Knowledge Base (KB):** Organize FAQs and troubleshooting articles into searchable categories.
- **Saved Queries, Reports & Agent Performance:** Filter tickets with custom saved searches, inspect visual analytics charts, and view **Agent Performance** metrics (resolved tickets, overdue count, resolution rate, and average resolution time).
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

## Key URLs & Accounts

| Section | Live URL | Local URL |
|---|---|---|
| Public Support Portal | https://nexadesk-exl3.onrender.com/ | http://127.0.0.1:8080/ |
| NexaDesk Login | https://nexadesk-exl3.onrender.com/login/ | http://127.0.0.1:8080/login/ |
| Staff Dashboard | https://nexadesk-exl3.onrender.com/dashboard/ | http://127.0.0.1:8080/dashboard/ |
| All Tickets | https://nexadesk-exl3.onrender.com/tickets/ | http://127.0.0.1:8080/tickets/ |
| Kanban Board | https://nexadesk-exl3.onrender.com/kanban/ | http://127.0.0.1:8080/kanban/ |
| Knowledge Base | https://nexadesk-exl3.onrender.com/kb/ | http://127.0.0.1:8080/kb/ |
| Reports & Agent Performance | https://nexadesk-exl3.onrender.com/reports/ | http://127.0.0.1:8080/reports/ |
| Django Admin Panel | https://nexadesk-exl3.onrender.com/admin/ | http://127.0.0.1:8080/admin/ |

### Admin & Demo Accounts
- **Admin (Superuser):** `admin` — set or rotate via `NEXADESK_ADMIN_PASSWORD` environment variable (in production/Render) or `uv run manage.py changepassword admin` (locally).
- **Demo Staff Agents:** `alice`, `bruno`, `chloe`, `kenji`
- **Demo Customer:** `sam`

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

## Credits, Changes & License

Based on the open-source [django-helpdesk](https://github.com/django-helpdesk/django-helpdesk) project.

### Key Changes in NexaDesk
- **UI Rebranding:** Rebranded templates, page titles, navigation, footer attribution, and demo fixtures to **NexaDesk**.
- **Render Deployment:** Configured production deployment on Render (`demodesk/render.yaml`, `demodesk/build.sh`, `demodesk/config/settings_render.py` with Gunicorn + WhiteNoise) and tracked `timeline3` vendor assets for static collection.
- **SLA Tracking & Overdue Filter:** Added priority-based automatic SLA due dates (`HELPDESK_SLA_BY_PRIORITY`), **Overdue** status badges across ticket views, and a one-click Overdue filter.
- **Agent Performance Report:** Added per-agent resolved ticket counts, open/overdue counts, resolution rate, and average resolution time reporting (`/reports/agentperformance/`).
- **Security Cleanup:** Removed hardcoded admin passwords from documentation and added `NEXADESK_ADMIN_PASSWORD` environment variable support.

- **Maintainer:** Navnit Bihari ([GitHub](https://github.com/Biharinavnit/NexaDesk))
- **License:** BSD 3-Clause — see [LICENSE](LICENSE) and [LICENSE.3RDPARTY](LICENSE.3RDPARTY) for details.
