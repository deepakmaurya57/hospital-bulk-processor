import httpx
import time
import asyncio

from app.core.config import BASE_API_URL
# from app.storage.memory_store import (
from app.storage.redis_store import (
    update_progress,
    complete_batch
)
from app.workers.celery_worker import celery_app
from app.utils.retry import make_request_with_retry
from app.utils.rate_limiter import rate_limiter
from app.core.logging_config import get_logger

logger = get_logger(__name__)


@celery_app.task(name="app.services.bulk_service.process_bulk_task")
def process_bulk_task(batch_id, hospitals):
    logger.info("Starting bulk processing | batch_id=%s", batch_id)

    start_time = time.time()
    results = []

    with httpx.Client() as client:
        for hospital in hospitals:
            try:
                logger.info(
                    "Processing row %s | batch_id=%s",
                    hospital["row"],
                    batch_id
                )

                # Rate limiting
                asyncio.run(rate_limiter.acquire())

                response = make_request_with_retry(
                    client,
                    "POST",
                    f"{BASE_API_URL}/hospitals/",
                    json={
                        "name": hospital["name"],
                        "address": hospital["address"],
                        "phone": hospital["phone"],
                        "creation_batch_id": batch_id
                    }
                )

                data = response.json()

                result = {
                    "row": hospital["row"],
                    "hospital_id": data["id"],
                    "name": data["name"],
                    "status": "created"
                }

                logger.info(
                    "Hospital created successfully | row=%s | batch_id=%s",
                    hospital["row"],
                    batch_id
                )

            except Exception as e:
                logger.error(
                    "Failed to process row %s | batch_id=%s | error=%s",
                    hospital.get("row"),
                    batch_id,
                    str(e)
                )

                result = {
                    "row": hospital.get("row"),
                    "name": hospital.get("name"),
                    "status": "failed",
                    "error": str(e)
                }

            # 🔥 Update progress (shared state)
            update_progress(batch_id, result)
            results.append(result)

        # 🔥 Activate batch
        activated = False
        try:
            make_request_with_retry(
                client,
                "PATCH",
                f"{BASE_API_URL}/hospitals/batch/{batch_id}/activate"
            )

            activated = True

            logger.info(
                "Batch activated successfully | batch_id=%s",
                batch_id
            )

        except Exception as e:
            logger.error(
                "Batch activation failed | batch_id=%s | error=%s",
                batch_id,
                str(e)
            )

    # 🔥 Mark batch complete
    complete_batch(batch_id)

    logger.info(
        "Bulk processing completed | batch_id=%s",
        batch_id
    )

    return {
        "batch_id": batch_id,
        "processing_time": round(time.time() - start_time, 2),
        "activated": activated,
        "total": len(hospitals),
        "processed": len(results)
    }