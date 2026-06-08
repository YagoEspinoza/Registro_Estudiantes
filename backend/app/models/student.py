from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class Student(BaseModel):
    id: Optional[str] = None
    nombre: str = Field(..., min_length=1, max_length=100)
    apellido: str = Field(..., min_length=1, max_length=100)
    edad: int = Field(..., ge=1, le=120)
    carrera: str = Field(..., min_length=1, max_length=100)
    correo: EmailStr

class StudentUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    apellido: Optional[str] = Field(None, min_length=1, max_length=100)
    edad: Optional[int] = Field(None, ge=1, le=120)
    carrera: Optional[str] = Field(None, min_length=1, max_length=100)
    correo: Optional[EmailStr] = None
