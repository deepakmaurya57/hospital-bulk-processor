import csv
from io import StringIO
from app.core.logging_config import get_logger

logger = get_logger(__name__)

MAX_HOSPITALS = 20
REQUIRED_FIELDS = {"name", "address"}


def parse_csv(content: str):
    # Remove BOM and trim
    content = content.strip().replace("\ufeff", "")

    reader = csv.DictReader(StringIO(content))

    # 🔥 Validate headers - Prevents bad CSV format
    headers = {h.strip() for h in reader.fieldnames or []}
    if not REQUIRED_FIELDS.issubset(headers):
        raise ValueError(
            "CSV must contain required headers: name, address"
        )

    hospitals = []

    for i, row in enumerate(reader, start=1):
        # Remove empty column (caused by trailing comma)
        row.pop("", None)

        name = (row.get("name") or "").strip()
        address = (row.get("address") or "").strip()
        phone = (row.get("phone") or "").strip()

        if not name or not address:
            logger.error(
                "Invalid row %s | missing required fields | row=%s",
                i,
                row
            )
            raise ValueError(f"Invalid row {i}")

        hospitals.append({
            "row": i,
            "name": name,
            "address": address,
            "phone": phone or None
        })

    # 🔥 Enforce max limit
    if len(hospitals) > MAX_HOSPITALS:
        raise ValueError(
            f"Max {MAX_HOSPITALS} hospitals allowed"
        )

    logger.info(
        "CSV parsed successfully | total_records=%s",
        len(hospitals)
    )

    return hospitals