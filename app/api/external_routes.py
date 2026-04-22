from fastapi import APIRouter
import httpx

from app.core.logging_config import get_logger

router = APIRouter(tags=["EXTERNAL API WRAPPERS"])

logger = get_logger(__name__)

BASE_API_URL = "https://hospital-directory.onrender.com"


# 1. Create individual hospital
@router.post("/hospitals/")
def create_individual_hospital(payload: dict):
    logger.info("Creating hospital via external API")

    response = httpx.post(
        f"{BASE_API_URL}/hospitals/",
        json=payload
    )

    return response.json()


# 2. Get all hospitals
@router.get("/hospitals/")
def get_all_hospitals():
    logger.info("Fetching all hospitals")

    response = httpx.get(f"{BASE_API_URL}/hospitals/")
    return response.json()


# 3. Get hospitals by batch ID
@router.get("/hospitals/batch/{batch_id}")
def get_hospitals_by_batch_ID(batch_id: str):
    logger.info("Fetching external batch | batch_id=%s", batch_id)

    response = httpx.get(
        f"{BASE_API_URL}/hospitals/batch/{batch_id}"
    )

    return response.json()


# 4. Activate batch
@router.patch("/hospitals/batch/{batch_id}/activate")
def activate_all_hospitals_in_batch(batch_id: str):
    logger.info("Activating batch | batch_id=%s", batch_id)

    response = httpx.patch(
        f"{BASE_API_URL}/hospitals/batch/{batch_id}/activate"
    )

    return response.json()


# 5. Delete batch
@router.delete("/hospitals/external/batch/{batch_id}")
def delete_all_hospitals_in_batch(batch_id: str):
    logger.info("Deleting external batch | batch_id=%s", batch_id)

    response = httpx.delete(
        f"{BASE_API_URL}/hospitals/batch/{batch_id}"
    )

    return {
        "message": "Batch deleted",
        "batch_id": batch_id
    }
