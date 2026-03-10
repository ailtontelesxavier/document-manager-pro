<template>
  <div class="auth-shell">
    <div class="card auth-card grid">
      <h1>Entrar</h1>
      <input v-model="form.email" class="input" placeholder="E-mail" />
      <input v-model="form.password" class="input" type="password" placeholder="Senha" />
      <button class="btn" @click="submit">Entrar</button>
      <p v-if="auth.error" class="error">{{ auth.error }}</p>
      <RouterLink to="/register" class="muted">Criar conta</RouterLink>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const auth = useAuthStore()
const form = reactive({ email: '', password: '' })

async function submit() {
  await auth.login(form)
  router.push('/')
}
</script>
