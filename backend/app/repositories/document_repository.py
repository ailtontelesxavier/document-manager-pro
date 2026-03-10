from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.document import Document


class DocumentRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_by_author(self, author_id: int) -> list[Document]:
        result = await self.db.execute(
            select(Document).where(Document.author_id == author_id).order_by(Document.id.desc())
        )
        return list(result.scalars().all())

    async def get_by_id(self, document_id: int, author_id: int) -> Document | None:
        result = await self.db.execute(
            select(Document).where(Document.id == document_id, Document.author_id == author_id)
        )
        return result.scalar_one_or_none()

    async def get_by_slug(self, slug: str) -> Document | None:
        result = await self.db.execute(select(Document).where(Document.slug == slug))
        return result.scalar_one_or_none()

    async def create(self, **data) -> Document:
        item = Document(**data)
        self.db.add(item)
        await self.db.commit()
        await self.db.refresh(item)
        return item

    async def save(self, item: Document) -> Document:
        self.db.add(item)
        await self.db.commit()
        await self.db.refresh(item)
        return item
