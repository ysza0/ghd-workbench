package com.gcxy.app.controller;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.memory.ChatMemory;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import reactor.core.publisher.Flux;

/**
 * 聊天 Controller 模板：同步 call + 流式 stream 两种接口。
 */
@RestController
@RequestMapping("/api/chat")
public class ChatController {

    private final ChatClient chatClient;

    public ChatController(ChatClient chatClient) {
        this.chatClient = chatClient;
    }

    /** 同步聊天：等完整回答后一次返回 */
    @GetMapping
    public String chat(@RequestParam String convID, @RequestParam String msg) {
        return chatClient.prompt()
                .user(msg)
                .advisors(a -> a.param(ChatMemory.CONVERSATION_ID, convID))
                .call()
                .content();
    }

    /** 流式聊天：逐字返回，前端用 EventSource / fetch 流读取 */
    @GetMapping("/stream")
    public Flux<String> stream(@RequestParam String convID, @RequestParam String msg) {
        return chatClient.prompt()
                .user(msg)
                .advisors(a -> a.param(ChatMemory.CONVERSATION_ID, convID))
                .stream()
                .content();
    }
}
