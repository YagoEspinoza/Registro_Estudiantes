import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.students import router as students_router

app = FastAPI(
    title="Sistema de Registro de Estudiantes",
    description="API REST para gestión de estudiantes",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students_router)

@app.get("/")
async def root():
    return {"message": "API de Registro de Estudiantes funcionando"}
