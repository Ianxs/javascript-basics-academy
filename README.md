<div align="center">
  <img src="docs/assets/readme-cover.svg" alt="JavaScript Basics Academy — interactive JavaScript learning platform" width="100%">

  <br>

  <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript"><img src="https://img.shields.io/badge/JavaScript-ES_Modules-FACC15?style=for-the-badge&logo=javascript&logoColor=0B0F19" alt="JavaScript ES Modules"></a>
  <a href="https://developer.mozilla.org/en-US/docs/Web/HTML"><img src="https://img.shields.io/badge/HTML5-Semantic-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5"></a>
  <a href="https://developer.mozilla.org/en-US/docs/Web/CSS"><img src="https://img.shields.io/badge/CSS3-Responsive-1572B6?style=for-the-badge&logo=css&logoColor=white" alt="CSS3"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10 or newer"></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-REST_API-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"></a>
  <a href="https://www.postgresql.org/"><img src="https://img.shields.io/badge/PostgreSQL-Progress_Storage-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"></a>

  <h3>Learn fundamentals. Explore patterns. Build lasting mastery.</h3>
  <p>
    A full-stack academic learning platform combining guided JavaScript lessons,
    executable examples, quizzes, gamification, authentication, and persistent progress.
  </p>

  <p>
    <a href="#application-screenshots">Screenshots</a> ·
    <a href="#academic-requirement-traceability">Academic Traceability</a> ·
    <a href="#system-architecture">Architecture</a> ·
    <a href="#getting-started">Getting Started</a> ·
    <a href="#api-reference">API</a>
  </p>
</div>

![JavaScript Basics Academy learning dashboard](docs/screenshots/learning-dashboard.png)

<p align="center"><em>Seven lessons, live practice, visible progress, and responsive course navigation in one focused learning workspace.</em></p>

## Table of contents

