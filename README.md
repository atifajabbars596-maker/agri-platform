# AgriCore — Enterprise Overall Agriculture Management & Diagnostics Platform

AgriCore is an enterprise-ready Python OOP application built with **Clean / Hexagonal Architecture**, **SOLID** principles, **FastAPI**, and **SQLAlchemy 2.0**. It unifies leaf/plant image diagnostics, urea & fertilizer dosage guidance, soil/sand conditioning workflows, prioritized `ActionPlan` generation, RBAC governance, and audit logging.

## Key Capabilities

1. **Plant & Leaf Diagnostics**: Upload a leaf/plant image with crop species, growth stage, plot ID, and capture date to evaluate plant health status, damage severity (%), affected leaf area, and nutrient deficiencies.
2. **Fertilizers & Urea Guidance**: Recommends exact urea formulation (`neem_coated_urea`, `sulfur_coated_urea`, `granular_urea`, `urea_ammonium_nitrate`), split dosage (`kg/ha`), timing window, and application method tailored to crop stage and soil leaching/volatilization risk.
3. **Soil & Sand Processing**: Models `sandy`, `loamy`, `clay`, `silty`, `peaty`, and `saline_alkaline` soils with structured pre-cultivation, planting-prep, and in-season amendments (gypsum/leaching for saline/alkaline, compost+biochar for sandy, subsoiling+gypsum for clay).
4. **Unified ActionPlans**: Merges diagnostics, urea/fertilizer guidance, and soil conditioning into prioritized, conflict-resolved executable checklists (`UnifiedActionPlanBuilder`).
5. **Enterprise Hierarchy & RBAC**: `Farm -> FieldPlot -> CropCycle / SoilProfile`, historical scan and soil logs, role-based access (`Agronomist`, `FarmManager`, `FieldOperator`), domain events, alerts, and immutable audit logs.

## Running Locally

```bash
pip install -e ".[dev]"
uvicorn agricore.web.app:create_app --factory --host 0.0.0.0 --port 8000
```

Open `http://localhost:8000` for the web dashboard or `http://localhost:8000/docs` for interactive Swagger OpenAPI documentation.

## Running Tests

```bash
pytest
```

## Deploying to a Public URL (Opens on Any Laptop)

### Option A: Render (One-Click Public HTTPS URL via `render.yaml`)
1. Push this directory to a GitHub/GitLab repository.
2. In Render, choose **New Blueprint Instance** and select the repo (`render.yaml` provisions both the Dockerized FastAPI service and managed PostgreSQL).
3. Once deployed, Render provides a public `https://<your-app>.onrender.com` URL accessible from any laptop browser.

### Option B: Docker / Cloud Run / Railway / Fly.io
Build and run anywhere with environment variables:
```bash
docker build -t agricore .
docker run -p 8000:8000 -e DATABASE_URL="sqlite:///./data/agricore.db" agricore
```
Or run `docker compose up --build` for FastAPI + PostgreSQL.
