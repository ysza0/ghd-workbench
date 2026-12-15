# Spring AI 结构化输出（返回 Java 对象）

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

让模型按实体类字段输出，自动转成对象，如请假单、报告。

## 代码

```java
public record LeaveForm(String studentId, String type, String startDate,
                        String endDate, int days, String reason) {}

LeaveForm form = chatClient.prompt()
        .user("请根据本会话聊过的内容生成请假单；没提到的字段填\"未提供\"，不要编造。")
        .advisors(a -> a.param(ChatMemory.CONVERSATION_ID, convID))
        .call()
        .entity(LeaveForm.class);
```

## 注意事项

必须用 call()，stream() 不支持结构化转换；提示词里明确「没提到填未提供、不要编造」防幻觉（用户项目实测写法）。
