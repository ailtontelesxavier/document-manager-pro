from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.postgres import get_db_session
from app.schemas.document import DocumentCreate, DocumentOut, DocumentUpdate
from app.services.document_service import DocumentService

router = APIRouter(prefix='/documents', tags=['documents'])


@router.get('', response_model=list[DocumentOut])
async def list_documents(user=Depends(get_current_user), db: AsyncSession = Depends(get_db_session)):
    return await DocumentService(db).list_documents(user)


@router.get('/{document_id}', response_model=DocumentOut)
async def get_document(document_id: int, user=Depends(get_current_user), db: AsyncSession = Depends(get_db_session)):
    return await DocumentService(db).get_document(document_id, user)


@router.post('', response_model=DocumentOut)
async def create_document(payload: DocumentCreate, user=Depends(get_current_user), db: AsyncSession = Depends(get_db_session)):
    return await DocumentService(db).create_document(payload, user)


@router.put('/{document_id}', response_model=DocumentOut)
async def update_document(document_id: int, payload: DocumentUpdate, user=Depends(get_current_user), db: AsyncSession = Depends(get_db_session)):
    return await DocumentService(db).update_document(document_id, payload, user)
