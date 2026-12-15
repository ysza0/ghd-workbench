package com.gcxy.app.config;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.client.advisor.MessageChatMemoryAdvisor;
import org.springframework.ai.chat.memory.ChatMemory;
import org.springframework.ai.chat.memory.MessageWindowChatMemory;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/**
 * ChatClient 配置模板（提炼自 spring-ai-chat-guohaodong 的 LLMConfig 写法）。
 * 多场景时照此再加 @Bean，注入处用 @Qualifier("bean名") 区分。
 */
@Configuration
public class ChatClientConfig {

    /** 单个会话保留的消息条数（用户+助手各算一条） */
    private static final int MAX_MESSAGES = 20;

    /**
     * 对话记忆：默认内存版（重启丢失）。
     * 要持久化到 MongoDB：pom 启用 mongodb 相关依赖，
     * 构造参数换成 MongoChatMemoryRepository 并 .chatMemoryRepository(repo)。
     */
    @Bean
    public ChatMemory chatMemory() {
        return MessageWindowChatMemory.builder()
                .maxMessages(MAX_MESSAGES)
                .build();
    }

    @Bean
    public ChatClient chatClient(ChatClient.Builder builder, ChatMemory chatMemory) {
        return builder
                .defaultSystem("""
                        你是一位耐心、专业的助手，请用中文、有条理地回答。
                        主动结合前文，不要重复询问用户已经说过的信息。
                        """)
                .defaultAdvisors(MessageChatMemoryAdvisor.builder(chatMemory).build())
                .build();
    }
}
