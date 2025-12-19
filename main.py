from fastapi import FastAPI
from fastapi import APIRouter, HTTPException

app = FastAPI(
    title="Math Service",
    description="A simple math service that creates API end points for basic math operations.",
    version="1.0.0",
)

app.add_middleware(
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],)

app.include_router( math_router, prefix="/math", tags=["math"])
