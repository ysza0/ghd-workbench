# Vue Pinia store（组合式写法）

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

跨组件共享状态，组合式写法与选项式等价（pinia_project3 用的是选项式，两种都可）。

## 代码

```js
import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

export const useCounterStore = defineStore('counter', () => {
  const count = ref(0)
  const doubleCount = computed(() => count.value * 2)
  function increment() {
    count.value++
  }
  return { count, doubleCount, increment }
}, {
  // 刷新不丢失（需 pinia-plugin-persistedstate，main.js 已注册）
  persist: true
})

// 组件里使用
// const counter = useCounterStore()
// counter.increment()
```

## 注意事项

解构 store 会丢响应性，要用 storeToRefs；persist 只存可序列化数据。
