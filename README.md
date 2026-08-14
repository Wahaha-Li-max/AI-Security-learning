# 以下是我用ChatGPT跑的AI安全学习路线（希望三年内可以学完），欢迎大家批评指正。
你说得对。GitHub 仓库只解决了“保存代码、协作、版本管理”，不能解决：

- 输出与表达；
- 知识沉淀；
- 公开作品集；
- 技术影响力；
- 复盘能力；
- 求职时让别人理解你会什么。

所以完整路线必须有两条同步主线：

```
工程线：写代码 → 测试 → 部署 → 安全 → AI 系统
表达线：学习笔记 → 技术博客 → 项目文档 → 漏洞/复盘报告 → 公开作品集
```

从零开始时不要求你写高质量长文；先记录，再整理，再公开，再形成专业文章。

以下重新输出完整路线，并且每阶段仍严格只回答五件事。

------

# 阶段 0：电脑、资料检索、学习记录与公开表达起步


## 1. 学什么

- 文件、目录、软件安装；
- 浏览器搜索；
- 官方文档、GitHub、博客、论坛的区别；
- Markdown；
- 什么是学习笔记；
- 什么是技术博客；
- 什么信息不能公开；
- 如何记录报错和解决过程。

## 2. 用什么软件

- 浏览器；
- PyCharm；
- Git；
- Python；
- GitHub；
- 一个博客平台：
  - 知乎、掘金、CSDN、博客园任选一个；
- Codex。

## 3. 具体做什么

建立两套内容：

```
GitHub：
security-learning/
  notes/
  errors/
  labs/

博客平台：
《我的网络安全与 AI 安全学习记录》
```

GitHub 放代码、配置、实验记录。
博客放你理解后的公开文章。

不要公开：

- 密码；
- Token；
- `.env`；
- 个人隐私；
- 云账号信息；
- 未授权系统的信息；
- 他人的漏洞细节；
- 公司代码或数据。

## 4. 按照以下步骤逐步操作学习

1. 注册 GitHub。
2. 注册一个博客平台账号。
3. 安装 PyCharm、Git、Python。
4. 创建 GitHub 仓库 `security-learning`。
5. 创建 `daily-log.md`。
6. 每天写一条学习笔记。
7. 选择一篇笔记改写成博客。
8. 发布第一篇短文，题目可以是：
   - 《为什么我开始学习 AI 安全》；
   - 《GitHub、博客和本地笔记分别用来做什么》。
9. 文中只写你实际做过的事。
10. 把博客链接记录在 GitHub 的 README。

## 5. 什么情况下才进入下一阶段

你能完成：

- GitHub 上传 Markdown；
- 发布一篇 300–500 字博客；
- 说明 GitHub 和博客的区别；
- 知道哪些内容不能公开；
- 能记录完整报错。

------

# 阶段 1：Python、PyCharm 与基础学习笔记


## 1. 学什么

- Python 基础语法；
- 函数；
- 文件读写；
- JSON；
- 异常；
- 虚拟环境；
- 调试；
- 如何写“技术学习笔记”。

## 2. 用什么软件

- PyCharm；
- Python；
- Git/GitHub；
- 博客平台；
- Codex。

## 3. 具体做什么

完成三个脚本：

1. 密码强度检查器；
2. 文件哈希工具；
3. 日志 IP 统计工具。

同时发布三类内容：

- 学习笔记；
- 踩坑记录；
- 小项目说明。

## 4. 按照以下步骤逐步操作学习

1. 用 PyCharm 创建 Python 项目。
2. 创建虚拟环境。
3. 学变量、条件、循环。
4. 写密码强度检查器。
5. 学函数。
6. 学文件读写。
7. 写文件哈希工具。
8. 学字典、JSON、异常。
9. 写日志 IP 统计工具。
10. 用 PyCharm Debugger 调试错误。
11. 将代码提交 GitHub。
12. 在 README 写：
    - 项目用途；
    - 如何运行；
    - 示例输入；
    - 示例输出。
13. 写一篇博客：
    - 《用 Python 写第一个文件哈希工具》。
