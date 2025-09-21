# Edu LLM API — 无代码也能部署的小白指南

这是一个**可直接部署**的教育大模型 API 入门项目：
- 提供两个核心接口：`POST /v1/solve`（拍题/文本解题）与 `POST /v1/chat/completions`（教学对话）
- 内置**难度路由器**：easy/medium/hard 自动选择不同模型
- 默认 **DEMO_MODE=true**，没有 API Key 也能跑通（返回演示解析）

## 一、准备账号（不写代码也能做）
1. GitHub 账号（托管代码）
2. Render 或 Railway（免费云托管，其它平台也可）
3. （可选）OpenAI 或其他“OpenAI 兼容 API”供应商的 API Key

## 二、快速部署（以 Render 为例）
1. **下载本项目 ZIP**（你从聊天窗口的链接下载）并解压；或把它上传到你的 GitHub 私有仓库。
2. 打开 [render.com](https://render.com) 注册并登录。
3. New → **Web Service** → 连接你的 GitHub 仓库（选择本项目）。
4. 设置：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Environment**: Python 3.11
5. 环境变量（Environment → Add）：
   - `DEMO_MODE=true`（先这样就能跑通）
   - （可选，准备正式调用时）`PROVIDER_API_KEY=sk-xxx`、`PROVIDER_BASE_URL=https://api.openai.com/v1`
6. 点击 **Deploy**。几分钟后，Render 会给你一个网址：`https://xxxx.onrender.com`
7. 访问 `https://xxxx.onrender.com/docs`（Swagger 界面）就可以在线测试接口。

## 三、接口怎么用
### 1) 解题（/v1/solve）
请求体 JSON：
```json
{
  "text": "解方程：2x + 3 = 11",
  "difficulty": "easy"
}
```
返回会包含：`problem_id`、`solution.steps`、`pedagogy_view.socratic_questions` 等。
> 提示：传 `difficulty=easy|medium|hard` 会走不同模型。默认 DEMO 会返回演示内容。

### 2) 教学对话（/v1/chat/completions）
```json
{
  "messages": [
    {"role": "user", "content": "请用一步一步的方法讲解勾股定理"}
  ],
  "pedagogy": "step_by_step"
}
```

## 四、切换到真实模型
1. 把 Render 的 `DEMO_MODE` 改为 `false`
2. 新增/设置：
   - `PROVIDER_API_KEY=你的Key`
   - `PROVIDER_BASE_URL=https://api.openai.com/v1`（或你的供应商 Base URL）
3. 可配置难度路由对应的模型：
   - `MODEL_EASY=edu-fast-32k`
   - `MODEL_MEDIUM=edu-reasoning-8k`
   - `MODEL_HARD=edu-vision-8k`

## 五、下一步
- 前端（Web/Android/iOS）只需要对接这两个接口即可。
- 想要拍照题：前端把图片先传到对象存储，得到 `image_url`，再调用 `/v1/solve`。
- 想要分步评分、错题本、周报等：在此项目基础上继续扩展。

## 常见问题
- **我没有 Key 能不能用？** 可以，`DEMO_MODE=true` 下会返回演示答案，流程可打通。
- **怎么限制成本？** 难题才用贵模型，给每个账号设置每日/每月调用上限。
- **跨域问题？** 已开启 CORS 为 *，方便前端直接调用（正式环境建议按域名白名单收紧）。
