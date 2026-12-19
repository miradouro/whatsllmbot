from fastapi import FastAPI
from app.routers import webhook

app = FastAPI(title="Curso de ChatBot")

app.include_router(webhook.router)



