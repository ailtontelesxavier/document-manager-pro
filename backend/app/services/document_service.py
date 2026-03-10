from bson import ObjectId
from fastapi import HTTPException
from slugify import slugify
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.mongo import get_mongo_db
from app.models.user import User
from app.repositories.document_repository import DocumentRepository
from app.schemas.document import DocumentCreate, DocumentUpdate


class DocumentService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = DocumentRepository(db)
        self.mongo = get_mongo_db()

    async def _ensure_unique_slug(self, slug: str, current_id: int | None = None) -> str:
        candidate = slugify(slug) or 'documento'
        unique_slug = candidate
        counter = 1
        while True:
            existing = await self.repo.get_by_slug(unique_slug)
            if not existing or existing.id == current_id:
                return unique_slug
            counter += 1
            unique_slug = f'{candidate}-{counter}'

    async def list_documents(self, user: User):
        items = await self.repo.list_by_author(user.id)
        return [await self._serialize(item) for item in items]

    async def get_document(self, document_id: int, user: User):
        item = await self.repo.get_by_id(document_id, user.id)
        if not item:
            raise HTTPException(status_code=404, detail='Documento não encontrado')
        return await self._serialize(item)

    async def create_document(self, payload: DocumentCreate, user: User):
        slug = await self._ensure_unique_slug(payload.slug or payload.title)
        mongo_result = await self.mongo.documents_content.insert_one(payload.content.model_dump())
        await self.mongo.document_versions.insert_one({
            'document_slug': slug,
            'version': 1,
            'content': payload.content.model_dump(),
        })
        item = await self.repo.create(
            title=payload.title,
            slug=slug,
            summary=payload.summary,
            status=payload.status,
            author_id=user.id,
            mongo_content_id=str(mongo_result.inserted_id),
            current_version=1,
        )
        return await self._serialize(item)

    async def update_document(self, document_id: int, payload: DocumentUpdate, user: User):
        item = await self.repo.get_by_id(document_id, user.id)
        if not item:
            raise HTTPException(status_code=404, detail='Documento não encontrado')

        new_slug = await self._ensure_unique_slug(payload.slug or payload.title, current_id=item.id)
        next_version = item.current_version + 1

        if item.mongo_content_id:
            await self.mongo.documents_content.update_one(
                {'_id': ObjectId(item.mongo_content_id)},
                {'$set': payload.content.model_dump()},
            )
        else:
            mongo_result = await self.mongo.documents_content.insert_one(payload.content.model_dump())
            item.mongo_content_id = str(mongo_result.inserted_id)

        await self.mongo.document_versions.insert_one({
            'document_slug': new_slug,
            'version': next_version,
            'content': payload.content.model_dump(),
        })

        item.title = payload.title
        item.slug = new_slug
        item.summary = payload.summary
        item.status = payload.status
        item.current_version = next_version
        item = await self.repo.save(item)
        return await self._serialize(item)

    async def _serialize(self, item):
        content = None
        if item.mongo_content_id:
            content = await self.mongo.documents_content.find_one({'_id': ObjectId(item.mongo_content_id)})
            if content:
                content['_id'] = str(content['_id'])
        return {
            'id': item.id,
            'title': item.title,
            'slug': item.slug,
            'summary': item.summary,
            'status': item.status,
            'author_id': item.author_id,
            'current_version': item.current_version,
            'created_at': item.created_at,
            'updated_at': item.updated_at,
            'content': content,
        }
