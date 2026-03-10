<template>
  <div class="grid">
    <div class="toolbar">
      <div>
        <h1>Dashboard</h1>
        <p class="muted">Visão geral do editor de documentos.</p>
      </div>
      <RouterLink class="btn" to="/documents/new">Novo documento</RouterLink>
    </div>
    <div class="card grid grid-2">
      <div>
        <h3>Stack</h3>
        <p>Vue 3 + Editor.js + FastAPI + PostgreSQL + MongoDB</p>
      </div>
      <div>
        <h3>Recursos</h3>
        <p>Autenticação JWT, versionamento básico e metadados separados do conteúdo.</p>
      </div>
    </div>
  </div>
</template>
