import { createRouter, createWebHistory } from 'vue-router'


const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '',
      component: () => import('@/views/auth/Login.vue'),
      name: 'login',
    },{
      path:'/app',
      component: () => import('@/components/Layout.vue'),
      children: [
        {
          path: '',
          component: () => import('@/views/app/Dashboard.vue'),
          name: 'dashboard'
        }
      ]
    }
  ],
})

export default router
