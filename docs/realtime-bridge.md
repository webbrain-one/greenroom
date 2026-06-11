# 实时提词工具对接（realtime bridge）

Greenroom 是赛前准备工具。如果你另外在用实时提词类工具（面试中转写对方语音、生成提示），工作台可以作为它的**受控上下文源**——重点是把口径红线注入进去，让提词器不替你编造。

## 上下文组装契约

实时工具的 system prompt 按这个顺序组装，红线在前（硬约束）、逐字稿在后（取材库）：

```
你是 <候选人名> 的实时答题提词器。他正在面：<公司 · 岗位>。

# 输出规则
1. 开口即答案，第一人称，用他的口吻
2. 第一行给 ≤25 字、能直接开口的起手句
3. 其余给要点，不写完整段落

# 反编造红线（来自 claims.md，逐条硬约束）
<红线区全文>
<状态为 🔒锁定 / 🗣已出口 且范围匹配当前岗位的台账行>
- 任何数字、职级、时间、项目细节，只能用下方逐字稿和红线里出现过的；没有就提示「这个数字稿里没有」

==================== 逐字稿知识库 ====================
<jobs/<slug>/script.md 全文>
==================== 知识库结束 ====================
```

## 两种取数方式

**方式一：控制台导出（零开发）**。打开 `app/greenroom.html` → 进入岗位 → 「导出实时提词上下文」。得到一份 `realtime-context-<slug>.md`，内容就是上面契约里红线 + 逐字稿两段，粘进任何提词工具的自定义 prompt / 知识库即可。

**方式二：HTTP 直读工作台（推荐自建工具用）**。后端实现 `GET /workspace/bundle` 与 `GET /workspace/file?path=`（契约见 `docs/workspace-spec.md`「工具取数约定」），控制台即可自动直连、免选文件夹；同一个 bundle 也够提词后端组装上下文。仓库自带的 `serve.py` 是参考实现。

**方式三：程序直读工作台文件（伪代码）**：

```python
from pathlib import Path

WS = Path("~/my-greenroom").expanduser()

def build_context(slug: str) -> str:
    claims = (WS / "claims.md").read_text(encoding="utf-8")
    script = (WS / "jobs" / slug / "script.md").read_text(encoding="utf-8")
    redlines = extract_redlines(claims, scope=slug)   # 红线区 + 🔒/🗣 且范围匹配的行
    return PROMPT_TEMPLATE.format(redlines=redlines, script=script)
```

岗位切换 = 换 slug 重读，不需要在工具里硬编码任何一套口径。红线解析规则见 `docs/workspace-spec.md` 的 claims.md 契约。

## 控制台内置实时助手与后端协议

`app/greenroom.html` 的「实时助手」视图是一个通用提词客户端：双引擎转写（本地 FunASR WebSocket 优先、回退 Chrome Web Speech）、手动/静音自动触发、流式渲染（【这么起】起手句高亮、加粗要点、⚠️ 口径行）、追加快捷指令、手动打字兜底。它连接一个本地后端（默认同源，其次 `http://127.0.0.1:8765`，可在界面里改）。

**仓库自带参考实现：`serve.py`**——挂载工作台并在 `.env` 配好 `MODEL_API_KEY` 即全功能（persona 自动扫 `jobs/` 目录，红线/逐字稿/JD/情报全部按 workspace-spec 契约实时读盘；`MODEL_API_BASE`/`MODEL_NAME` 支持任意 OpenAI 兼容接口）。自建后端实现以下三个接口即可：

```
GET /config
→ {"has_key": true, "model": "deepseek-v4-flash", "personas": {"<jobs 目录名>": "<公司 · 岗位>", ...}}

POST /api/answer        # body 为 JSON 字符串；客户端不带自定义 header（CORS 简单请求，免预检）
  {"question": "...", "persona": "<key>", "detail": "brief|detail", "history": [{role, content}, ...]}
→ 流式 text/plain（直接 write 模型增量文本）

POST /api/mock          # 模拟面试，两阶段
  {"stage": "interview", "persona": "<key>", "round": "hr|biz|director|cross|final",
   "style": "gentle|standard|tough", "lang": "zh|en", "minutes": 30, "history": [...]}
  # 面试官人格：system prompt 由 resume.md + jobs/<key>/job.md + intel.md 组装；
  # history 首条为 {"role":"user","content":"[开始面试]"}；面试官在结束时输出单独一行 [面试结束]
  {"stage": "report", "persona": "<key>", "history": [完整问答]}
  # 教练报告：对照 claims.md 做口径对账（只对账本场实际说出的数字，历史漂移单列）
→ 均为流式 text/plain

POST /api/setup         # 不依赖 Claude 的工作台生成（serve.py 参考实现）
  {"company": "...", "role": "...", "jd": "...", "notes": "?", "resume_text": "?",
   "resume_pdf_b64": "?", "replace_resume": false}
→ 流式 text/plain 按行：##STEP 进度 / ##OK {"slug","name"} / ##ERR 信息
  # 生成 resume.md+profile.md（契约格式）、jobs/<slug>/job.md+intel.md（模型知识首稿，
  # 建议后续用 job-intel skill 做带 web 检索的深度版）、claims/story-bank 骨架
```

后端责任：按本文上方契约从工作台组装 system prompt（红线 + 逐字稿），代理模型流式接口、藏 key。响应头带 `Access-Control-Allow-Origin: *`；建议同时实现 `OPTIONS`（204 + CORS 头）兼容带 JSON header 的客户端。转写若用本地 FunASR：WebSocket 端口 8766，客户端发 `start` 后推 16kHz 单声道 Int16 PCM，服务端回 `{"text": "增量文本"}`。

客户端侧（v0.4.0 起）：实时助手视图为视口内布局——提词卡内部滚动、流式自动跟随（用户上翻即暂停跟随），转写区与操作条固定不被顶走；「输入设备」可选（deviceId 透传 FunASR 采集链，回声消除/降噪/自动增益显式关闭，配合 BlackHole 一类环回设备），带电平实测按钮；「悬浮窗」用 Document Picture-in-Picture 把问题+提词镜像到一个置顶小窗（可拖到摄像头正下方，Chrome 116+）。

## 实现建议（来自一个真实的自建提词器）

- **手动触发优于 VAD 自动触发**：外放场景下自动触发会把自己的声音也当成问题。
- **多轮历史**只保留最近 ~12 轮，system prompt 里的红线和逐字稿不变、靠 KV cache 摊薄成本。
- 逐字稿全文塞 system prompt 在 60 题量级是可行的；更大的库再考虑按题切块检索。
- 模型选低延迟档（首 token 时间优先于推理深度），提词场景要的是 2 秒内出起手句。
- **思考模式必须显式关掉**：新一代模型（如 deepseek-v4-flash）普遍默认开 thinking，首字前静默推理 4-6 秒——提词等于废了。OpenAI 兼容接口加 `"thinking": {"type": "disabled"}`（实测 TTFT 从 ~5s 回到 <1s）。

## 立场

提词器最大的实际风险是**当场说出一个你从没说过的数字**——面试官记了笔记，下一轮就是漂移事故。红线注入解决的就是这个。至于要不要在面试里用实时工具，自己判断；Greenroom 的主张始终是赛前把准备做透，临场工具只兜底、不代答。
