from fastapi import FastAPI

from assistente_faq.api import health, repos
from assistente_faq.api.errors import register_error_handlers

app = FastAPI(title="Assistente FAQ IA", version="0.1.0")

app.include_router(health.router)
app.include_router(repos.router)
register_error_handlers(app)
