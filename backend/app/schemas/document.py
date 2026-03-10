from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class EditorJsData(BaseModel):
    time: int | None = None
    blocks: list[dict[str, Any]] = Field(default_factory=list)
    version: str | None = None


class DocumentCreate(BaseModel):
    title: str
    slug: str | None = None
    summary: str | None = None
    status: str = 'draft'
    content: EditorJsData


class DocumentUpdate(BaseModel):
    title: str
    slug: str | None = None
    summary: str | None = None
    status: str = 'draft'
    content: EditorJsData


class DocumentOut(BaseModel):
    id: int
    title: str
    slug: str
    summary: str | None
    status: str
    author_id: int
    current_version: int
    created_at: datetime
    updated_at: datetime | None
    content: dict[str, Any] | None = None

    model_config = {'from_attributes': True}
