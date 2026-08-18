import { createRouter, createWebHistory } from 'vue-router'
import TraceViewer from '../views/TraceViewer.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/trace',
      name: 'TraceViewer',
      component: TraceViewer
    }
  ]
})

export default router
