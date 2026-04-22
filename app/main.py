from fastapi import FastAPI
from app.api import routes, external_routes
from app.core.logging_config import setup_logging

setup_logging()

app = FastAPI(title="Hospital Bulk Processor")

app.include_router(routes.router)
app.include_router(external_routes.router)
