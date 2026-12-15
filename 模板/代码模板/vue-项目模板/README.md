# Vue 项目模板

提炼自用户现有项目（pinia_project3、wukong-router）的实际版本与写法：
Vue 3.5 + Vite 8 + Vue Router + Pinia（含 persistedstate 持久化插件）。

## 怎么用（复制改名）

1. 把整个 `vue-项目模板/` 文件夹复制到 `E:\web人机交互\vue\` 下，改成新项目名。
2. 改 `package.json` 的 `name`，`index.html` 的 `<title>`。
3. 在项目目录执行 `npm install`，然后 `npm run dev` 启动。
4. 联调后端时打开 `vite.config.js` 里注释的 proxy，把 `/api` 转发到 Spring Boot 的 8080 端口。

## 目录说明

- `src/main.js`：入口，已装 Pinia（带持久化插件）+ Router
- `src/router/index.js`：路由示例（首页直载、关于页懒加载；登录守卫写法见知识库片段）
- `src/stores/counter.js`：Pinia store 选项式示例
- `src/views/`：页面组件示例

## 注意

- 模板未在本机实际 `npm install` 验证（待验证）；版本与 pinia_project3 一致。
- axios 已列入依赖，请求封装写法见知识库片段「Vue-axios请求封装」。
