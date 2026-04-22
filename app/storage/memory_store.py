store = {}


def init_batch(batch_id, total):
    store[batch_id] = {
        "total": total,
        "processed": 0,
        "failed": 0,
        "status": "in_progress",
        "results": []
    }


def update_progress(batch_id, result):
    batch = store.get(batch_id)
    if not batch:
        return

    batch["processed"] += 1

    if result["status"] == "failed":
        batch["failed"] += 1

    batch["results"].append(result)


def complete_batch(batch_id):
    if batch_id in store:
        store[batch_id]["status"] = "completed"


def get_batch(batch_id):
    batch = store.get(batch_id)

    if not batch:
        return None

    if batch["total"] > 0:
        batch["progress"] = round(
            (batch["processed"] / batch["total"]) * 100, 2
        )
    else:
        batch["progress"] = 0

    return batch