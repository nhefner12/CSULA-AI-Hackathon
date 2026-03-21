# CampusConnect AI

An **agentic campus discovery platform** that builds an interest graph for each student, then proactively matches them with communities, collaborators, and opportunities.

## Pitch

> CampusConnect AI helps students find the right communities, collaborators, and opportunities on campus. Our agents analyze a student's interests, search clubs and events semantically, rank the best matches, and even detect when a new micro-community should be created. Instead of a static campus directory, we built an intelligent social discovery engine.

## Architecture

- **Frontend:** Next.js 14 + Tailwind
- **Backend:** FastAPI
- **Database:** Postgres (with embeddings stored as JSON for semantic matching)
- **AI:** OpenAI-compatible LLM + embeddings

**Agents:**

1. **Profile Agent** – Freeform onboarding → structured interest tags + profile summary + embedding  
2. **Discovery Agent** – Vector similarity over clubs, events, projects, and other students  
3. **Matchmaking Agent** – Rank candidates and generate per-match explanations  
4. **Community Builder Agent** – Detect underserved interest clusters and suggest new project pods  

## Quick start

### 1. Backend

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` in `backend/`:

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/campusconnect
OPENAI_API_KEY=sk-your-key
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o-mini
```

**Postgres via Docker (recommended):** from the repo root, `docker compose up -d` starts Postgres, waits until it is healthy, then runs the **`db-seed`** service once to create tables and load stub data (no manual `seed.py` step). The Postgres image only runs `.sql`/`.sh` init files; it cannot run Python, so seeding is a separate container. Re-running compose skips seed if data already exists; set `FORCE_SEED=1` to wipe and reseed.

```bash
docker compose up -d --build
```

**Local Postgres:** create the DB, then seed and run the API:

```bash
# createdb campusconnect   # if not using Docker
cd backend && python scripts/seed.py
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Set `NEXT_PUBLIC_API_URL=http://localhost:8000` in `frontend/.env.local` if the API is not on that URL.

### 3. Demo flow

1. Open http://localhost:3000  
2. **Onboarding** – Enter interests, goals, what you want to find → “Build my profile”  
3. **Profile** – See extracted tags and summary  
4. **Dashboard** – See recommendations: Communities, Collaborators, Opportunities; and “Underserved niche detected” if the Community Builder found a cluster  
5. **Community Builder** – View suggested micro-community and “Create project pod”  

## Project layout

```
backend/
  main.py              # FastAPI app
  config.py            # Settings
  models/              # SQLAlchemy models (users, clubs, events, projects, matches, etc.)
  agents/              # Profile, Discovery, Matchmaking, Community Builder
  routes/              # onboarding, profile, recommendations
  services/            # embeddings
  scripts/seed.py      # Mock data + embeddings
frontend/
  app/                 # Next.js App Router
    page.tsx           # Landing
    onboarding/        # Onboarding wizard
    profile/          # AI-generated profile
    dashboard/        # Recommendations (tabs: communities, collaborators, opportunities)
    community-builder/# Suggested micro-community
  components/         # MatchCard, etc.
  lib/api.ts          # API client
```

## Responsible AI

- User controls visibility of profile  
- Recommendations are private by default  
- Every recommendation includes an explanation  
- No inference of sensitive attributes beyond what the user provides  

## License

MIT (or your choice for the hackathon).