14. 博客内容包括：
    - 解决什么问题；
    - 遇到什么错误；
    - 关键代码解释；
    - 你学到什么；
    - GitHub 仓库链接。

## 5. 什么情况下才进入下一阶段

你能：

- 独立完成约 100 行 Python 脚本；
- 用 PyCharm 调试；
- 给代码写 README；
- 发布一篇包含代码链接、运行方法、踩坑记录的博客。

------

# 阶段 2：Git、GitHub、开源社区与项目文档

## 1. 学什么

- Commit；
- Branch；
- Diff；
- Pull Request；
- Issue；
- Release；
- README；
- 开源许可证基础；
- 如何阅读开源项目；
- 如何把学习结果写成项目文章。

## 2. 用什么软件

- PyCharm；
- Git；
- GitHub；
- 博客平台；
- Codex。

## 3. 具体做什么

将阶段 1 的脚本整理为一个开源学习仓库，并写第一篇“开源项目分析”文章。

## 4. 按照以下步骤逐步操作学习

1. 在 PyCharm 中初始化 Git。
2. 修改一个脚本。
3. 查看 Diff。
4. 创建功能分支。
5. Commit 并 Push。
6. 创建 Pull Request。
7. 在 PR 中写：
   - 改了什么；
   - 为什么改；
   - 怎么测试。
8. 合并 PR。
9. 找一个小型 Python 开源项目。
10. 阅读 README。
11. 成功运行项目。
12. 阅读一个关闭的 Issue。
13. 阅读对应修复 PR。
14. 写笔记：
    - Issue 是什么；
    - 修改了哪些文件；
    - 为什么这样修；
    - 测试如何验证。
15. 发布博客：

- 《我是如何阅读第一个 Python 开源项目的》。

## 5. 什么情况下才进入下一阶段

你能：

- 创建和审查 PR；
- 看懂 Diff；
- 找到开源项目的 Issue 和修复 PR；
- 写清楚一个项目如何安装、运行和测试；
- 发布一篇开源学习分析文章。

------

# 阶段 3：Linux、网络与实验复盘文章


## 1. 学什么

- Linux 文件、权限、用户；
- 进程、端口、日志；
- SSH；
- DNS；
- TCP；
- HTTP/HTTPS；
- Wireshark 基础；
- 如何写实验复盘。

## 2. 用什么软件

- WSL2；
- Ubuntu；
- PyCharm Terminal；
- Wireshark；
- GitHub；
- 博客平台；
- Codex。

## 3. 具体做什么

完成一个 Linux/Nginx 实验，并写一篇网络链路分析文章。

## 4. 按照以下步骤逐步操作学习

1. 安装 WSL2 和 Ubuntu。
2. 在 PyCharm Terminal 打开 Linux。
3. 学文件、目录、权限。
4. 创建普通用户。
5. 学习 `chmod`、`chown`。
6. 学习进程、端口、日志。
7. 安装 Nginx。
8. 启动 Nginx。
9. 用浏览器访问 Nginx。
10. 用 `curl` 请求 Nginx。
11. 查看 Nginx 访问日志。
12. 使用 `nslookup` 查询域名。
13. 用 Wireshark 抓 DNS/TCP 流量。
14. 将实验命令和截图放进 GitHub。
15. 写博客：
    - 《浏览器访问一个 HTTPS 网站时发生了什么》；
    - 或《从 Nginx 日志看一次 Web 请求》。

## 5. 什么情况下才进入下一阶段

你能：

- 找到 Linux 日志；
- 查端口和进程；
- 解释 DNS、TCP、HTTPS；
- 写一篇有图、有命令、有结论的实验复盘文章。

------

# 阶段 4：Web/API、数据库与项目开发日志


## 1. 学什么

- HTTP；
- REST API；
- FastAPI；
- SQL；
- PostgreSQL；
- 注册、登录；
- 密码哈希；
- 用户、角色、资源；
- 文档接口；
- 开发日志写作。

## 2. 用什么软件

- PyCharm；
- FastAPI；
- PostgreSQL；
- Postman 或 Insomnia；
- Git/GitHub；
- 博客平台；
- Codex。

## 3. 具体做什么

建立 `team-docs-api`：团队文档管理 API。

