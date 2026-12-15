import { defineStore } from 'pinia'

// 选项式写法（与 pinia_project3 一致）；组合式写法见知识库片段「Vue-Pinia-store」
export const useCounterStore = defineStore('counter', {
  state: () => ({
    count: 0
  }),
  getters: {
    doubleCount: (state) => state.count * 2
  },
  actions: {
    increment() {
      this.count++
    },
    decrement() {
      this.count--
    }
  },
  // 需要刷新不丢失时打开（已装 pinia-plugin-persistedstate）
  // persist: true
})
