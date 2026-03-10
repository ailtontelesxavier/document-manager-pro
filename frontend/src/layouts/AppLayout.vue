<template>
  <div class="layout">
    <aside class="sidebar">
      <h2>Document Manager</h2>
      <p class="muted" style="color:#cbd5e1">{{ auth.user?.full_name }}</p>
      <nav>
        <RouterLink to="/">Dashboard</RouterLink>
        <RouterLink to="/documents">Documentos</RouterLink>
      </nav>
      <div style="margin-top:24px">
        <button class="btn secondary" @click="logout">Sair</button>
      </div>
    </aside>
    <main class="content">
      <RouterView />
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const router = useRouter()

function logout() {
  auth.logout()
  router.push('/login')
}
</script>
