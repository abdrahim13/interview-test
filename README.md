# Sales Dashboard — Interview Test

A full-stack skeleton project using **React (Vite + TypeScript) + Axios** on the frontend
and **Django + Django REST Framework** on the backend.

Some features are fully implemented so you have something running immediately.
Two features are left as stubs for you to implement during the interview.

---

## How to Run

### Option A — Docker (recommended)

```bash
docker compose up
```

- Backend: http://localhost:8000
- Frontend: http://localhost:5173

> **Note:** The first `docker compose up` builds images and runs migrations + seed. If Docker
> build time is a concern, use Option B instead.

### Option B — Non-Docker fallback

**Backend**

```bash
python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
cd backend
python manage.py migrate
python manage.py seed_sales
python manage.py runserver
```

**Frontend** (separate terminal)

```bash
cd frontend
npm install
npm run dev
```

---

## What's Already Implemented

| Area | Feature |
|------|---------|
| Backend | `Sale` model + migration |
| Backend | `SaleSerializer` |
| Backend | `GET /api/sales/` — paginated list, filterable by `?category=` and `?region=` |
| Backend | CORS configured for `localhost:5173` |
| Backend | `seed_sales` management command (175 rows of fake data) |
| Frontend | Axios client (`src/api/client.ts`) |
| Frontend | `getSales()` typed API call (`src/api/sales.ts`) |
| Frontend | `SalesTable` component — fetches & renders paginated sales with loading/error states |
| Frontend | `App.tsx` wired up — table visible immediately on `npm run dev` |

---

## Your Tasks

### Task 1 — Backend: aggregate summary endpoint

**File:** `backend/sales/views.py` → `sales_summary` function

Implement `GET /api/sales/summary/` so it returns revenue and quantity totals grouped by
category, using the Django ORM.

Expected response shape:
```json
[
  {"category": "Electronics", "total_revenue": 12345.67, "total_quantity": 340},
  {"category": "Clothing",    "total_revenue": 8765.00,  "total_quantity": 210}
]
```

Hint: look at `Sale.objects.values(...).annotate(...)`.

---

### Task 2 — Frontend: summary API call + bar chart

**Files:**
- `frontend/src/api/sales.ts` → `getSalesSummary()` function
- `frontend/src/components/SalesChart.tsx`

1. Implement `getSalesSummary()` to call `GET /api/sales/summary/` and return
   `SalesSummaryItem[]`.
2. In `SalesChart.tsx`, fetch the summary data and render a **bar chart** (revenue by
   category) using `recharts`.
3. The chart is already mounted in `App.tsx` below the sales table — just make it work.

---

## Time Budget

**~1h30 minutes** for both tasks combined. Don't over-engineer — simple, working code is
the goal.

---

## Follow-up Questions

After you finish, you'll be asked about your implementation choices, for example:

- Why `annotate` vs `aggregate` in the Django ORM? 
- How would you handle errors and loading states in the chart component?
- Why did you choose that particular chart type / recharts config?
- How would you add a filter (e.g. by region) to the summary endpoint?
- How would you write a test for the summary view?
- How would you handle big data sets like 10M+ rows in the sales table? (hint: pre-aggregated tables, caching, etc.)     
