from contextlib import asynccontextmanager

import uvicorn 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

from app.backend.routers import endpoints
from app.backend.scripts.populate_db import populate


@asynccontextmanager
async def lifespan(app: FastAPI):
    populate()
    yield   

def start():
    uvicorn.run("app.backend.main:app", host="0.0.0.0", port=8000, reload=True)

app = FastAPI(
    title="F1 Drivers API",
    description="A REST API for Formula 1 drivers.",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", include_in_schema=False)
def redirect_driver():
    return RedirectResponse(url="/drivers")

app.include_router(endpoints.router)