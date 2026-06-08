import os
import asyncio
from concurrent.futures import ThreadPoolExecutor
import firebase_admin
from firebase_admin import credentials, firestore
from app.models.student import Student, StudentUpdate


class FirestoreService:
    _initialized = False
    _db = None
    _executor = ThreadPoolExecutor(max_workers=4)

    def __init__(self):
        if not FirestoreService._initialized:
            cred_path = os.getenv("FIREBASE_CREDENTIALS")
            if cred_path and os.path.exists(cred_path):
                cred = credentials.Certificate(cred_path)
                firebase_admin.initialize_app(cred)
            else:
                firebase_admin.initialize_app()
            FirestoreService._initialized = True
        if FirestoreService._db is None:
            FirestoreService._db = firestore.client()
        self.collection = "students"

    async def _run_async(self, fn):
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(FirestoreService._executor, fn)

    async def get_all(self) -> list:
        def _get_all():
            docs = FirestoreService._db.collection(self.collection).stream()
            return [{**doc.to_dict(), "id": doc.id} for doc in docs]
        return await self._run_async(_get_all)

    async def get_by_id(self, student_id: str):
        def _get_by_id():
            doc = FirestoreService._db.collection(self.collection).document(student_id).get()
            if doc.exists:
                return {**doc.to_dict(), "id": doc.id}
            return None
        return await self._run_async(_get_by_id)

    async def create(self, student: Student) -> str:
        def _create():
            doc_ref = FirestoreService._db.collection(self.collection).add(
                student.model_dump(exclude={"id"})
            )
            return doc_ref[1].id
        return await self._run_async(_create)

    async def update(self, student_id: str, student: StudentUpdate):
        def _update():
            data = {k: v for k, v in student.model_dump().items() if v is not None}
            if data:
                FirestoreService._db.collection(self.collection).document(student_id).update(data)
        await self._run_async(_update)

    async def delete(self, student_id: str):
        def _delete():
            FirestoreService._db.collection(self.collection).document(student_id).delete()
        await self._run_async(_delete)
