# AI Image Generation Prompt Library

A full-stack library application to manage AI prompts, featuring real-time view counting via Redis and a premium Angular frontend.

## Architecture

- **Backend**: Django (Standard View logic, no DRF as per constraints).
- **Frontend**: Angular 14 with Reactive Forms and Glassmorphism design.
- **Database**: PostgreSQL for persistent prompt storage.
- **Caching**: Redis (Source of truth for view counting).
- **DevOps**: Dockerized setup with `docker-compose`.

## Setup Instructions

1. **Clone the repository** (if applicable).
2. **Ensure Docker and Docker Compose are installed.**
3. **Run the application:**
   ```bash
   docker-compose up --build
   ```
4. **Initialize the database (first run only):**
   ```bash
   docker-compose exec backend python manage.py migrate
   ```
5. **Access the application:**
   - Frontend: [http://localhost:4200](http://localhost:4200)
   - Backend API: [http://localhost:8000/prompts/](http://localhost:8000/prompts/)

## Features

- **List View**: Displays all prompts with their complexity.
- **Detail View**: Shows prompt content and increments view count in Redis.
- **Add Prompt**: Validated Reactive Form (Title min 3 chars, Content min 20 chars, Complexity 1-10).
- **Premium UI**: Dark mode, glassmorphism, responsive grid, and smooth animations.

## Architectural Decisions

- **Django without DRF**: Standard `View` and `JsonResponse` were used to handle API logic. CORS is handled via a custom middleware.
- **Redis as Source of Truth for Views**: The view counter is incremented and stored directly in Redis, ensuring high performance for real-time updates.
- **Angular 14**: Used for a stable, enterprise-grade frontend experience.
- **Multi-stage Docker Builds**: The frontend is built and served via Nginx for production-ready performance.
