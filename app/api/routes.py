from fastapi import APIRouter, UploadFile, File
from uuid import uuid4

from app.utils.csv_parser import parse_csv
from app.services.bulk_service import process_bulk_task
from app.storage.redis_store import get_batch, init_batch
from app.core.logging_config import get_logger

router = APIRouter(tags=["Bulk Processing System (CORE FEATURE)"])

logger = get_logger(__name__)

BASE_API_URL = "https://hospital-directory.onrender.com"


# Bulk upload
@router.post("/hospitals/bulk")
async def upload_bulk(file: UploadFile = File(...)):
    logger.info("Received bulk upload request")

    content = (await file.read()).decode()
    hospitals = parse_csv(content)

    batch_id = str(uuid4())

    # Initialize batch in Redis
    init_batch(batch_id, len(hospitals))

    logger.info(
        "Batch created | batch_id=%s | total=%s",
        batch_id,
        len(hospitals)
    )

    process_bulk_task.delay(batch_id, hospitals)

    return {
        "batch_id": batch_id,
        "status": "processing_started",
        "total": len(hospitals)
    }


# Get bulk status
@router.get("/hospitals/bulk/{batch_id}")
def get_status(batch_id: str):
    logger.info("Fetching batch status | batch_id=%s", batch_id)

    result = get_batch(batch_id)

    if not result:
        logger.warning("Batch not found | batch_id=%s", batch_id)

    return result


# CSV validation (bonus feature)
@router.post("/hospitals/bulk/validate")
async def validate_csv(file: UploadFile = File(...)):
    content = (await file.read()).decode()

    try:
        hospitals = parse_csv(content)

        return {
            "valid": True,
            "total": len(hospitals),
            "message": "CSV is valid"
        }

    except Exception as e:
        return {
            "valid": False,
            "error": str(e)
        }
