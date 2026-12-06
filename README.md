# EnglishBoost

EnglishBoost is a full-stack English learning app. Learners register, then practice vocabulary, grammar, reading, and writing. Progress is stored in SQLite and is available only to the account that created it.

## Features

- Account registration, login, logout, profile editing, and password change
- JWT authentication and bcrypt password hashing
- Vocabulary catalog with search, level filters, pagination, favorites, and learned marks
- Five vocabulary words for the current date
- Flashcards with flip, previous/next, and know / don't know tracking
- Grammar lessons and multiple-choice quizzes with saved scores
- A ten-question daily challenge mixing vocabulary and grammar
- Reading passages with comprehension scores
- Writing submissions with word count, history, and rule-based feedback
- Dashboard and progress charts

Writing feedback checks length, punctuation, and repetition. It does not call an AI model and does not claim to correct grammar like a teacher.

## Stack

- Frontend: React, Vite, TypeScript, Tailwind CSS, Recharts
- Backend: Python, FastAPI, Pydantic, SQLAlchemy
- Database: SQLite
- Tests: pytest

## Project layout

```
backend/          FastAPI application, seed script, and pytest tests
frontend/         React application
.env.example      Sample environment variables
```

The API code is split into `models`, `schemas`, `routers`, `services`, `security`, and `database`. The seed catalog contains 120 vocabulary words, 10 grammar lessons, 30 grammar questions, and 5 reading passages.

## Setup on Windows

Install Python 3.10+ and Node.js 20+.

```powershell
cd English_Project_App
copy .env.example backend\.env
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

In a second terminal:

```powershell
cd English_Project_App\frontend
npm install
npm run dev
```

Open http://localhost:5173. The Vite dev server proxies `/api` to http://127.0.0.1:8000.

If `python` is not on your PATH, call the interpreter directly, for example `C:\Path\To\Python310\python.exe -m venv .venv`.

## Setup on Linux

```bash
cd English_Project_App
cp .env.example backend/.env
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

In a second terminal:

```bash
cd English_Project_App/frontend
npm install
npm run dev
```

## Configuration

Copy `.env.example` to `backend/.env` before real use and replace `SECRET_KEY`.

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Signs JWT access tokens |
| `DATABASE_URL` | SQLAlchemy URL. Empty uses `backend/englishboost.db` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime |
| `CORS_ORIGINS` | Allowed frontend origins |
| `SEED_ON_STARTUP` | Inserts missing catalog rows when the API starts |

Optional frontend setting in `frontend/.env`:

```
VITE_API_URL=http://127.0.0.1:8000
```

Leave it empty during local development so the Vite proxy is used.

## Checks

Backend tests:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest
```

Frontend production build:

```powershell
cd frontend
npm run build
```

## API overview

Authenticated requests send `Authorization: Bearer <token>`.

- `POST /api/auth/register`, `POST /api/auth/login`, `POST /api/auth/logout`
- `GET /api/auth/me`, `PATCH /api/auth/me`, `POST /api/auth/change-password`
- `GET /api/vocabulary`, `GET /api/vocabulary/daily`
- `POST /api/vocabulary/{id}/favorite`, `POST /api/vocabulary/{id}/learned`
- `GET /api/flashcards`, `POST /api/flashcards/review`
- `GET /api/grammar/lessons`, `GET /api/grammar/questions`
- `POST /api/grammar/check`, `POST /api/grammar/attempts`
- `GET /api/daily-challenge/today`, `POST /api/daily-challenge/submit`
- `GET /api/reading`, `POST /api/reading/{id}/submit`
- `GET /api/writing`, `POST /api/writing`
- `GET /api/dashboard`, `GET /api/progress`

Interactive API docs are at http://127.0.0.1:8000/docs while the backend is running.
