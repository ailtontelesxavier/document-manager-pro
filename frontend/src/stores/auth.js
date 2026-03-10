import { defineStore } from 'pinia'
import { api } from '../services/api'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('dm_token') || '',
    user: null,
    error: '',
  }),
  actions: {
    async login(payload) {
      this.error = ''
      try {
        const { data } = await api.post('/auth/login', payload)
        this.token = data.access_token
        localStorage.setItem('dm_token', this.token)
        await this.fetchMe()
      } catch (error) {
        this.error = error.response?.data?.detail || 'Falha ao autenticar'
        throw error
      }
    },
    async register(payload) {
      this.error = ''
      try {
        const { data } = await api.post('/auth/register', payload)
        this.token = data.access_token
        localStorage.setItem('dm_token', this.token)
        await this.fetchMe()
      } catch (error) {
        this.error = error.response?.data?.detail || 'Falha ao registrar'
        throw error
      }
    },
    async fetchMe() {
      const { data } = await api.get('/auth/me')
      this.user = data
    },
    logout() {
      this.token = ''
      this.user = null
      localStorage.removeItem('dm_token')
    },
  },
})