## 4. 按照以下步骤逐步操作学习

1. 创建 FastAPI 项目。
2. 实现 `/health`。
3. 用 Postman 测试。
4. 安装 PostgreSQL。
5. 用 PyCharm Database 工具连接数据库。
6. 创建用户表。
7. 创建文档表。
8. 实现注册。
9. 实现登录。
10. 实现密码哈希。
11. 实现创建文档。
12. 实现读取文档。
13. 实现“用户只能读自己的文档”。
14. 使用用户 A、B 测试权限。
15. 每完成一个功能创建 Git 分支和 PR。
16. 在 GitHub README 记录接口。
17. 写开发日志博客：
    - 《从零开发 FastAPI 团队文档 API：第一周》；
    - 《FastAPI + PostgreSQL 用户登录实践》。
18. 文章中必须写实际踩坑，例如数据库连接失败、JWT 配置错误等。

## 5. 什么情况下才进入下一阶段

你能：

- 独立运行 FastAPI；
- 连接 PostgreSQL；
- 实现登录；
- 实现资源权限；
- 在 GitHub 展示完整代码；
- 写一篇“项目开发过程”文章。

------

# 阶段 5：测试、安全编码与安全报告写作


## 1. 学什么

- pytest；
- 单元测试；
- API 测试；
- 正向与负向测试；
- 输入校验；
- SQL 注入；
- 越权；
- 密码安全；
- 审计日志；
- 威胁建模；
- 安全测试报告。

## 2. 用什么软件

- PyCharm；
- pytest；
- FastAPI；
- PostgreSQL；
- GitHub；
- 博客平台；
- Codex。

## 3. 具体做什么

为 `team-docs-api` 增加安全测试、修复漏洞，并写正式安全报告。

## 4. 按照以下步骤逐步操作学习

1. 配置 pytest。
2. 为健康检查写测试。
3. 为注册、登录写测试。
4. 为创建文档写测试。
5. 写“未登录访问失败”测试。
6. 写“用户 A 访问用户 B 文档失败”测试。
7. 故意移除授权检查。
8. 观察越权测试失败。
9. 修复授权逻辑。
10. 再次运行测试。
11. 检查输入校验。
12. 检查数据库查询。
13. 检查密码是否安全存储。
14. 增加审计日志。
15. 写威胁模型。
16. 写安全测试报告。
17. 发布博客：
    - 《我如何为 FastAPI 项目测试越权漏洞》。
18. 文章只讲自己的靶场项目，不写针对真实第三方系统的攻击内容。

## 5. 什么情况下才进入下一阶段

你能证明：

- 测试能发现越权；
- 修复后测试通过；
- 能写一份安全报告；
- 能把一次漏洞“发现—修复—验证”写成公开技术文章。

------

# 阶段 6：Codex 辅助开发、AI 审查与技术复盘


## 1. 学什么

- AI 任务拆分；
- 验收标准；
- Diff 审查；
- AI 幻觉；
- AI 代码风险；
- AI Review 局限；
- AI 辅助开发复盘写作。

## 2. 用什么软件

- PyCharm；
- Codex；
- Git/GitHub；
- pytest；
- 博客平台。

## 3. 具体做什么

让 Codex 辅助增加“邀请团队成员”功能，并写一篇人机协作复盘。

## 4. 按照以下步骤逐步操作学习

1. 创建 GitHub Issue。
2. 写清楚功能规则。
3. 手工写权限测试。
4. 创建 Git 分支。
5. 给 Codex 小范围任务。
6. 限制可修改文件。
7. 查看 Codex Diff。
8. 在 PyCharm 运行测试。
9. 使用 Debugger 检查权限。
10. 让 Codex Review 自己的代码。
11. 人工验证 Review。
12. 创建 PR。
13. 合并。
14. 写博客：
    - 《我如何用 Codex 辅助开发，同时避免 AI 写出越权代码》。
15. 文章写清楚：
    - AI 做了什么；
    - 人做了什么；
    - AI 出了什么错；
    - 如何发现；
    - 如何防止再次发生。

## 5. 什么情况下才进入下一阶段

你能够：

