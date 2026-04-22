from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import httpx

import logging
logger = logging.getLogger(__name__)

@retry(
    stop=stop_after_attempt(3),  # max 3 retries
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(httpx.RequestError),
    reraise=True
)
def make_request_with_retry(client, method, url, **kwargs):
    logger.info(f"Calling API: {method} {url}")
    response = client.request(method, url, timeout=10, **kwargs)
    if response.status_code >= 500:
        logger.warning("Server error, retrying...")
    response.raise_for_status()
    return response