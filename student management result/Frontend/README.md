# SMRS Frontend v2.1

Glassmorphic, bilingual (English / Kiswahili), role-based **Student Management & Result System** frontend.

Pure HTML5 · CSS3 (Custom Properties) · Vanilla JS (ES6+) — no build tools, no frameworks.

## Features

- **7 roles:** Super Admin, School Admin, Head Teacher, Teacher, Accountant, Student, Parent/Guardian
- **Glassmorphism UI** with soft mesh backgrounds, frosted cards, and ambient shadows
- **Dark / Light theme** toggle (persisted in `localStorage`)
- **English / Kiswahili** language switch including bilingual navigation (persisted)
- **Auth gateway** with email login, school registration, and quick role demo chips
- **RBAC** — sidebar, pages, and actions filtered by role; 403 glass screen for denied access
- **localStorage persistence** for demo data, session, and preferences
- **Workflows:** school approvals, marks pipeline (Teacher → Head Teacher → Publish), attendance, TSh fee payments & balances

## Run

1. Extract `SMRS_FRONTEND`.
2. Open `index.html` in a modern browser (Chrome / Edge / Firefox) or use VS Code Live Server.
3. Sign in with any email/password, **or** click a **Quick role demo** chip.

## Project structure

```text
SMRS_FRONTEND/
├── index.html              # Auth gate + app shell
├── README.md
├── css/
│   └── style.css           # Design system, themes, responsive, print
├── js/
│   ├── data.js             # Seed data + localStorage store
│   ├── auth.js             # Session + 7-role RBAC
│   ├── workflows.js        # Business actions
│   └── app.js              # UI renderer, i18n, modals, toasts
└── assets/
    └── smrs-logo.svg
```

## Demo data

- Currency: **TSh**
- Academic year: **2026**
- Schools: Mwanga Secondary (Mbeya), Bright Future Primary (Dar es Salaam)
- Pending registrations for Super Admin approval

## Notes

- Frontend demonstration only — not production authentication.
- Reset demo data from Settings if needed.
- Next integration step: connect to a FastAPI (or other) backend with real auth, tenant isolation, and server-side RBAC.
