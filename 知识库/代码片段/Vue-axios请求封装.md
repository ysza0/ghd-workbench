# Vue axios 请求封装

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

统一 baseURL、拦截器加 token、统一错误处理（axios_demo / axios_project 场景）。

## 代码

```js
import axios from 'axios'

const request = axios.create({
  baseURL: '/api',        // 开发环境靠 vite proxy 转发到 localhost:8080
  timeout: 10000
})

request.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

request.interceptors.response.use(
  res => res.data,
  err => {
    console.error('请求失败', err.response?.status, err.message)
    return Promise.reject(err)
  }
)

export default request

// 使用：const data = await request.get('/chat', { params: { convID: 1, msg: '你好' } })
```

## 注意事项

流式接口（Flux）不要用 axios，改用 fetch + ReadableStream 逐块读取；token 不要硬编码。