- 用 AI 完成小范围任务；
- 通过 Diff 和测试控制 AI；
- 说明 AI 不应负责什么；
- 写出一篇真实的人机协作复盘。

------

# 阶段 7：Docker、Compose 与可复现项目文档


## 1. 学什么

- Dockerfile；
- Image；
- Container；
- Volume；
- Port；
- 环境变量；
- Docker Compose；
- 容器日志；
- 容器网络；
- 项目复现文档。

## 2. 用什么软件

- Docker Desktop；
- Docker Compose；
- PyCharm Docker 功能；
- FastAPI；
- PostgreSQL；
- GitHub；
- 博客平台；
- Codex。

## 3. 具体做什么

将 API 和数据库打包为一套任何人都能本地启动的系统。

## 4. 按照以下步骤逐步操作学习

1. 安装 Docker Desktop。
2. 在 PyCharm 启用 Docker。
3. 写 Dockerfile。
4. 构建 API 镜像。
5. 运行 API 容器。
6. 使用环境变量连接数据库。
7. 写 `compose.yaml`。
8. 加入 PostgreSQL 服务。
9. 在 PyCharm 查看容器日志。
10. 使用 Compose 启动项目。
11. 在新目录重新克隆 GitHub 项目。
12. 只按 README 操作启动项目。
13. 记录中间出现的问题。
14. 发布博客：
    - 《把 FastAPI + PostgreSQL 项目 Docker 化》。
15. 在文章中提供：
    - 架构图；
    - 启动命令；
    - 常见报错；
    - GitHub 链接。

## 5. 什么情况下才进入下一阶段

陌生人按你的 README 可以完成：

- 克隆代码；
- 配置示例环境变量；
- 启动 Docker Compose；
- 访问 API；
- 运行测试。

------

# 阶段 8：CI/CD、扫描、云与 Terraform


## 1. 学什么

- GitHub Actions；
- 自动测试；
- Secret Scan；
- 依赖扫描；
- 静态扫描；
- 云基础；
- IAM；
- 云网络；
- Terraform；
- 云日志；
- 部署；
- 回滚；
- 部署架构文档。

## 2. 用什么软件

- GitHub Actions；
- GitHub Code Scanning；
- Dependabot；
- Terraform；
- 一家云平台；
- Docker；
- PyCharm；
- 博客平台；
- Codex。

## 3. 具体做什么

让 API 每次提交自动测试、扫描，并部署到云测试环境。

## 4. 按照以下步骤逐步操作学习

1. 创建 GitHub Actions。
2. 让 Push 自动运行 pytest。
3. 加入 Secret Scan。
4. 加入依赖扫描。
5. 开启 Dependabot。
6. 创建云测试账号。
7. 开启 MFA。
8. 学习 IAM。
9. 学习云网络。
10. 安装 Terraform。
11. 写第一个 Terraform 文件。
12. 运行 `terraform plan`。
13. 创建测试网络。
14. 创建私有数据库。
15. 部署 API。
16. 将密钥存入 Secret Manager。
17. 在 CI 中构建 Docker 镜像。
18. 将镜像部署到测试环境。
19. 演练错误部署。
20. 回滚。
21. 写架构图。
22. 发布博客：
    - 《从 GitHub Actions 到云测试环境：我的第一条 DevSecOps 流水线》。
23. 文章必须说明：
    - 代码如何流动；
    - 哪些扫描阻止合并；
    - 密钥如何保存；
    - 如何回滚。

## 5. 什么情况下才进入下一阶段

你能够：

- 让 PR 自动测试；
- 阻止 Secret 提交；
- 通过 Terraform 重建测试环境；
- 让数据库保持私有；
- 完成部署和回滚；
- 解释整条 CI/CD 链路。

------

# 阶段 9：Kubernetes、云原生安全与部署故障复盘


## 1. 学什么

- Pod；
- Deployment；
- Service；
- Ingress；
- Namespace；
- ConfigMap；
- Secret；
- RBAC；
- ServiceAccount；
- NetworkPolicy；
- 资源限制；
- Helm；
- 云原生故障排查。

## 2. 用什么软件

