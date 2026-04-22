# Hospital Bulk Processing System

A **production-grade bulk processing system** built using **FastAPI, Celery, and Redis** to efficiently process CSV-based hospital data at scale.

This system demonstrates **asynchronous processing, fault tolerance, and distributed system design** — similar to real-world data pipelines.

# File Structure

hospital-bulk-processor/
│
├── app/
│   ├── api/
│   │   └── routes.py                # API endpoints
│   │
│   ├── core/
│   │   ├── config.py                # Settings (BASE_API_URL, REDIS_URL)
│   │   └── logging_config.py        # Logging setup
│   │
│   ├── schemas/
│   │   └── response_models.py       # (Optional) Pydantic response schemas
│   │
│   ├── services/
│   │   └── bulk_service.py          # Celery task logic
│   │
│   ├── storage/
│   │   ├── memory_store.py          # In-memory (dev)
│   │   └── redis_store.py           # Redis (production)
│   │
│   ├── utils/
│   │   ├── csv_parser.py            # CSV parsing + validation
│   │   ├── retry.py                 # Retry logic
│   │   └── rate_limiter.py          # Rate limiting
│   │
│   ├── workers/
│   │   └── celery_worker.py         # Celery app config
│   │
│   └── main.py                     # FastAPI entrypoint
│
├── tests/                          # (Optional but recommended)
│   ├── test_csv_parser.py
│   ├── test_routes.py
│   └── test_bulk_service.py
│
├── data/                          # (Data and Sample output)
│   ├── data.csv
│   ├── hospital-api-output.pdf
|
├── docker-compose.yml              # Run app + Redis together
├── Dockerfile                      # Container config
├── requirements.txt
├── README.md
├── .gitignore
└── .env                            # (Optional for env vars)

---

## Features

* Upload CSV files (Excel-compatible)
* Asynchronous background processing using Celery
* Retry mechanism for resilient external API calls
* Rate limiting to prevent API throttling
* Real-time batch tracking with progress updates
* Detailed success & failure reporting per row
* Robust CSV parsing (handles BOM, malformed headers, edge cases)
* Structured logging with contextual metadata (batch_id)
* Modular and scalable architecture

---

## Architecture

```
Client → FastAPI → Celery Worker → External Hospital API
                     ↓
                   Redis (Broker + Shared State)
```

### Key Design Decisions

* **Celery** used for async task processing (non-blocking API)
* **Redis** used as both message broker and shared state store
* **Batch-based processing** to support atomic activation
* **Separation of concerns** between API and worker

---

## Tech Stack

| Component            | Technology |
| -------------------- | ---------- |
| API Layer            | FastAPI    |
| Async Processing     | Celery     |
| Broker & Persistence | Redis      |
| HTTP Client          | httpx      |
| Containerization     | Docker     |

---

## Setup

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd hospital-bulk-processor
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Redis

```bash
docker run -p 6379:6379 redis
```

---

## Run Application

### Start FastAPI Server

```bash
uvicorn app.main:app
```

### Start Celery Worker (Windows compatible)

```bash
celery -A app.workers.celery_worker.celery_app worker --pool=solo --loglevel=info
```

---

## API Endpoints

### Upload CSV

```
POST /hospitals/bulk
```

### Get Batch Status

```
GET /hospitals/bulk/{batch_id}
```

---

## Sample CSV

```
name,address,phone
City Hospital,Delhi,1234567890
Apollo Clinic,Mumbai,9876543210
Care Hospital,Hyderabad,
```

---

## Example Response

```json
{
  "batch_id": "uuid",
  "total": 3,
  "processed": 3,
  "failed": 0,
  "status": "completed"
}
```

---

## Key Engineering Highlights

* Built a **distributed async system** using Celery workers
* Implemented **retry + rate limiting** for external API reliability
* Solved **real-world CSV issues** (BOM, malformed headers, trailing commas)
* Designed **batch processing workflow with activation phase**
* Implemented **logging strategy with contextual tracing**
* Identified and solved **state-sharing issues between processes**

---

## Challenges & Learnings

* **Celery on Windows** requires `solo` pool due to multiprocessing limitations
* **In-memory storage is not shared across processes**
* Introduced Redis to enable **shared state across services**
* Handled external API failures gracefully with retries

---

## Future Improvements

* WebSocket-based real-time progress updates
* Horizontal scaling of Celery workers
* Replace Redis with persistent DB (Postgres)
* Authentication & rate limiting per user
* Kubernetes deployment for scaling

---

## Deployment

Deployed on: *(Add Render/Railway link here)*

---

## Author

**Deepak Maurya**
Senior Software Engineer (Python)

---

## ⭐ If you like this project

Give it a star ⭐ — it helps!
