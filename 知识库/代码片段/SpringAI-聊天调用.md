# Spring AI 聊天调用（同步）

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

最基础的一问一答，ChatClient 同步 call。

## 代码

```java
String answer = chatClient.prompt()
        .user("用一句话介绍 Spring AI")
        .call()
        .content();
```

## 注意事项

chatClient 的配置见模板 config/ChatClientConfig.java；多轮记忆需传 CONVERSATION_ID（见「SpringAI-聊天记忆」）。
