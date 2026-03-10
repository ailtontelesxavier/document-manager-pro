import { defineStore } from 'pinia'
import { api } from '../services/api'

export const useDocumentsStore = defineStore('documents', {
  state: () => ({
    items: [],
    current: null,
    loading: false,
  }),
  actions: {
    async fetchAll() {
      this.loading = true
      try {
        const { data } = await api.get('/documents')
        this.items = data
      } finally {
        this.loading = false
      }
    },
    async fetchOne(id) {
      const { data } = await api.get(`/documents/${id}`)
      this.current = data
      return data
    },
    async create(payload) {
      const { data } = await api.post('/documents', payload)
      return data
    },
    async update(id, payload) {
      const { data } = await api.put(`/documents/${id}`, payload)
      return data
    },
  },
})