- kind 或 minikube；
- kubectl；
- Helm；
- Docker；
- Kubernetes；
- PyCharm；
- GitHub Actions；
- 博客平台；
- Codex。

## 3. 具体做什么

将 API 部署到 Kubernetes，并完成一次安全配置与故障排查。

## 4. 按照以下步骤逐步操作学习

1. 安装 kind/minikube。
2. 创建本地集群。
3. 学习 `kubectl get pods`。
4. 写 Deployment。
5. 写 Service。
6. 部署 API。
7. 查看日志。
8. 加入健康检查。
9. 加入资源限制。
10. 创建 Namespace。
11. 创建 ServiceAccount。
12. 限制 RBAC。
13. 写 NetworkPolicy。
14. 用 Git 保存 YAML。
15. 在 CI 扫描镜像和 YAML。
16. 故意写错配置。
17. 排查 Pod 启动失败。
18. 排查网络不通。
19. 排查权限拒绝。
20. 发布博客：
    - 《我如何排查 Kubernetes 中 API 无法访问的问题》。
21. 文章必须包含：
    - 问题；
    - 日志；
    - 假设；
    - 排查过程；
    - 根因；
    - 修复；
    - 如何避免再次发生。

## 5. 什么情况下才进入下一阶段

你能独立排查：

- Pod 不启动；
- 镜像拉取失败；
- Service 不通；
- RBAC 拒绝；
- NetworkPolicy 阻断。

------

# 阶段 10：LLM、RAG、Agent 与 AI 项目公开文档


## 1. 学什么

- 模型 API；
- Token；
- Prompt；
- Embedding；
- 向量数据库；
- 文档分块；
- RAG；
- metadata filter；
- LangChain 或 LlamaIndex；
- Tool Calling；
- Agent；
- 模型调用日志；
- AI 项目架构文档。

## 2. 用什么软件

- PyCharm；
- Jupyter；
- Python；
- FastAPI；
- PostgreSQL；
- 向量数据库；
- Docker；
- Kubernetes；
- GitHub；
- 博客平台；
- Codex。

## 3. 具体做什么

将团队文档 API 升级为权限 RAG 知识助手。

## 4. 按照以下步骤逐步操作学习

1. 调用模型 API。
2. 记录 Token 与成本。
3. 准备测试文档。
4. 对文档分块。
5. 生成 Embedding。
6. 建立向量数据库。
7. 写最小 RAG 接口。
8. 输出文档来源。
9. 将用户、团队、ACL 保留在 PostgreSQL。
10. 给向量 Chunk 加 `tenant_id` 和权限元数据。
11. 检索时按用户权限过滤。
12. 测试用户 A 不能读用户 B 文档。
13. 加入只读工具。
14. 学习 Agent Tool Calling。
15. 记录模型、检索、工具调用日志。
16. 容器化部署。
17. 写完整架构文档。
18. 发布博客系列：
    - 《从文档 API 到权限 RAG：第一部分，数据与权限设计》；
    - 《第二部分，向量检索与来源引用》；
    - 《第三部分，为什么模型不能自己决定权限》。

## 5. 什么情况下才进入下一阶段

你能回答：

- 回答来自哪些文档；
- 用户为什么有权访问；
- 使用什么模型与 Prompt；
- Agent 调用了什么工具；
- Token 和成本是多少；
- 系统如何部署和回滚。

------

# 阶段 11：AI 安全、评测、AI SecOps 与高级作品集


## 1. 学什么

- Prompt Injection；
- 间接 Prompt Injection；
- 敏感信息泄露；
- RAG 跨租户泄露；
- 恶意文档投毒；
- Agent 越权；
- MCP/工具供应链；
- AI 安全评测；
- AI Gateway；
- 多租户安全；
- AI 审计；
- SIEM；
- 事件响应；
- AI 风险治理；
- 高级技术报告写作。

## 2. 用什么软件

- PyCharm；
- Codex；
- GitHub；
- GitHub Actions；
- AI 评测工具：promptfoo、DeepEval、Giskard 选一个；
- FastAPI；
- PostgreSQL；
- Redis；
- OPA；
- OpenTelemetry；
- SIEM；
- Docker；
- Kubernetes；
- 云平台；
- 博客平台；
- 可选：个人技术站点。

