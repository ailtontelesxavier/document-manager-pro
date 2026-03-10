<template>
  <div class="auth-shell">
    <div class="card auth-card grid">
      <h1>Criar conta</h1>
      <input v-model="form.full_name" class="input" placeholder="Nome completo" />
      <input v-model="form.email" class="input" placeholder="E-mail" />
      <input v-model="form.password" class="input" type="password" placeholder="Senha" />
      <button class="btn" @click="submit">Registrar</button>
      <p v-if="auth.error" class="error">{{ auth.error }}</p>
      <RouterLink to="/login" class="muted">Já tenho conta</RouterLink>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const auth = useAuthStore()
const form = reactive({ full_name: '', email: '', password: '' })

async function submit() {
  await auth.register(form)
  router.push('/')
}
</script>
