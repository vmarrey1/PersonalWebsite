# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run development server
python app.py
# Access at http://localhost:5000
```

## Architecture

Single-page application with Flask backend serving a JavaScript frontend.

**Backend** (`app.py`): Flask app with two routes - `/` serves the HTML template, `/api/projects` returns project data as JSON.

**Frontend**: Tab-based navigation using vanilla JavaScript. Projects are fetched from the API and rendered dynamically as cards.

**Styling**: Dark theme with purple/cyan gradient accents. Uses CSS variables for theming, glassmorphism effects with `backdrop-filter`, and CSS Grid for responsive layouts.

## Project Data

Edit the `PROJECTS` list in `app.py` to add/modify projects. Each project has: `title`, `description`, and `technologies` (array of strings).
