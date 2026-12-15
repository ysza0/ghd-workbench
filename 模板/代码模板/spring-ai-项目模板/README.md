# Spring AI 项目模板

提炼自用户现有项目（spring-ai-chat-guohaodong、personal-rag-guohaodong）的实际版本与写法：
Spring Boot 4.2.0 + Spring AI 2.1.0 + Java 17，本地 Ollama 为主、阿里云百炼 OpenAI 兼容模式可选。

## 怎么用（复制改名）

1. 把整个 `spring-ai-项目模板/` 文件夹复制到 `E:\java\Model Development\` 下，改成新项目名。
2. 改 `pom.xml` 的 `artifactId`、`name`、`description`；按需取消注释可选依赖（百炼 / MongoDB 记忆 / RAG）。
3. 改包名：`src/main/java/com/gcxy/app/` 按新项目改文件夹，并同步改每个 .java 文件的 `package` 与启动类名。
4. 改 `application.yml`：`spring.application.name`、模型名；用百炼时先在系统环境变量里设 `DASHSCOPE_API_KEY`，**不要把 key 写进配置文件**。
5. 本地跑 Ollama 时先 `ollama serve` 并 `ollama pull qwen2.5:3b`。
6. IDEA 打开项目，运行启动类，浏览器访问 `http://localhost:8080/api/chat?convID=1&msg=你好` 验证。

## 目录说明

- `pom.xml`：依赖骨架，可选依赖已注释标注
- `src/main/resources/application.yml`：配置模板，密钥环境变量占位
- `config/ChatClientConfig.java`：ChatClient + 对话记忆配置（多场景多 Bean 写法见知识库片段）
- `controller/ChatController.java`：同步 + 流式聊天接口

## 注意

- 模板未在本机实际构建验证（待验证）；版本与用户现有项目一致，复制后先跑通最小接口再加功能。
- 结构化输出、RAG、工具调用等写法见 `知识库/代码片段/`。
