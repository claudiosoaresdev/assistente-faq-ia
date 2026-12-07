from fastapi import FastAPI

from assistente_faq.api import health

app = FastAPI(title="Assistente FAQ IA", version="0.1.0")

app.include_router(health.router)
