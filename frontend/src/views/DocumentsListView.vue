<template>
  <div class="grid">
    <div class="toolbar">
      <div>
        <h1>Documentos</h1>
        <p class="muted">Gerencie seus documentos e versões.</p>
      </div>
      <RouterLink class="btn" to="/documents/new">Novo documento</RouterLink>
    </div>

    <div class="card">
      <table class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Título</th>
            <th>Status</th>
            <th>Versão</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in store.items" :key="item.id">
            <td>{{ item.id }}</td>
            <td>
              <div>{{ item.title }}</div>
              <div class="muted">/{{ item.slug }}</div>
            </td>
            <td><span class="badge">{{ item.status }}</span></td>
            <td>v{{ item.current_version }}</td>
            <td><RouterLink :to="`/documents/${item.id}`">Editar</RouterLink></td>
          </tr>
          <tr v-if="!store.items.length">
            <td colspan="5" class="muted">Nenhum documento encontrado.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useDocumentsStore } from '../stores/documents'

const store = useDocumentsStore()
onMounted(() => store.fetchAll())
</script>
