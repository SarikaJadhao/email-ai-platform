# AI Email Automation Platform

An AI-powered email automation system built with **Django, Celery, PostgreSQL, Redis, and Ollama LLM**.

This application allows users to:

* Rewrite emails using LLM (Mistral)
* Classify intent using ML
* Detect priority automatically
* Schedule emails for future AI generation
* Process tasks asynchronously using Celery
* Track email statuses in a modern dashboard

---

## Application Screenshots

| Dashboard | Compose Email |
|-----------|---------------|
| ![Dashboard](dashboard.png) | ![Compose](compose_page.png) |

| Processing Screen | AI Generated Email |
|-------------------|-------------------|
| ![Processing](processing_page.png) | ![Generated](ai_generated_email.png) |

## Tech Stack

* **Backend:** Django
* **Database:** PostgreSQL
* **Async Processing:** Celery + Redis
* **Scheduler:** Celery Beat
* **LLM:** Ollama (Mistral)
* **ML:** scikit-learn (Intent Classification)
* **Containerization:** Docker & Docker Compose

---

## Architecture Overview

```
User → Django Web → PostgreSQL
                 ↓
              Redis (Broker)
                 ↓
         Celery Worker (Async Tasks)
                 ↓
           Ollama LLM (Mistral)
```

### Async Flow

1. User submits email
2. Email saved with status = `processing`
3. Celery worker generates AI output
4. Status updated to `sent`
5. Dashboard auto-reflects change

### Scheduled Flow

1. User schedules email
2. Email saved with status = `scheduled`
3. Celery Beat runs every minute
4. When time ≤ now:

   * Status → `processing`
   * Async generation triggered
5. Final status → `sent`

---

## AI Features

### Email Rewriting (LLM)

* Tone-based rewriting (professional, friendly, strict, follow-up)
* Structured output:

  * Subject
  * Summary
  * Body

### Intent Classification (ML)

Uses trained logistic regression model to classify:

* Complaint
* Meeting
* Request
* Follow-up
* Job

### Priority Detection

Automatically determines:

* High
* Medium
* Low

---

## Dashboard Features

* Dark professional UI
* Status badges (Scheduled / Processing / Sent)
* Search & filtering
* Delete emails
* Real-time async updates
* Placeholder handling for scheduled emails

---

## 🐳 Running Locally (Docker)

### 1️⃣ Clone repository

```bash
git clone <your-repo-url>
cd email-ai-platform
```

---

### 2️⃣ Start services

```bash
docker-compose up --build
```

---

### 3️⃣ Access application

```
http://localhost:8000
```

---

### 4️⃣ Create superuser

```bash
docker-compose exec web python manage.py createsuperuser
```

---

## Environment Requirements

* Docker Desktop
* Ollama installed locally
* Mistral model pulled:

```bash
ollama pull mistral
```


## Architecture Diagram (Mermaid – GitHub Compatible)

flowchart LR

    User[User Browser] -->|HTTP Request| Django[Django Web App]

    Django -->|Save Email| DB[(PostgreSQL)]
    Django -->|Send Task| Redis[(Redis Broker)]

    Redis --> Celery[Celery Worker]
    Celery -->|Generate Email| Ollama[Ollama LLM - Mistral]
    Celery -->|Update Status| DB

    CeleryBeat[Celery Beat Scheduler] -->|Every Minute| Celery

    DB -->|Fetch Status| Django
    Django -->|Render Dashboard| User


## Key Engineering Highlights

* Fully asynchronous architecture
* Proper separation of:

  * Web layer
  * Background workers
  * Scheduler
  * AI service layer
* Production-style Docker setup
* Timezone-aware scheduling
* Background task orchestration
* Clean error handling
* Modular service structure

---

## Future Improvements

* SMTP integration for actual email sending
* Cancel scheduled emails
* User roles
* Analytics dashboard
* API versioning
* Deployment on AWS EC2

---

## Author

Sarika Jadhao
Backend & AI Engineering Project

---

# Why This Project Stands Out

This is not just CRUD.

It demonstrates:

* Async task orchestration
* LLM integration
* ML model deployment
* Distributed components
* Production-like architecture

---

