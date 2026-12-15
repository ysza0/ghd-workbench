# Spring AI 工具调用（Function Calling / @Tool）

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

让模型自己决定调用 Java 方法，如查天气、查订单（spring-tool-demo 场景）。

## 代码

```java
public class WeatherTools {
    @Tool(description = "查询指定城市的天气")
    public String getWeather(@ToolParam(description = "城市名") String city) {
        return city + " 晴，25°C";   // 实际项目里换成真实查询
    }
}

String answer = chatClient.prompt()
        .user("北京今天天气怎么样？")
        .tools(new WeatherTools())
        .call()
        .content();
```

## 注意事项

@Tool 注解在 org.springframework.ai.tool.annotation 包；小模型（如 qwen2.5:3b）工具调用稳定性一般，重要场景用百炼 qwen-plus（待验证）。
