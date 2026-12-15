# Spring AI 流式输出（打字机效果）

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

回答逐字返回，前端边收边显示。

## 代码

```java
@GetMapping("/stream")
public Flux<String> stream(@RequestParam String convID, @RequestParam String msg) {
    return chatClient.prompt()
            .user(msg)
            .advisors(a -> a.param(ChatMemory.CONVERSATION_ID, convID))
            .stream()
            .content();
}
```

## 注意事项

结构化输出不能用 stream，必须用 call().entity()；前端读取流见 axios 片段注意事项。
