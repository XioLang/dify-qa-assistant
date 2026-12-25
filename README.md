# Dify 资料问答 + 联网搜索助手

基于 Dify Chatflow 搭建的 AI 助手：优先根据上传的 Dify 官方文档回答；文档没有的信息，调用搜索工具获取；普通问题直接回答。


## 功能

- 知识库问答：根据 Dify 官方中文文档作答，并尽量标注来源
- 联网搜索：知识库没有的实时信息，通过搜索工具查询
- 普通对话：闲聊或无需检索的问题直接由模型回答
- 多轮对话：通过 API 保留 `conversation_id`

## 项目结构

    ├─ dify_client.py       # Python API 调用脚本
    ├─ requirements.txt
    ├─ .env.example         # 环境变量模板
    ├─ docs/workflow.png    # Dify 工作流截图
    └─ README.md

## 运行方法

1. 安装依赖：

       pip install -r requirements.txt

2. 复制 `.env.example` 为 `.env`，填入 Dify 应用的 API Key 和 Base URL。

3. 启动：

       python dify_client.py



## 后续计划

- 自己手写一个最小 RAG，对比 Dify 的检索效果
- 增加记忆和更多工具
- 使用 FastAPI 封装成后端服务