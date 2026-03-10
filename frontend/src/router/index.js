import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import AppLayout from '../layouts/AppLayout.vue'
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import DashboardView from '../views/DashboardView.vue'
import DocumentsListView from '../views/DocumentsListView.vue'
import DocumentEditorView from '../views/DocumentEditorView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/login', component: LoginView },
    { path: '/register', component: RegisterView },
    {
      path: '/',
      component: AppLayout,
      meta: { requiresAuth: true },
      children: [
        { path: '', component: DashboardView },
        { path: 'documents', component: DocumentsListView },
        { path: 'documents/new', component: DocumentEditorView },
        { path: 'documents/:id', component: DocumentEditorView, props: true },
      ],
    },
  ],
})

router.beforeEach(async (to) => {
  const auth = useAuthStore()
  if (auth.token && !auth.user) {
    try { await auth.fetchMe() } catch (_) { auth.logout() }
  }
  if (to.meta.requiresAuth && !auth.token) {
    return '/login'
  }
  if ((to.path === '/login' || to.path === '/register') && auth.token) {
    return '/'
  }
})

export default router
