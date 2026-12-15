# Spring AI RAG 检索增强问答

- 状态：已核对（提炼自用户现有项目）/ 部分待验证见注意事项
- 更新日期：2026-12-15

## 用途

先从向量库检索相关文档，再让模型基于文档回答（personal-rag-guohaodong 的做法）。

## 代码

```java
// 依赖：spring-ai-starter-vector-store-chroma + spring-ai-vector-store-advisor
// 文档入库：解析后切分写入向量库
vectorStore.add(documents);

// 问答：挂 QuestionAnswerAdvisor 自动检索并拼进提示词
String answer = chatClient.prompt()
        .user(question)
        .advisors(QuestionAnswerAdvisor.builder(vectorStore).build())
        .call()
        .content();
```

## 注意事项

向量化模型用 Ollama nomic-embed-text；Chroma 需先启动（personal-rag 有 1-start-chroma.bat）。Advisor 构造器签名随 Spring AI 版本变化，复制后按 IDE 提示调整（待验证）。
