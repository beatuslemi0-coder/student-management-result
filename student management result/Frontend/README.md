# SMRS Frontend v2.2

Glassmorphic, bilingual (English / Kiswahili) **Student Management & Result System** with a public animated landing page.

Pure HTML5 · CSS3 · Vanilla JS — no build step.

## What’s included

- **Public Landing Page** (default entry)
  - Sticky glass navbar, typewriter hero, floating preview cards
  - Scroll-triggered impact counters
  - Feature pillars + classroom/books imagery
  - Interactive 7-role showcase with “Try Demo”
  - 3-step How it Works + enterprise footer
- **Auth gateway** (Sign in / Register school / Quick role demo)
- **7 role dashboards** with RBAC menus
- **Dark / Light** themes + **EN / SW** (persisted)
- **localStorage** demo data & session

## Flow

1. Open `index.html` → **Landing**
2. **Sign In / Portal** → Auth screen (`← Back to Home` available)
3. Login or **Try Demo as [Role]** → Dashboard
4. **Sign out** → returns to Landing

## Run

Extract and open `index.html` in a modern browser (or Live Server).

## Structure

```text
SMRS_FRONTEND/
├── index.html
├── README.md
├── css/style.css
├── js/
│   ├── data.js
│   ├── auth.js
│   ├── workflows.js
│   ├── landing.js
│   └── app.js
└── assets/
    ├── smrs-logo.svg
    ├── hero-classroom.jpg
    └── hero-books.jpg
```

## Notes

Frontend demonstration only. Next: connect FastAPI backend with real auth and tenant isolation.
