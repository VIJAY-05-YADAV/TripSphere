# TripSphere — Travel Search, Hotel Inventory & Reservation Platform

A runnable educational full-stack monorepo aligned to Project 11 in the supplied assessment handbook. It includes a Next.js traveler/property portal, Express business API, PostgreSQL/Prisma data model, Redis/BullMQ worker, and a FastAPI pricing/search service.

## Quick start
1. Install Docker Desktop and Docker Compose.
2. Copy `.env.example` to `.env` (defaults are local-demo values only).
3. Run `docker compose up --build`.
4. Open the UI at http://localhost:3000, API docs at http://localhost:4000/api-docs, FastAPI docs at http://localhost:8000/docs.
5. Seed data is loaded automatically by the API container on startup.

Demo accounts (password: `TripSphere123!`):
- traveler: `traveler@tripsphere.local`
- property manager: `manager@tripsphere.local`
- support: `support@tripsphere.local`
- admin: `admin@tripsphere.local`

## Local development
- `cd apps/api && npm install && npx prisma migrate dev && npm run seed && npm run dev`
- `cd apps/web && npm install && npm run dev`
- `cd services/engine && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8000`

## Main workflows
Search hotels, inspect room options, hold inventory, confirm a sandbox payment, view reservations, cancel an eligible reservation, and view refund state. Property managers can inspect/update property inventory and bookings. Admin/support views provide operational summaries.

## Architecture / ownership
- Next.js: presentation only; all business rules are enforced by the API.
- Express + Prisma: authoritative owner of users, properties, rooms, inventory, holds, reservations, payments, cancellations, and audit events.
- FastAPI: stateless pricing calculations and search ranking; it does not own booking data.
- PostgreSQL: system of record. Redis/BullMQ: asynchronous expiry/notification jobs.

## Important demo limitations
Payment, email, maps and provider callbacks are sandbox/mock adapters; no real money is charged and no real provider credentials are required. Replace adapters and configure secrets before any real deployment. Demo JWT secret and credentials must never be used in production. GPS/location is not part of this travel product.

## Quality commands
- API: `cd apps/api && npm test`
- Web: `cd apps/web && npm test`
- Python: `cd services/engine && pytest`
- E2E: `cd apps/web && npx playwright test`

## Assessment coverage
See `docs/ASSESSMENT-MATRIX.md`, `docs/ARCHITECTURE.md`, `docs/DATA-MODEL.md`, `docs/INCIDENT-RUNBOOK.md`, and `docs/API.md`. Swagger is exposed at `/api-docs`; an importable Postman collection is in `postman/`.
