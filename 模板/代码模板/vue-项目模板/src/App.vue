<script setup>
import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
  <header>
    <nav>
      <RouterLink to="/">首页</RouterLink>
      <RouterLink to="/about">关于</RouterLink>
    </nav>
  </header>
  <RouterView />
</template>

<style scoped>
nav {
  display: flex;
  gap: 16px;
  padding: 12px 0;
}
nav a {
  text-decoration: none;
}
nav a.router-link-active {
  font-weight: bold;
}
</style>
