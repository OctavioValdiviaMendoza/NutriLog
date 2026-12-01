# NutriLog

NutriLog is a nutrition-tracking web app for setting personalized macro goals and logging meals via USDA search, manual entry, saved recipes, or meal photos.

## Tech Stack

- **Frontend:** Next.js 16, React 19, TypeScript, Tailwind CSS
- **Backend:** Python 3.11, FastAPI, Pydantic, SQLAlchemy
- **ML:** PyTorch, torchvision (EfficientNet-B0, FoodSeg103)
- **Database:** PostgreSQL 16
- **Nutrition Data:** USDA FoodData Central API
- **Infrastructure & Testing:** Docker, Docker Compose, pytest, unittest

## Quick Start (Docker)

Requires **Docker Desktop**.

1. **Optional — set your USDA API key** (for live food search):
   ```powershell
   Copy-Item backend\.env.example backend\.env
   # Add FDC_API_KEY in backend/.env
   ```
   *(Docker Compose automatically wires `DATABASE_URL` and `ML_SERVICE_URL` between containers. Trained weights in `ml/model/` are mounted into the `ml` container.)*

2. **Build and start all 4 services** (`db`, `ml`, `backend`, `frontend`):
   ```powershell
   docker compose up --build -d
   ```

3. **Apply database migrations** (safe to rerun):
   ```powershell
   Get-Content backend\users_migration.sql | docker compose exec -T db psql -X -v ON_ERROR_STOP=1 -U nutrilog -d nutrilog -f -
   Get-Content backend\migrations\002_meal_integrity.sql | docker compose exec -T db psql -X -v ON_ERROR_STOP=1 -U nutrilog -d nutrilog -f -
   ```

4. **Open the app:**
   - Frontend: http://localhost:3000
   - Backend API docs: http://localhost:8000/docs
   - ML health: http://localhost:8001/health

5. **Stop without deleting database data:**
   ```powershell
   docker compose stop
   ```
   *(Avoid `docker compose down -v` unless you want to wipe the PostgreSQL volume.)*

## Mobile Camera Testing (Optional)

Live phone camera access requires HTTPS. With the Docker stack running, expose port `3000` using Cloudflare Tunnel:

```powershell
& "$env:USERPROFILE\Downloads\cloudflared-windows-amd64.exe" tunnel --url http://localhost:3000
```

## Running Tests

From `backend/`:
```powershell
.\.venv\Scripts\python.exe -m pytest tests -q
```

From `ml/`:
```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

From `frontend/`:
```powershell
npm run lint
npm run build
```

## Notes

- Photo recognition currently supports 12 FoodSeg103 categories (`rice`, `bread`, `noodles`, `potatoes`, `broccoli`, `carrots`, `tomatoes`, `lettuce`, `eggs`, `fish`, `steak`, `poultry`); users confirm USDA matches and portions before logging.
- Local Docker credentials and `COOKIE_SECURE=false` are for development only; never commit `.env` files, virtual environments, or raw datasets.

## Contributors

Octavio Valdivia Mendoza & Guadalupe Carrillo Vega — San José State University
