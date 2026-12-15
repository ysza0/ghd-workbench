# Spring AI MCP 服务端

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

把自己的工具暴露成 MCP Server，供其他 AI 客户端调用（springai-mcp-server 场景）。

## 代码

```xml
<!-- pom 依赖 -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server</artifactId>
</dependency>
```

## 注意事项

工具方法用 @Tool 标注并注册为 Bean；传输方式（stdio / SSE）在 application.yml 的 spring.ai.mcp.server 下配置。具体配置键随版本变化，复制前对照 springai-mcp-server 项目现有配置（待验证）。
