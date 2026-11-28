# JavaScript Basics Academy

JavaScript Basics Academy is an interactive learning application for foundational JavaScript and introductory software design patterns. It combines guided lessons, editable code examples, quizzes, XP, streaks, achievements, and optional account-based progress synchronization in a responsive browser interface.

The frontend uses plain HTML, CSS, and native JavaScript modules. It does not require compilation, bundling, or a frontend build step. A FastAPI and PostgreSQL backend provides account authentication and cross-session progress storage for signed-in learners; guests can use the course with progress stored locally in the browser.

## Project objectives

- Teach core JavaScript concepts through explanations, analogies, examples, and practice.
- Introduce Factory and Singleton patterns through multiple JavaScript implementations.
- Make practice engaging with quizzes, XP, levels, streaks, and achievement badges.
- Preserve guest progress locally and synchronize signed-in progress through a backend API.
- Demonstrate a modular frontend architecture using factories, singletons, strategies, and event-driven state updates.

## Key features

- Seven navigable curriculum topics with responsive sidebar navigation.
- In-browser "Try It Yourself" editor with captured console output and reset controls.
- Topic quizzes with immediate feedback, explanations, and saved scores.
- XP, calculated levels, daily streaks, course completion progress, and ten badges.
- Guest-mode persistence through `localStorage`.
- Email/password registration and login with hashed passwords and JWT bearer tokens.
- PostgreSQL-backed progress for authenticated users, including completed topics, quiz scores, XP, streaks, and unlocked badges.
- Local and remote progress merging when a learner signs in.
- FastAPI health endpoints and interactive OpenAPI documentation.

## Curriculum

### JavaScript fundamentals

1. Variables: declarations, assignment, `let`, `const`, `var`, and naming practices.
2. Data types: strings, numbers, booleans, `undefined`, `null`, and `typeof`.
3. Functions: declarations, parameters, arguments, calls, and return values.
4. Arrays: indexing, length, common mutations, and iteration.
5. Objects: key-value properties, access syntax, updates, and nested objects.

### Design patterns

6. Factory patterns: an interactive explorer containing 20 object-creation variations, including Simple Factory, Factory Method, Abstract Factory, configuration-based factories, dependency injection, builders, strategies, and plugin-oriented factories.
7. Singleton patterns: an interactive explorer containing 20 shared-instance variations, including class, module, closure, object-literal, lazy, eager, registry, configuration, logger, and event-manager singletons.

## Technology stack

| Layer | Technologies |
| --- | --- |
| Frontend | HTML5, CSS3, native ES modules, browser `localStorage` |
| Backend | Python 3, FastAPI, Uvicorn, Pydantic Settings |
| Authentication | Passlib/bcrypt password hashing, JSON Web Tokens via `python-jose` |
| Data | PostgreSQL, SQLAlchemy ORM, Alembic migrations |
| Development | Allowlist-based Python static server; optional npm command aliases |

## Project structure

```text
.
|-- index.html                 # Application shell
|-- css/                       # Layout, component, editor, auth, and responsive styles
|-- data/                      # Topics, quizzes, and design-pattern lesson data
|-- js/
|   |-- app.js                 # Frontend bootstrap
|   |-- core/                  # Configuration, logging, and event bus
|   |-- factories/             # Badge, quiz, toast, and console-output factories
|   |-- services/              # API, auth, state, session, and gamification services
|   |-- storage/               # Local and backend storage strategies
|   |-- ui/                    # Navigation, content, editor, quiz, and auth UI
|   `-- utils/                 # Shared HTML utility
|-- backend/
|   |-- app/                   # FastAPI application, models, schemas, and routers
|   |-- alembic/               # Migration environment and versions
|   |-- requirements.txt       # Python dependencies
|   `-- .env.example           # Required environment-variable template
|-- alembic.ini                # Alembic configuration
|-- frontend_server.py         # Localhost-only, allowlist-based frontend server
|-- start_backend.bat          # Windows backend launcher
|-- start_frontend.bat         # Windows frontend launcher
`-- IMPLEMENTATION_PLAN.md      # Historical implementation plan
```

## Prerequisites

- Git
- Python 3.10 or newer
- PostgreSQL with permission to create a local role and database
- A modern browser with native ES-module support

Node.js is not required to run the application. If Node.js is already available, the commands in `package.json` provide optional aliases for the same Python-based servers.

## Installation and setup

### 1. Clone the repository

```bash
git clone https://github.com/Ianxs/javascript-basics-academy.git
cd javascript-basics-academy
```

### 2. Create a Python virtual environment

Windows PowerShell:

```powershell
python -m venv backend/venv
backend\venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
python -m venv backend\venv
backend\venv\Scripts\activate.bat
```

macOS or Linux:

```bash
python3 -m venv backend/venv
source backend/venv/bin/activate
```

If PowerShell blocks the activation script, either use Command Prompt or run the virtual environment's Python executable directly in subsequent commands.

### 3. Install backend dependencies

With the virtual environment activated:

```bash
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
```

### 4. Create a PostgreSQL role and database

Open `psql` as a PostgreSQL administrator and create a local application role and database. The `\password` command prompts securely instead of placing the password in shell history.

```sql
CREATE ROLE js_academy_user WITH LOGIN;
\password js_academy_user
CREATE DATABASE js_basics_academy OWNER js_academy_user;
```

You may use different names. Keep the selected username, password, host, port, and database name for the next step.

### 5. Configure environment variables

Copy the tracked template to the ignored local configuration file:

Windows PowerShell:

```powershell
Copy-Item backend/.env.example backend/.env
```

macOS or Linux:

```bash
cp backend/.env.example backend/.env
```

Edit `backend/.env` and replace every placeholder:

```dotenv
DATABASE_URL=postgresql+psycopg2://YOUR_DATABASE_USER:YOUR_DATABASE_PASSWORD@localhost:5432/YOUR_DATABASE_NAME
SECRET_KEY=YOUR_GENERATED_SECRET
ACCESS_TOKEN_EXPIRE_MINUTES=10080
```

Generate a signing key with Python and copy the output into `SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

