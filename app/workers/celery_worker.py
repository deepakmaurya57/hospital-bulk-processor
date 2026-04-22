from celery import Celery
from app.core.config import REDIS_URL

# Create Celery app
celery_app = Celery(
    "worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)

# Ensure tasks are discovered
celery_app.autodiscover_tasks(["app.services"])

# Route tasks (optional but good practice)
celery_app.conf.task_routes = {
    "app.services.bulk_service.process_bulk_task": {"queue": "bulk-queue"}
}

# Windows compatibility (IMPORTANT)
celery_app.conf.update(
    worker_pool="solo",
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True
)