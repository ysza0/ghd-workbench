# Spring AI 聊天记忆（多轮上下文）

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

让模型记住同一会话的历史消息。

## 代码

```java
// 配置：记忆窗口 + Advisor（提炼自 spring-ai-chat-guohaodong 的 LLMConfig）
@Bean
public ChatMemory chatMemory(MongoChatMemoryRepository repo) {
    return MessageWindowChatMemory.builder()
            .chatMemoryRepository(repo)   // 不用 Mongo 时去掉这行即内存版
            .maxMessages(20)
            .build();
}

// ChatClient 上挂 Advisor
ChatClient.builder(chatModel)
        .defaultAdvisors(MessageChatMemoryAdvisor.builder(chatMemory).build())
        .build();

// 每次请求传会话 ID（前端新建对话时换一个）
chatClient.prompt().user(msg)
        .advisors(a -> a.param(ChatMemory.CONVERSATION_ID, convID))
        .call().content();
```

## 注意事项

Mongo 版需 pom 加 spring-ai-starter-model-chat-memory-repository-mongodb + spring-boot-starter-data-mongodb，并配 spring.mongodb.uri。
