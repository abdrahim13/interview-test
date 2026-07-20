# Prompt: Scaffold a Full-Stack (React + Django) Interview Test Project

Copy everything below into your coding assistant (e.g. Claude Code) to generate the project.

---

## Instructions for the assistant

Build a skeleton full-stack project for a technical interview. The candidate is a full-stack
engineer being tested on **React (Vite + TypeScript) + Axios** on the frontend and
**Django + Django REST Framework** on the backend, working with sample sales data.

**Important: this is an interview skeleton, not a finished app.** Some parts must be fully
working (so the candidate has something running immediately and can see the pattern to follow),
and some parts must be left as clearly marked `# TODO (candidate)` / `// TODO (candidate)` stubs
for the candidate to implement live. Do not implement the TODO parts yourself.

### 1. Project setup — use real CLI commands, don't hand-write config from scratch

Backend:
```bash
django-admin startproject config backend
cd backend
python manage.py startapp sales
pip install djangorestframework django-cors-headers
```

Frontend:
```bash
npm create vite@latest frontend -- --template react-ts
cd frontend
npm install axios recharts
```

Use `recharts` for charting (simple, good TS support, common in real jobs).

### 2. Sample data

Create a Django management command `sales/management/commands/seed_sales.py` that seeds
~150-200 rows of fake sales data into a `Sale` model with these fields:

- `id` (auto)
- `product` (str, ~10 distinct products)
- `category` (str, ~4 categories, e.g. Electronics, Clothing, Home, Sports)
- `region` (str, ~4 regions, e.g. North, South, East, West)
- `date` (date, spread across the last 12 months)
- `quantity` (int)
- `unit_price` (decimal)
- `total` (decimal, quantity * unit_price)

Use `Faker` or a simple hardcoded random-choice generator — no need for real Faker dependency,
plain `random.choice` over lists is fine.

### 3. Backend — what's DONE vs TODO

**DONE (implement fully, working out of the box):**
- `Sale` model
- `SaleSerializer`
- `GET /api/sales/` — list endpoint, paginated (DRF `PageNumberPagination`), supports basic
  filtering by `?category=` and `?region=` query params
- CORS configured so `localhost:5173` (Vite default) can call the API
- URL routing wired up end to end

**TODO (leave as a stub for the candidate):**
- `GET /api/sales/summary/` — should return aggregated totals (e.g. total revenue and total
  quantity grouped by `category`, using Django ORM `annotate`/`aggregate`). Add the URL route
  and an empty view function with a docstring describing the expected JSON shape, e.g.:
  ```json
  [{"category": "Electronics", "total_revenue": 12345.67, "total_quantity": 340}, ...]
  ```
  but leave the query logic as `# TODO (candidate): implement aggregation using Django ORM`

### 4. Frontend — what's DONE vs TODO

**DONE (implement fully, working out of the box):**
- `src/api/client.ts` — a configured Axios instance (`baseURL`, JSON headers)
- `src/api/sales.ts` — a typed `getSales()` function calling `/api/sales/`, with a `Sale`
  TypeScript interface matching the backend model
- `src/components/SalesTable.tsx` — fetches and renders the sales list in a table, handles
  loading/error states. This is the reference pattern the candidate should follow.
- Wired into `App.tsx` so `npm run dev` shows a working table immediately

**TODO (leave as a stub for the candidate):**
- `src/api/sales.ts` — add a `getSalesSummary()` typed function calling
  `/api/sales/summary/` (stub with `// TODO (candidate): implement this call`)
- `src/components/SalesChart.tsx` — an empty component shell with props typed and a comment
  describing the task: fetch summary data and render a bar chart (revenue by category) using
  recharts. Leave the JSX body as `// TODO (candidate): implement chart`

### 5. Docker

Add:
- `backend/Dockerfile` (python:3.12-slim, installs requirements, runs migrations + seed +
  runserver)
- `frontend/Dockerfile` (node:20-alpine, npm install, vite dev server exposed)
- `docker-compose.yml` at the root running both services, backend on `:8000`, frontend on
  `:5173`, with `depends_on` so backend starts first
- Use SQLite for simplicity (no separate DB container needed) unless you want to test
  Postgres/ORM skills specifically — if so, add a `db` service with Postgres and note it in
  the README

Also document the **non-Docker fallback** in the README (venv + `pip install -r
requirements.txt` + `npm install`) in case Docker build time eats into interview time.

### 6. README for the candidate

Write a `README.md` at the project root containing:
- How to run (Docker: `docker compose up`; non-Docker fallback steps)
- What's already implemented vs what they need to build (list the two TODOs explicitly)
- The two tasks phrased as instructions:
  1. **Backend task**: implement `GET /api/sales/summary/` to return revenue and quantity
     totals grouped by category, using the Django ORM.
  2. **Frontend task**: call that endpoint from `getSalesSummary()` and render the results as
     a bar chart in `SalesChart.tsx`, mounted below the existing table in `App.tsx`.
- A rough time budget suggestion (e.g. 30-40 min for both tasks)
- Note that during/after this, you'll ask follow-up questions about their implementation
  choices (e.g. why annotate vs aggregate, error handling, loading states, why they chose a
  particular chart type)

### 7. Final check

After scaffolding, run the project yourself (`docker compose up` or the non-Docker fallback) to
confirm the DONE parts actually work end-to-end (table renders real seeded data) before handing
it off.