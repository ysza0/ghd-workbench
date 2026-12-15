# Vue 过渡动画（Transition）

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

元素进出场的淡入淡出 / 滑动效果（wukong 过渡与动画场景）。

## 代码

```vue
<script setup>
import { ref } from 'vue'
const show = ref(true)
</script>

<template>
  <button @click="show = !show">切换</button>
  <Transition name="fade">
    <p v-if="show">悟空登场</p>
  </Transition>
</template>

<style scoped>
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.5s ease, transform 0.5s ease;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
  transform: translateY(10px);
}
</style>
```

## 注意事项

列表动画用 TransitionGroup 并给每项稳定 key；动画类名前缀与 name 对应。
