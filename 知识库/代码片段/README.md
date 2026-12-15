# 代码片段库索引

常用写法片段，每个片段含用途、代码、注意事项。提炼自用户现有项目（Spring AI 2.1 / Vue 3.5 技术栈）。

| 片段 | 用途 |
|---|---|
| [Spring AI 聊天调用（同步）](SpringAI-聊天调用.md) | 最基础的一问一答，ChatClient 同步 call。 |
| [Spring AI 流式输出（打字机效果）](SpringAI-流式输出.md) | 回答逐字返回，前端边收边显示。 |
| [Spring AI 聊天记忆（多轮上下文）](SpringAI-聊天记忆.md) | 让模型记住同一会话的历史消息。 |
| [Spring AI RAG 检索增强问答](SpringAI-RAG检索.md) | 先从向量库检索相关文档，再让模型基于文档回答（personal-rag-guohaodong 的做法）。 |
| [Spring AI 结构化输出（返回 Java 对象）](SpringAI-结构化输出.md) | 让模型按实体类字段输出，自动转成对象，如请假单、报告。 |
| [Spring AI 工具调用（Function Calling / @Tool）](SpringAI-工具调用.md) | 让模型自己决定调用 Java 方法，如查天气、查订单（spring-tool-demo 场景）。 |
| [Spring AI MCP 服务端](SpringAI-MCP服务端.md) | 把自己的工具暴露成 MCP Server，供其他 AI 客户端调用（springai-mcp-server 场景）。 |
| [Vue 组合式 API 基础](Vue-组合式API.md) | script setup + ref/reactive/computed/watch 的常用骨架。 |
| [Vue Pinia store（组合式写法）](Vue-Pinia-store.md) | 跨组件共享状态，组合式写法与选项式等价（pinia_project3 用的是选项式，两种都可）。 |
| [Vue Router 路由与登录守卫](Vue-Router守卫.md) | 未登录跳登录页、已登录不再显示登录页（提炼自 pinia_project3）。 |
| [Vue axios 请求封装](Vue-axios请求封装.md) | 统一 baseURL、拦截器加 token、统一错误处理（axios_demo / axios_project 场景）。 |
| [Vue 过渡动画（Transition）](Vue-过渡动画.md) | 元素进出场的淡入淡出 / 滑动效果（wukong 过渡与动画场景）。 |

新项目骨架见 [模板/代码模板](../../模板/代码模板/README.md)。

- 状态：已生成，标注「待验证」的片段复制使用前先对照现有项目核对
- 更新日期：2026-12-15
