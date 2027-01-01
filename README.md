# Task Manager — DevOps learning project

A Flask + SQLite Kanban task manager inspired by the supplied reference screenshot.

## Run locally (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Docker
```bash
docker build -t task-manager .
docker run --rm -p 5000:5000 task-manager
```

Health endpoint: `/api/health`

The initial board is seeded with sample tasks. Data is stored in `tasks.db`.
This is a recreation based on a screenshot, not the original 8jet source code or assets.
