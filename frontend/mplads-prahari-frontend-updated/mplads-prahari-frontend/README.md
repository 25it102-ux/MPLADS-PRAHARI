# MPLADS PRAHARI — Frontend

SIH-ready React/Vite frontend prototype for AI-powered MPLADS monitoring.

## Features
- Role-aware demo selector: Ministry, State Nodal Authority, District Authority, MP
- Dashboard, projects, Work Passport, risk analysis
- Fund/trend monitoring and early-warning alerts
- Asset monitoring, compliance, vendors/agencies
- Case management and AI assistant UI
- Map placeholder ready for authorized coordinates
- Reports/CSV export and data-quality view
- What-if/red-team simulator UI
- Demo data clearly labelled as DEMO DATA

## Run
```bash
npm install
npm run dev
```
Open http://localhost:5173

## Backend connection
Copy `.env.example` to `.env` and set:
`VITE_API_URL=http://localhost:8000`

The frontend currently runs fully in demo mode. Backend API integration can replace the demo data through `src/services/api.js`.

## Important
Demo records are synthetic and are not real government/MPLADS records. Risk indicators are not proof of fraud.
