# Document Manager Pro

Projeto profissional base para criação e gerenciamento de documentos com:

- Vue 3 + Vite + Pinia + Vue Router + Editor.js
- FastAPI assíncrono
- PostgreSQL para autenticação, metadados, permissões e auditoria
- MongoDB para conteúdo e versionamento dos blocos do Editor.js
- Docker Compose
- JWT access token
- Alembic

## Subir o projeto

```bash
docker compose up --build
```

Frontend: `http://localhost:5173`

Backend: `http://localhost:8000/docs`

## Usuário seed sugerido

Depois de subir e aplicar migração, crie um usuário via endpoint `/api/v1/auth/register`.

## Estrutura

- `backend/` API FastAPI
- `frontend/` aplicação Vue 3

## Próximos passos

- refresh token com blacklist/rotation
- RBAC por documento e workspace
- upload de imagem no Editor.js
- busca full-text no PostgreSQL + índice textual no Mongo
- exportação HTML/PDF
- logs/auditoria por ação
