
import logging
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from fastapi import FastAPI
from src.routers import chat_router


load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Future: DB table creation, warm up LLM Client, etc.
    yield


app = FastAPI(
    title="Customer Support Applicaton",
    description="A customer support application built with FastAPI.",
    version="1.0.0",
)


# ---------Routers ---------
app.include_router(chat_router)