- [Overview](#overview)
- [Application features](#application-features)
- [Application screenshots](#application-screenshots)
- [Curriculum](#curriculum)
- [Academic requirement traceability](#academic-requirement-traceability)
- [System architecture](#system-architecture)
- [Design patterns](#design-patterns)
- [Database design](#database-design)
- [Technology stack](#technology-stack)
- [API reference](#api-reference)
- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Quality assurance](#quality-assurance)
- [Security and limitations](#security-and-known-limitations)

## Overview

JavaScript Basics Academy is an academic and portfolio project designed for beginner developers who learn best by reading a concept, connecting it to a real-world analogy, running code, and immediately checking their understanding.

The application covers five JavaScript fundamentals and two software design-pattern modules. Each topic combines structured explanations, runnable examples, a browser-based editor, console output, and a quiz. XP, levels, streaks, completion tracking, and achievement badges provide feedback without blocking the learning flow.

The course works in two modes:

- **Guest mode:** the browser stores progress in `localStorage`; the backend is optional.
- **Signed-in mode:** a FastAPI API authenticates users with JWT bearer tokens and synchronizes progress to PostgreSQL through SQLAlchemy.

| Scope | Verified implementation |
| --- | --- |
| Curriculum | 7 topics: 5 fundamentals + Factory + Singleton |
| Pattern explorer | 20 Factory variations + 20 Singleton variations |
| Practice | Editable code runner, captured console output, and reset/copy controls |
| Assessment | 7 quizzes with feedback, explanations, scores, and XP rewards |
| Gamification | XP, levels, daily streaks, course progress, and 10 badges |
| Persistence | Browser `localStorage` for guests; PostgreSQL synchronization for authenticated users |

## Application features

### Guided learning

- Plain-language definitions and real-world analogies for every lesson.
- Structured concept cards, syntax examples, comparison tables, takeaways, and common-use guidance.
- Hash-based topic navigation with previous/next lesson controls and responsive sidebar behavior.

### Interactive practice

- Editable “Try It Yourself” exercises with line numbers and keyboard execution.
- Captured `console.log`, warning, error, primitive, array, and object output.
- Copy, reset, clear-output, and load-pattern-into-playground actions.
- Immediate quiz marking with correct/incorrect states and explanations.

### Pattern exploration

- Twenty Factory variations and twenty Singleton variations.
- Selectable pattern chips, descriptions, use cases, code previews, and runnable examples.
- Architectural examples of factories and singletons in the application itself, documented separately from curriculum-only demonstrations.

### Progress and accounts

- XP, calculated levels, streaks, completion percentage, scores, and achievement badges.
- Guest progress retained locally even when the backend is unavailable.
- Registration and sign-in using email/password credentials, bcrypt password hashing, and signed JWT access tokens.
- Local and remote progress merging after authentication, followed by debounced PostgreSQL synchronization.

## Application screenshots

All screenshots below were captured from the running application with a disposable guest browser profile. They contain no real accounts, credentials, tokens, or database records.

### Live editor and console output

![Executed JavaScript in the Try It Yourself editor](docs/screenshots/interactive-editor-output.png)

### Factory and Singleton explorers

| Factory Pattern explorer | Singleton Pattern explorer |
| --- | --- |
| ![Factory Pattern explorer showing 20 variations](docs/screenshots/factory-pattern-explorer.png) | ![Singleton Pattern explorer showing 20 variations](docs/screenshots/singleton-pattern-explorer.png) |

### Assessment and gamification

| Quiz feedback | Achievements and progress |
| --- | --- |
| ![Variables quiz with immediate correct and incorrect feedback](docs/screenshots/quiz-feedback.png) | ![Achievement modal with unlocked and locked badges](docs/screenshots/achievements-progress.png) |

### Responsive navigation

<p align="center">
  <img src="docs/screenshots/mobile-navigation.png" alt="JavaScript Basics Academy mobile navigation" width="360">
</p>

## Curriculum

### JavaScript fundamentals

1. **Variables** — declarations, assignment, `let`, `const`, `var`, naming rules, and reassignment.
2. **Data types** — strings, numbers, booleans, `undefined`, `null`, and `typeof`.
3. **Functions** — declarations, parameters, arguments, invocation, and return values.
4. **Arrays** — zero-based indexing, length, mutation methods, and iteration.
5. **Objects** — key-value properties, access syntax, updates, and nested structures.

### Design-pattern curriculum

6. **Factory patterns** — twenty approaches to encapsulating or configuring object creation.
7. **Singleton patterns** — twenty approaches to maintaining or exposing a shared instance.

The lesson definitions live in [`data/topics.js`](data/topics.js); assessments are defined in [`data/quizzes.js`](data/quizzes.js); pattern catalogs are maintained in [`data/patterns-factories.js`](data/patterns-factories.js) and [`data/patterns-singletons.js`](data/patterns-singletons.js).

## Academic requirement traceability

| Academic concept | Implementation | Associated feature | Source file | Purpose |
| --- | --- | --- | --- | --- |
| Arrays | **Taught and used.** Dedicated lesson, examples, editor exercise, and quiz; arrays also hold topics, questions, badges, and completion IDs. | Arrays lesson and curriculum data | [`data/topics.js`](data/topics.js), [`data/quizzes.js`](data/quizzes.js) | Teach ordered collections while supporting data-driven UI rendering. |
| Objects | **Taught and used.** Object-literal lesson and exercises; application state, configuration, API payloads, and lesson records are objects. | Objects lesson and shared application state | [`data/topics.js`](data/topics.js), [`js/storage/progress-state.js`](js/storage/progress-state.js) | Teach key-value modeling and represent structured application data. |
| Functions | **Taught and used.** Function lesson plus modular functions, callbacks, event handlers, factories, and API methods. | Functions lesson, code runner, and UI behavior | [`data/topics.js`](data/topics.js), [`js/ui/code-runner.js`](js/ui/code-runner.js) | Teach reusable behavior and implement interaction throughout the frontend. |
| Factory Pattern | **Taught and architectural.** Twenty curriculum demonstrations; production factories create storage strategies, quiz markup, badges, toasts, and console entries. | Pattern explorer and pluggable UI/storage creation | [`data/patterns-factories.js`](data/patterns-factories.js), [`js/storage/storage-factory.js`](js/storage/storage-factory.js), [`js/factories/`](js/factories/) | Separate creation decisions from consumers and make variants replaceable. |
| JavaScript Basics — Variables | **Taught and used.** Dedicated lesson, executable exercise, and quiz; variables appear throughout every JavaScript module. | First curriculum lesson and live practice | [`data/topics.js`](data/topics.js) | Establish declaration, assignment, scope-oriented choices, and naming fundamentals. |
| Singleton Pattern | **Taught and architectural.** Twenty curriculum demonstrations; shared API client, logger, event bus, configuration, authentication, session, and state services use singleton-style lifecycles. | Pattern explorer and shared cross-module services | [`data/patterns-singletons.js`](data/patterns-singletons.js), [`js/services/api-client.js`](js/services/api-client.js), [`js/core/logger.js`](js/core/logger.js) | Teach controlled shared state and provide one coordinated service instance per browser page. |

## System architecture

The browser can deliver the full curriculum and save guest progress without calling the backend. API traffic begins when a learner registers, signs in, restores a session, or synchronizes authenticated progress.

```mermaid
flowchart LR
    subgraph Browser[Browser]
        UI[HTML + CSS + ES modules]
        Curriculum[Topics, quizzes, and pattern data]
        Editor[Editor, code runner, and quiz UI]
        State[StateManager singleton]
        Local[(localStorage)]

        Curriculum --> UI
        UI --> Editor
        Editor --> State
        State <--> Local
    end

    Static[Local allowlist server] --> UI
    State -->|Signed-in synchronization only| Client[API client singleton]
    Client -->|JSON + bearer JWT| API[FastAPI application]

    subgraph Backend[Backend]
        API --> Auth[Authentication routes]
        API --> Progress[Progress routes]
        Auth --> ORM[SQLAlchemy ORM]
        Progress --> ORM
    end

    ORM --> Database[(PostgreSQL)]
    Migrations[Alembic migrations] --> Database
```

The frontend is organized around a single in-memory state manager, an event bus, storage strategies, and UI modules. Guest writes always go to `localStorage`; authenticated writes also use a debounced backend storage strategy. See [`js/services/state-manager.js`](js/services/state-manager.js) and [`js/storage/backend-storage-strategy.js`](js/storage/backend-storage-strategy.js).

## Design patterns

### Factory Pattern

A Factory centralizes object creation so callers request a capability or product without depending on its concrete constructor. The curriculum demonstrates twenty variations ranging from Simple Factory and Factory Method to registry, dependency-injection, strategy, builder, and plugin-oriented factories.

The application also uses factories architecturally. `StorageFactory` registers creators for interchangeable guest and authenticated persistence strategies:

```js
StorageFactory.register("local", ({ key = config.STORAGE_KEY } = {}) =>
  new LocalStorageStrategy(key)
);

StorageFactory.register("backend", ({ api = ApiClient.getInstance(), debounceMs = config.SYNC_DEBOUNCE_MS } = {}) =>
  new BackendStorageStrategy(api, debounceMs)
);
```

Other real factory implementations include [`QuizQuestionFactory`](js/factories/quiz-factory.js), [`BadgeFactory`](js/factories/badge-factory.js), toast creation, and console-output creation.

**Advantages:** isolates creation rules, supports consistent interfaces, and makes storage/rendering variants easier to extend.

**Limitations:** adds an abstraction layer and can become unnecessary ceremony when only one stable implementation exists.

### Singleton Pattern

A Singleton provides one shared instance or authoritative module-level service. The curriculum compares twenty variations, including class, closure, module, object-literal, lazy, eager, registry, configuration, logger, and event-manager approaches.

The API client uses a private static instance and a controlled accessor:

```js
export default class ApiClient {
  static #instance = null;

  static getInstance() {
    return ApiClient.#instance ?? new ApiClient(config.API_BASE_URL, getSession());
  }
}
```

The application also uses singleton-style lifecycles for [`Logger`](js/core/logger.js), [`EventBus`](js/core/event-bus.js), [`StateManager`](js/services/state-manager.js), authentication, session, and frozen configuration.

**Advantages:** coordinates shared state and avoids competing API clients, loggers, or event registries.

**Limitations:** introduces global lifetime and hidden coupling; careless use can make isolation and testing harder.

## Database design

The SQLAlchemy models and initial Alembic migration define five tables. Account deletion cascades to all learner-owned records, while unique constraints prevent duplicate progress facts for the same user and topic, quiz, or badge.

```mermaid
erDiagram
    USERS ||--|| USER_PROGRESS : owns
    USERS ||--o{ COMPLETED_TOPICS : completes
    USERS ||--o{ QUIZ_SCORES : records
    USERS ||--o{ UNLOCKED_BADGES : earns

    USERS {
        int id PK
        string email UK
        string password_hash
        datetime created_at
        datetime updated_at
    }

    USER_PROGRESS {
        int id PK
        int user_id FK, UK
        int xp
        int level
        int streak
        string last_active_date
        boolean has_run_code
        datetime updated_at
    }

    COMPLETED_TOPICS {
        int id PK
        int user_id FK
        string topic_id
        datetime completed_at
    }

    QUIZ_SCORES {
        int id PK
        int user_id FK
        string quiz_id
        int score
        datetime updated_at
    }

    UNLOCKED_BADGES {
        int id PK
        int user_id FK
        string badge_id
        datetime unlocked_at
    }
```

- `users.email` is unique and passwords are persisted only as hashes.
- `user_progress.user_id` is unique, creating a one-to-one account summary.
- `(user_id, topic_id)`, `(user_id, quiz_id)`, and `(user_id, badge_id)` are composite unique constraints.
- The progress API keeps the higher stored quiz score and adds new completion/badge records without duplication.

See [`backend/app/models.py`](backend/app/models.py) and [`backend/alembic/versions/001_initial_schema.py`](backend/alembic/versions/001_initial_schema.py).

## Technology stack

| Area | Technology | Repository constraint or role |
| --- | --- | --- |
| Interface | HTML5 and CSS3 | Semantic application shell, design tokens, responsive layout, editor, auth, and gamification styles |
| Frontend | Native JavaScript ES modules | No framework, bundler, transpiler, or compilation step |
| Local serving | Python standard library | Localhost-bound allowlist server in [`frontend_server.py`](frontend_server.py) |
| API | FastAPI and Uvicorn | `fastapi>=0.115`, `uvicorn>=0.30` |
| Validation/config | Pydantic and Pydantic Settings | `pydantic>=2.8`, `pydantic-settings>=2.4` |
| ORM | SQLAlchemy | `>=2.0,<2.1` for the declared psycopg2 integration |
| Database | PostgreSQL with psycopg2 | Relational account and progress persistence |
| Migrations | Alembic | `alembic>=1.13`; one initial migration head |
| Authentication | Passlib, bcrypt, python-jose | Password hashing and HS256 JWT bearer tokens |

The full backend dependency declarations are in [`backend/requirements.txt`](backend/requirements.txt).

## API reference

FastAPI exposes interactive OpenAPI documentation at `http://127.0.0.1:8000/docs` while the backend is running.

| Method | Path | Authentication | Purpose |
| --- | --- | --- | --- |
| `GET` | `/` | None | API status, application name, and documentation path |
| `GET` | `/api/health` | None | Lightweight health response |
| `POST` | `/api/auth/register` | None | Create a user, initial progress record, and access token |
| `POST` | `/api/auth/login` | None | Verify credentials and return an access token plus user data |
| `GET` | `/api/auth/me` | Bearer JWT | Return the authenticated user |
| `GET` | `/api/progress` | Bearer JWT | Read XP, level, streak, completion, scores, and badges |
| `PUT` | `/api/progress` | Bearer JWT | Synchronize the current learner-progress payload |
| `POST` | `/api/progress/reset` | Bearer JWT | Reset progress records for the authenticated user |

### Core request and response shapes

| Operation | Request | Response |
| --- | --- | --- |
| Register | `email`, `password` (minimum 6 characters) | `access_token`, `token_type`, `user` |
| Login | `email`, `password` | `access_token`, `token_type`, `user` |
| Progress update | `xp`, `level`, `streak`, `last_active_date`, `has_run_code`, `completed_topics`, `quiz_scores`, `unlocked_badges` | Normalized progress object |

Routes and schemas are defined in [`backend/app/routers/auth.py`](backend/app/routers/auth.py), [`backend/app/routers/progress.py`](backend/app/routers/progress.py), and [`backend/app/schemas.py`](backend/app/schemas.py).

## Project structure

```text
.
|-- index.html                     # Application shell and modal structure
|-- frontend_server.py             # Secure localhost frontend server
|-- css/                           # Design system and responsive component styles
|-- data/
|   |-- topics.js                  # Seven lesson definitions
|   |-- quizzes.js                 # Topic assessments
|   |-- patterns-factories.js      # 20 Factory variations
|   `-- patterns-singletons.js     # 20 Singleton variations
|-- js/
|   |-- app.js                     # Frontend bootstrap
|   |-- core/                      # Configuration, event bus, and logger
|   |-- factories/                 # Badge, quiz, toast, and output factories
|   |-- services/                  # API, auth, state, session, and gamification
|   |-- storage/                   # Local/backend strategies and state model
|   |-- ui/                        # Auth, navigation, content, editor, and quiz UI
|   `-- utils/                     # Shared HTML escaping helper
|-- backend/
|   |-- app/                       # FastAPI app, auth, models, schemas, and routes
|   |-- alembic/                   # Migration runtime and version history
|   |-- requirements.txt           # Backend dependencies
|   `-- .env.example               # Safe configuration template
|-- docs/
|   |-- assets/                    # Original README artwork
|   `-- screenshots/               # Captures from the running application
|-- alembic.ini
|-- package.json                   # Optional npm command aliases
|-- start_backend.bat
`-- start_frontend.bat
```

## Getting started

### Prerequisites

- Git
- Python 3.10 or newer
- PostgreSQL with permission to create a local role and database
- A modern browser with native ES-module support

Node.js is optional. The frontend has no compilation or build step; npm scripts only alias the Python launch commands.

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

If PowerShell blocks activation, use Command Prompt or invoke `backend\venv\Scripts\python.exe` directly in the following commands.

### 3. Install backend dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
```

### 4. Create the PostgreSQL role and database

Open `psql` as a PostgreSQL administrator. `\password` prompts securely rather than placing a password in shell history.

```sql
CREATE ROLE js_academy_user WITH LOGIN;
\password js_academy_user
CREATE DATABASE js_basics_academy OWNER js_academy_user;
```

Different local names are valid; use the same values in `DATABASE_URL`.

### 5. Configure environment variables

Copy the tracked template into the ignored backend configuration file:

```powershell
# Windows PowerShell
Copy-Item backend/.env.example backend/.env
```

```bash
# macOS or Linux
cp backend/.env.example backend/.env
```

Replace every placeholder in `backend/.env`:

```dotenv
DATABASE_URL=postgresql+psycopg2://YOUR_DATABASE_USER:YOUR_DATABASE_PASSWORD@localhost:5432/YOUR_DATABASE_NAME
SECRET_KEY=YOUR_GENERATED_SECRET
ACCESS_TOKEN_EXPIRE_MINUTES=10080
```

| Variable | Required | Description |
| --- | --- | --- |
| `DATABASE_URL` | Yes | SQLAlchemy PostgreSQL connection URL using the declared psycopg2 driver |
| `SECRET_KEY` | Yes | Private JWT signing key; configuration rejects values shorter than 32 characters |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | No | JWT lifetime in minutes; defaults to 10,080 (7 days) |

Generate a signing key locally:

```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

Never commit `backend/.env`, reuse a production signing key, or place real credentials in `.env.example`.

### 6. Apply migrations

From the repository root with the virtual environment active:

```bash
python -m alembic upgrade head
python -m alembic current
```

### 7. Start the backend

```bash
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

Windows alternative:

```bat
start_backend.bat
```

### 8. Start the secure frontend server

In a second terminal from the repository root:

```bash
python frontend_server.py
```

On systems where Python 3 is named `python3`, run `python3 frontend_server.py`. Windows users can alternatively run `start_frontend.bat`.

The server binds to `127.0.0.1` by default. It serves only `index.html` and allowlisted frontend resources under `css/`, `js/`, `data/`, and `assets/`. Environment files, Git metadata, backend source, virtual environments, and directory listings are unavailable through the frontend server.

Do not use an unrestricted project-root static server and do not open `index.html` with a `file://` URL; native modules require HTTP serving.

### Local URLs

- Application: <http://localhost:8080>
- API: <http://127.0.0.1:8000>
- Health check: <http://127.0.0.1:8000/api/health>
- OpenAPI documentation: <http://127.0.0.1:8000/docs>

### Using the course

1. Select a topic from the sidebar.
2. Read the lesson and inspect its examples or pattern explorer.
3. Edit and run the starter program in the live editor.
4. Submit the quiz to receive feedback, XP, completion credit, and badge evaluation.
5. Continue as a guest or register to synchronize progress with PostgreSQL.

Resetting progress while signed in clears both the browser state and that account’s backend progress records.

<details>
<summary><strong>Common setup problems</strong></summary>

- **Missing settings:** confirm `backend/.env` exists, all placeholders were replaced, and `SECRET_KEY` has at least 32 characters.
- **PostgreSQL connection failure:** confirm the service is running and the role, password, host, port, and database match `DATABASE_URL`.
- **Missing Python modules:** activate `backend/venv` and reinstall `backend/requirements.txt` with the same interpreter used to run Uvicorn.
- **Browser module errors:** run `frontend_server.py`; do not use `file://` or an unrestricted server.
- **Frontend cannot reach the API:** confirm Uvicorn is listening on port 8000. The frontend base URL is configured in [`js/core/config.js`](js/core/config.js).
- **Port already in use:** stop the conflicting local process. If a different frontend origin is used, add that origin to backend CORS configuration before using authentication.

</details>

## Quality assurance

The final submission verification used the repository’s declared dependencies and disposable data. These are validation and smoke checks—not a formal automated test suite.

| Check | Verified result |
| --- | --- |
| JavaScript syntax | All 28 tracked JavaScript modules passed `node --check` |
| Python syntax | Backend modules and `frontend_server.py` parsed successfully |
| Dependency consistency | `pip check` passed in the working and fresh virtual environments |
| Frontend integrity | HTML assets and ES-module imports resolved; intended resources returned HTTP 200 |
| Migration consistency | One Alembic head, `001_initial`; configured database reported the same revision |
| Backend health | `/`, `/api/health`, and `/docs` returned HTTP 200 |
| Authentication | Registration, login, JWT identity, and password verification passed with disposable in-memory data |
| Progress persistence | Progress update, read, and reset passed without modifying existing PostgreSQL records |
| Static-server security | Sensitive paths, directory listings, and traversal variants returned HTTP 404; default bind was localhost-only |
| Fresh setup | Clean virtual environment installed dependencies and imported all FastAPI routes |

Useful manual checks:

```bash
python -m pip check
python -m alembic heads
python -m alembic current
node --check js/app.js
```

There is currently no committed unit, integration, end-to-end, or CI test suite.

## Security and known limitations

### Security controls present

- Required database URL and JWT signing key; signing keys shorter than 32 characters are rejected.
- bcrypt password hashing and expiring HS256 JWT bearer tokens.
- Ignored `.env` files, virtual environments, caches, and local dependency directories.
- Localhost-bound frontend server with an explicit static-file allowlist and no directory listings.
- HTML escaping utilities and `textContent` use for generated UI values in key rendering paths.
- Per-user progress relationships with database uniqueness and cascade constraints.

### Known limitations

- This is a local academic demonstration, not a production deployment.
- The project has not undergone formal penetration testing, load testing, or a third-party security review.
- No automated test suite or continuous-integration workflow is committed.
- The code runner executes learner-entered JavaScript in the page context; it is intended for trusted local coursework, not hostile multi-tenant execution.
- The API base URL and allowed origins target local development by default.
- No public deployment, monitoring, password recovery, email verification, or administrative interface is included.

## Future enhancements

- Add unit, API integration, browser end-to-end, accessibility, and responsive visual-regression tests.
- Add a CI workflow for syntax, tests, migrations, and secret scanning.
- Isolate code execution in a dedicated worker or sandbox boundary.
- Add password recovery and verified-email workflows.
- Package environment-specific frontend/API configuration for controlled deployment.
- Extend learner analytics and instructor-facing progress summaries with explicit privacy controls.

## Contributor

- **Ian Jhon** ([@Ianxs](https://github.com/Ianxs)) — project author and maintainer

## License status

`package.json` currently declares `MIT`, but the repository does **not** contain a root `LICENSE` file or accompanying license text. No license is granted or added by this documentation. Add a license file only after the project owner explicitly approves the intended terms.

---

<p align="center">
  Built as an academic final project and a software engineering portfolio demonstration.
</p>
