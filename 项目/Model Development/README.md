# Model Development（大模型开发项目群）

- 目标：集中承接大模型开发相关的课程实践与练习工程，为每个子工程提供可检索的定位、现状和入口，避免散落多套互相冲突的状态。
- 当前阶段及状态：已于 2026-12-15 迁入并完成建档与只读盘点；各代码工程原样保留，未改动代码、未重新编译或运行。
- 输入来源与版本：用户于 2026-12-15 放入当前目录；共 16 个子目录与 2 个压缩包快照；均非 Git 仓库，无提交历史。
- 本轮基准、可改范围与权限：仅新建本说明与工作台标准分层目录、登记项目索引；不移动或改名子工程，不修改其配置与源码，不安装依赖，不启动服务。
- 计划交付与验收标准：本 README 准确反映现状与子工程定位；项目索引登记成功；工作台自检通过。
- 本轮实际使用的能力或技能：无外部技能；使用 Python 标准库做只读盘点与文件检查。

## 子工程索引

| 目录 | 定位 | 现状证据 |
|---|---|---|
| ai-code-agent-guohaodong | 实践任务6：基于 Spring AI Agent Utils 的 AI 编码助手 | 自带 README 与验证清单：访问越权拦截、技能按需加载、会话压缩等已记录通过；Edit 落盘受 3B 小模型限制未完全通过；Gitee MCP 待配置令牌 |
| 实验6 | 任务6 原始任务书与前端页面 codeAssist.html | 仅原始资料；对应的已实现工程是 ai-code-agent-guohaodong |
| personal-rag-guohaodong | 实践任务5：基于 RAG 的个人知识库问答系统 | 自带 README，含接口、实测结果与 9 条与任务书的差异说明 |
| flight-booking-system | 航班信息管理系统（Spring Boot + MyBatis-Plus + Spring AI Function Call / MCP） | 源码、SQL 与《实践任务4-提交材料.docx》 |
| spring-ai-lab-guohaodong | 实践任务1：Spring AI 开发环境搭建 | 源码与《提交内容-249970611-郭镐东.md》 |
| spring-ai-router-guohaodong | 实践任务2：多平台多模型切换 | 源码、pom 与 start-app.bat，无独立说明文档 |
| spring-ai-travel-planner | 基于 ChatClient 与提示词模板的本地旅游规划师 | 源码、screenshot 目录与 app.log |
| spring-ai-chat-guohaodong | 对话练习（含 LeaveForm、PsychReport 实体） | 源码；另有一份同名 zip 快照 |
| spring-ai-client | ChatClient 基础调用练习 | 源码，无独立说明文档 |
| spring-tool-demo | 工具调用练习（时间服务） | 源码，无独立说明文档 |
| springai-RAG | RAG 基础练习（文档解析、文本切分） | 源码，无独立说明文档 |
| springai-chatmemory-mysql | 对话记忆 MySQL 持久化练习 | 源码，无独立说明文档 |
| springai-mcp-server | MCP 服务端练习（WeatherMcpTools） | 源码，无独立说明文档 |
| springai-session | Spring AI Session 会话练习 | 源码与 HELP.md，无独立说明文档 |
| springai-structed-output | 结构化输出练习（Book、请假单等实体） | 源码，无独立说明文档 |
| spring-demo | Spring Boot 最小示例 | 仅一个启动类；配置文件含疑似真实 API Key，见“未覆盖或待确认” |

两个压缩包 `personal-rag-guohaodong.zip`、`spring-ai-chat-guohaodong.zip` 是早期快照，与同名目录并存，不作为工作基准；如确认无用可另行清理，本轮不动。

## 目录约定

- 各代码子工程保留自己的 Maven 结构与自带的 `.idea`、`pom.xml`、`target` 等文件，不套用工作台的“原始资料/过程稿/交付成果”五层目录。
- 本目录顶层的 `原始资料/`、`过程稿/`、`交付成果/`、`项目文档/`、`验收记录/` 用于项目群层面的跨工程资料与交付；单个任务的交付仍放在对应子工程内。
- 子工程 README 中残留的 `E:\java\Model Development\...` 路径是迁移前写法；当前实际位置为 `E:\workbuddy\工作台1\项目\Model Development\...`，本轮未批量改写。

## 验收与证据

- 当前交付版本及相对路径：本文件 `项目/Model Development/README.md`。
- 复用的经验 → 本轮检查：[项目连续性与变更范围](../../知识库/方法卡/项目连续性与变更范围.md) → 保留原有工程与原文件名，只补建档；[证据与验收](../../知识库/方法卡/证据与验收.md) → 只写已查到的证据，未重新运行的一律标未覆盖。
- 实际检查方法、结果及证据位置：2026-12-15 只读列出 16 个子目录与 2 个压缩包，读取 pom.xml、自带 README、任务书开头并检查配置密钥；不保存密钥值。工作台自检 5 组全部通过，详见 [建档检查](验收记录/建档检查.md)。
- 未覆盖或待确认：各子工程未重新编译、运行或验证外部依赖（MySQL、MongoDB、Ollama、Chroma、MCP 等）；`spring-demo/src/main/resources/application.yaml` 含疑似真实 API Key，未写入任何文档，建议改为环境变量并轮换；`ai-code-agent-guohaodong` 依赖外部目录 `E:\projects\demo-app`；目录名是否改为中文待用户决定。
- 用户已确认的版本及范围：用户确认将本目录放入 `项目/` 下；未逐项确认各子工程成果或版本。

## 决策与下一步

- 2026-12-15：按“项目群”建档而非拆成 16 个独立工作台项目，避免重复模板与维护负担。
- 2026-12-15：保留英文目录名 `Model Development`；原因：多个子工程的 IDE 配置、MCP 配置和 README 引用了该路径，改名会引入无关断裂，是否中文命名另行确认。
- 2026-12-15：各子工程不纳入工作台链接扫描以外的自动改写，原始内容保持只读。
- 接手时先读本文件；待用户指明本轮要做的任务后，再进入对应子工程。若继续实验6，实现工程是 `ai-code-agent-guohaodong`，原始要求在 `实验6/`。
