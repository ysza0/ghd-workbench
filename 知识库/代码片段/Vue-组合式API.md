# Vue 组合式 API 基础

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

script setup + ref/reactive/computed/watch 的常用骨架。

## 代码

```vue
<script setup>
import { ref, reactive, computed, watch, onMounted } from 'vue'

const count = ref(0)
const user = reactive({ name: '郭镐东', age: 20 })
const double = computed(() => count.value * 2)

watch(count, (newVal, oldVal) => {
  console.log('count 变化', oldVal, '->', newVal)
})

onMounted(() => {
  console.log('组件挂载完成')
})
</script>

<template>
  <p>{{ user.name }}：{{ count }}（双倍 {{ double }}）</p>
  <button @click="count++">+1</button>
</template>
```

## 注意事项

ref 在 script 里要 .value，模板里不用；reactive 对象不要整体重新赋值。