## 3. 具体做什么

完成最终项目：企业 AI 安全平台模拟系统。

包括：

1. AI 安全测试库；
2. AI Gateway；
3. 多租户权限 RAG；
4. 可审批 Agent；
5. AI 审计日志；
6. AI 安全告警；
7. 事件响应手册；
8. AI 资产台账；
9. 风险登记册；
10. 公开作品集文章系列。

## 4. 按照以下步骤逐步操作学习

### AI 安全测试

1. 建立 `ai-evals/`。
2. 写 Prompt Injection 测试。
3. 写跨租户检索测试。
4. 写敏感信息泄露测试。
5. 写恶意文档测试。
6. 写 Agent 越权测试。
7. 写工具参数篡改测试。
8. 接入 AI 评测框架。
9. 接入 GitHub Actions。
10. 高风险失败时阻断 PR。

### AI Gateway

1. 用 FastAPI 写网关。
2. 应用不直接存模型 Key。
3. 网关从 Secret Manager 读取密钥。
4. 加用户、租户、应用 ID。
5. 加模型白名单。
6. 加限流。
7. 加 Token 预算。
8. 加成本告警。
9. 加审计日志。
10. 加紧急停用。

### 可审批 Agent

1. 实现只读工具。
2. 实现创建草稿工具。
3. 实现高风险工具。
4. 用 JSON Schema 校验参数。
5. 加用户权限检查。
6. Agent 只生成执行计划。
7. 人工审批。
8. 使用一次性短期令牌。
9. 工具服务二次验证。
10. 加审计和熔断。

### AI SecOps

1. 接入模型调用日志。
2. 接入 RAG 检索日志。
3. 接入 Agent 工具日志。
4. 接入 Kubernetes 日志。
5. 接入 CI/CD 发布日志。
6. 写 Token 异常规则。
7. 写成本异常规则。
8. 写跨租户检索规则。
9. 写 Prompt 被篡改规则。
10. 写模型版本异常规则。
11. 写工具越权规则。
12. 为每条规则写 Runbook。
13. 演练 API Key 泄露。
14. 演练文档投毒。
15. 演练 Agent 误操作。
16. 演练跨租户泄露。

### 作品集与博客

完成至少 8 篇高质量文章：

1. 《我的 AI 安全学习路线与项目总览》；
2. 《安全 RAG 的权限设计：模型为什么不能拥有权限》；
3. 《如何为 RAG 做跨租户安全测试》；
4. 《Prompt Injection：从攻击演示到工程防护》；
5. 《如何设计可审批的 Agent 工具调用》；
6. 《AI Gateway 如何实现限流、预算和审计》；
7. 《一次 AI API Key 泄露演练与复盘》；
8. 《企业 AI 安全平台架构设计》。

每篇文章必须包含：

- 问题背景；
- 架构图；
- 实际实现；
- 测试方法；
- 风险；
- 修复或控制；
- 局限性；
- GitHub 代码链接；
- 不公开任何密钥、隐私或攻击真实系统的内容。

## 5. 什么情况下才算完成最终阶段

你拥有一个别人可以验证的公开作品集：

```
GitHub
  ├─ API 项目
  ├─ Docker/Kubernetes 配置
  ├─ Terraform
  ├─ AI 安全测试
  ├─ 检测规则
  └─ 项目文档

博客/个人站点
  ├─ 学习记录
  ├─ 项目开发文章
  ├─ 安全报告
  ├─ 故障复盘
  ├─ AI 安全实践
  └─ 架构设计文章
```

并且你能独立完成：

```
开发 AI 应用
  → 使用 Codex 辅助编码
  → 人工审查 AI 代码
  → 自动化测试与安全扫描
  → 云/Kubernetes 部署
  → RAG/Agent 权限设计
  → AI 安全评测
  → 日志、检测与响应
  → 技术报告与公开作品集
```

GitHub 证明你“做得出来”；博客证明你“理解、总结、表达和复盘得出来”。两者结合，才是从零基础走向高级 AI 安全工程师时真正有说服力的成长轨迹。
