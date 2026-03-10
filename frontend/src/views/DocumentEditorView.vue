<template>
  <div class="grid">
    <div class="toolbar">
      <div>
        <h1>{{ isEdit ? 'Editar documento' : 'Novo documento' }}</h1>
        <p class="muted">Editor estruturado com versionamento no MongoDB.</p>
      </div>
      <div style="display:flex; gap:12px">
        <RouterLink class="btn secondary" to="/documents">Voltar</RouterLink>
        <button class="btn" @click="save">Salvar</button>
      </div>
    </div>

    <div class="card grid grid-2">
      <div>
        <label>Título</label>
        <input v-model="form.title" class="input" />
      </div>
      <div>
        <label>Slug</label>
        <input v-model="form.slug" class="input" placeholder="gerado automaticamente se vazio" />
      </div>
      <div class="grid" style="grid-column:1/-1">
        <label>Resumo</label>
        <textarea v-model="form.summary" class="textarea" rows="3"></textarea>
      </div>
      <div>
        <label>Status</label>
        <select v-model="form.status" class="select">
          <option value="draft">Rascunho</option>
          <option value="review">Em revisão</option>
          <option value="published">Publicado</option>
          <option value="archived">Arquivado</option>
        </select>
      </div>
      <div>
        <label>Versão atual</label>
        <input :value="versionLabel" class="input" disabled />
      </div>
    </div>

    <EditorJs v-model="form.content" />
  </div>
</template>

<script setup>
import { computed, onMounted, reactive } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import EditorJs from '../components/EditorJs.vue'
import { useDocumentsStore } from '../stores/documents'

const route = useRoute()
const router = useRouter()
const store = useDocumentsStore()
const isEdit = computed(() => Boolean(route.params.id))
const versionLabel = computed(() => isEdit.value ? `v${store.current?.current_version || 1}` : 'v1')

const form = reactive({
  title: '',
  slug: '',
  summary: '',
  status: 'draft',
  content: { time: Date.now(), blocks: [], version: '2.31.0' },
})

onMounted(async () => {
  if (isEdit.value) {
    const data = await store.fetchOne(route.params.id)
    form.title = data.title
    form.slug = data.slug
    form.summary = data.summary || ''
    form.status = data.status
    form.content = data.content || { time: Date.now(), blocks: [], version: '2.31.0' }
  }
})

async function save() {
  const payload = { ...form }
  if (isEdit.value) {
    await store.update(route.params.id, payload)
  } else {
    await store.create(payload)
  }
  router.push('/documents')
}
</script>
