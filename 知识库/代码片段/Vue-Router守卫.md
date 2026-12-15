# Vue Router 路由与登录守卫

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

未登录跳登录页、已登录不再显示登录页（提炼自 pinia_project3）。

## 代码

```js
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', redirect: '/login' },
    { path: '/login', name: 'login',
      component: () => import('../views/LoginView.vue'),
      meta: { public: true } },
    { path: '/home', name: 'home', component: HomeView },
  ],
})

router.beforeEach((to) => {
  const userStore = useUserStore()
  if (!to.meta.public && !userStore.isLoggedIn) return '/login'
  if (to.path === '/login' && userStore.isLoggedIn) return '/home'
})
```

## 注意事项

守卫里用 store 前确保 Pinia 已 app.use；userStore 需有 isLoggedIn 状态（可配合 persist 持久化）。
