# Prompt Vault

A clean place to save, version, discover, and reuse high-quality AI prompts.

## Quick Start

1. **Run the application**:

   ```bash
   docker-compose up --build
   ```

2. **Access the services**:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## Tech Stack

- **Frontend**: React 19 + React Router v7 + TypeScript + Tailwind CSS + TanStack Query
- **Backend**: FastAPI + SQLModel + PostgreSQL + JWT Auth  
- **DevOps**: Docker Compose + Alembic migrations
- **Tooling**: uv (Python), pnpm (Node.js), Ruff (linting/formatting), Justfile (task runner)

## Features (MVP)

- **Authentication**: Email/password with JWT
- **Prompts**: CRUD operations with variables like `{{name}}`
- **Organization**: Tags and visibility controls
- **Versioning**: Each save creates a new version
- **Discovery**: Search by title/content, filter by tags
- **Social**: Favorites and ratings

## Development

### Prerequisites

- **Docker & Docker Compose** (for containerized development)
- **Node.js 22+ & pnpm** (for local client development)
- **Python 3.12+ & uv** (for local server development)
- **Just** (optional, for task running) - `cargo install just` or `brew install just`

### Environment Setup

**Quick Setup**: Copy the example files and customize:

```bash
cp server/.env.example server/.env
cp client/.env.example client/.env
# Edit the files as needed
```

**`server/.env`** - Backend configuration:
```bash
# Database
DATABASE_URL=postgresql+psycopg://promptvault:promptvault@localhost:5432/promptvault
DATABASE_ECHO=true

# JWT Authentication  
JWT_SECRET=dev-secret-change-in-production-123456789
JWT_ALGORITHM=HS256
JWT_EXPIRE_HOURS=24

# API & CORS
API_TITLE=Prompt Vault API
CORS_ORIGINS=["http://localhost:5173","http://localhost:3000"]

# Environment
ENVIRONMENT=development
DEBUG=true
```

**`client/.env`** - Frontend configuration:
```bash
# API Configuration
VITE_API_BASE_URL=http://localhost:8000

# Environment
NODE_ENV=development
```

### Development Workflows

**🐳 Full Stack (Docker - Recommended)**:
```bash
docker-compose up --build
# Access: Frontend (5173), Backend (8000), Docs (8000/docs)
```

**⚡ Local Development (Faster)**:

Install dependencies:
```bash
# Using Justfile (recommended)
just install

# Or manually
cd server && uv sync
cd client && pnpm install
```

Run services:
```bash
# Using Justfile
just server-dev  # Backend only
just client-dev  # Frontend only

# Or manually  
cd server && uv run uvicorn app.main:app --reload --host 0.0.0.0
cd client && pnpm dev
```

### Development Commands

**🚀 Quick Commands (using Justfile)**:
| Command | Description |
|---------|-------------|
| `just dev` | Full stack with Docker |
| `just server-dev` | Backend only (local) |
| `just client-dev` | Frontend only (local) |
| `just install` | Install all dependencies |
| `just lint` | Lint all code |
| `just format` | Format Python code |
| `just test` | Run all tests |

**🔧 Direct Commands**:
| Command | Description |
|---------|-------------|
| `docker-compose up --build` | Full stack containerized |
| `uv sync` | Install server dependencies |
| `uv run uvicorn app.main:app --reload` | Run backend |
| `uv run ruff check . --fix` | Lint & fix Python |
| `uv run ruff format .` | Format Python code |
| `uv run pytest` | Run Python tests |
| `pnpm install` | Install client dependencies |
| `pnpm dev` | Run frontend dev server |
| `pnpm lint` | Lint TypeScript/React |
| `pnpm test` | Run frontend tests |
| `pnpm test:e2e` | Run E2E tests |

## Project Structure

```
prompt-vault/
├── client/                    # React 19 + React Router v7 Frontend
│   ├── app/                   # Application source code
│   │   ├── components/        # Reusable UI components
│   │   ├── lib/               # Utilities and hooks
│   │   └── routes/            # Page components
│   ├── .env                   # Client environment variables
│   ├── .env.example          # Client env template
│   └── package.json          # Node.js dependencies & scripts
├── server/                    # FastAPI + SQLModel Backend
│   ├── app/                   # Python application code
│   │   ├── controllers/       # HTTP route handlers
│   │   ├── services/         # Business logic layer
│   │   ├── models/           # Database models (SQLModel)
│   │   ├── schemas/          # Request/response schemas
│   │   ├── middlewares/      # Authentication & middleware
│   │   └── utils/            # Helper utilities
│   ├── .env                  # Server environment variables
│   ├── .env.example         # Server env template
│   └── pyproject.toml       # Python dependencies & config
├── justfile                  # Task runner commands
├── docker-compose.yml        # Container orchestration
└── .gitignore               # Git ignore patterns
```

## Code Quality & Tooling

- **Python**: Ruff for linting + formatting (replaces Black/Flake8)
- **TypeScript**: ESLint + Prettier for code quality
- **Package Management**: uv (Python), pnpm (Node.js)
- **Environment**: Separate .env files for client/server
- **Task Runner**: Justfile for common development tasks
- **Git**: Unified .gitignore covering Python, Node.js, and IDEs

## API Endpoints

- `POST /auth/signup` - User registration
- `POST /auth/login` - User authentication
- `GET /me` - Current user info
- `GET /prompts` - List prompts (with filters)
- `POST /prompts` - Create prompt
- `GET /prompts/{id}` - Get prompt details
- `PATCH /prompts/{id}` - Update prompt
- `DELETE /prompts/{id}` - Delete prompt
- `POST /prompts/{id}/favorite` - Toggle favorite
- `POST /prompts/{id}/rate` - Rate prompt

## Data Model

- **users**: id, email, password_hash, created_at
- **prompts**: id, owner_id, title, body, is_public, created_at, updated_at
- **prompt_versions**: id, prompt_id, body, notes, created_at
- **tags**: id, name
- **prompt_tags**: prompt_id, tag_id
- **favorites**: user_id, prompt_id
- **ratings**: user_id, prompt_id, score

## Development Roadmap

### 🏗️ Phase 1: Backend Foundation ✅
- [x] **Project Setup**: Clean architecture, modern tooling
- [x] **Database Models**: User, Prompt, Tag, Rating, Favorite models
- [x] **Authentication**: Complete JWT auth system with middleware
- [x] **API Structure**: Controllers, services, schemas pattern
- [x] **Environment**: Proper .env configuration
- [x] **Code Quality**: Ruff linting/formatting, type hints
- [ ] **Database Setup**: Alembic migrations
- [ ] **Core API**: CRUD endpoints for prompts

### 🎨 Phase 2: Frontend Foundation
- [ ] **React Query Setup**: API client configuration
- [ ] **Auth UI**: Login/signup pages
- [ ] **Basic Components**: Prompt list, form components
- [ ] **Routing**: Protected routes setup

### 🚀 Phase 3: Core Features
- [ ] **Prompt Management**: Create, edit, delete prompts
- [ ] **Search & Filter**: Tag filtering, text search
- [ ] **Versioning**: Prompt version history
- [ ] **Social Features**: Favorites, ratings

### 🔧 Phase 4: Polish
- [ ] **Testing**: Unit and E2E tests
- [ ] **Performance**: Caching, optimization
- [ ] **UI/UX**: Polish and responsiveness
- [ ] **Deployment**: Production setup
