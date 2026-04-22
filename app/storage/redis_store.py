import json
import redis
from app.core.config import REDIS_URL

r = redis.Redis.from_url(REDIS_URL, decode_responses=True)


def init_batch(batch_id, total):
    data = {
        "total": total,
        "processed": 0,
        "failed": 0,
        "status": "in_progress",
        "results": []
    }
    r.set(batch_id, json.dumps(data))


def update_progress(batch_id, result):
    data = r.get(batch_id)
    if not data:
        return

    batch = json.loads(data)

    batch["processed"] += 1

    if result["status"] == "failed":
        batch["failed"] += 1

    batch["results"].append(result)

    r.set(batch_id, json.dumps(batch))


def complete_batch(batch_id):
    data = r.get(batch_id)
    if not data:
        return

    batch = json.loads(data)
    batch["status"] = "completed"

    r.set(batch_id, json.dumps(batch))


def get_batch(batch_id):
    data = r.get(batch_id)
    if not data:
        return None

    batch = json.loads(data)

    if batch["total"] > 0:
        batch["progress"] = round(
            (batch["processed"] / batch["total"]) * 100, 2
        )
    else:
        batch["progress"] = 0

    return batch