The signing key must be at least 32 characters. Never commit `backend/.env` or reuse a production signing key in this repository.

### 6. Apply database migrations

Run this command from the repository root with the virtual environment activated:

```bash
python -m alembic upgrade head
```

Confirm the applied revision when needed:

```bash
python -m alembic current
```

## Running the application

Use two terminals from the repository root.

### Backend

Activate the virtual environment, then run:

```bash
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

Windows users who completed the expected setup can alternatively run:

```bat
start_backend.bat
```

### Frontend

In a second terminal:

```bash
python frontend_server.py
```

On systems where Python 3 is exposed only as `python3`, use `python3 frontend_server.py`.

Windows users can alternatively run:

```bat
start_frontend.bat
```

Do not open `index.html` directly with a `file://` URL because browsers restrict native module loading in that mode.

The frontend server binds to `127.0.0.1` by default and serves only `index.html` plus allowlisted files under `css/`, `js/`, `data/`, and `assets/`. Repository metadata, environment files, backend source, virtual environments, and directory listings are intentionally unavailable over this server.

### Local URLs

- Application: <http://localhost:8080>
- Backend API: <http://127.0.0.1:8000>
- API health check: <http://127.0.0.1:8000/api/health>
- Interactive API documentation: <http://127.0.0.1:8000/docs>

## Using the application

1. Open the frontend URL and select lessons from the sidebar.
2. Read each lesson, edit examples, and run code in the embedded editor.
3. Complete topic quizzes to record scores, earn XP, and unlock badges.
4. Continue as a guest to keep progress in the current browser.
5. Register or sign in to merge local progress with the PostgreSQL-backed account record.
6. Use the reset control carefully: for a signed-in user it resets both browser and backend progress for that account.

The frontend remains usable in guest mode if the backend is stopped. Registration, login, and remote progress synchronization require the backend and PostgreSQL.

## Verification commands

There is no frontend compilation step. Useful non-destructive checks include:

```bash
python -m pip check
python -m alembic heads
python -m alembic current
```

If Node.js is installed, tracked JavaScript files can be syntax-checked individually with `node --check path/to/file.js`.

The repository does not currently include an automated test suite; validation relies on syntax checks and frontend/backend smoke testing.

## Troubleshooting

### Backend reports missing settings

Confirm that `backend/.env` exists, all placeholders were replaced, and `SECRET_KEY` contains at least 32 characters. The backend intentionally has no built-in database URL or signing-key fallback.

### PostgreSQL connection fails

- Confirm the PostgreSQL service is running.
- Confirm that the role, password, database name, host, and port match `DATABASE_URL`.
- Run `python -m alembic current` to test connectivity without changing data.

### `No module named ...` appears

Activate `backend/venv` and reinstall `backend/requirements.txt` with the same Python interpreter used to start Uvicorn.

### Browser modules or assets fail to load

Run `python frontend_server.py`, use <http://localhost:8080>, and do not launch the page using `file://`.

### Frontend cannot reach the API

Confirm Uvicorn is listening on port 8000. The frontend API base URL is configured in `js/core/config.js`, and the backend permits the documented local development origins.

### Port 8000 or 8080 is already in use

Stop the conflicting process. If you choose another frontend port, add its origin to the backend CORS configuration before using authentication.

## Contributor

- Ian Jhon ([@Ianxs](https://github.com/Ianxs)) — project author

## Project status

This repository is an academic final project and portfolio demonstration. No public deployment URL or screenshot set is currently included.
