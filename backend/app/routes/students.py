from fastapi import APIRouter, HTTPException
from app.models.student import Student, StudentUpdate
from app.services.firestore_service import FirestoreService

router = APIRouter(prefix="/api/students", tags=["students"])

async def get_service():
    return FirestoreService()

@router.get("/")
async def list_students():
    service = await get_service()
    students = await service.get_all()
    return students

@router.get("/{student_id}")
async def get_student(student_id: str):
    service = await get_service()
    student = await service.get_by_id(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return student

@router.post("/")
async def create_student(student: Student):
    service = await get_service()
    new_id = await service.create(student)
    return {"id": new_id, "message": "Estudiante registrado exitosamente"}

@router.put("/{student_id}")
async def update_student(student_id: str, student: StudentUpdate):
    service = await get_service()
    existing = await service.get_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    await service.update(student_id, student)
    return {"message": "Estudiante actualizado exitosamente"}

@router.delete("/{student_id}")
async def delete_student(student_id: str):
    service = await get_service()
    existing = await service.get_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    await service.delete(student_id)
    return {"message": "Estudiante eliminado exitosamente"}
