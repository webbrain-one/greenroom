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

**方式二：程序直读工作台（自建工具）**。伪代码：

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

## 实现建议（来自一个真实的自建提词器）

- **手动触发优于 VAD 自动触发**：外放场景下自动触发会把自己的声音也当成问题。
- **多轮历史**只保留最近 ~12 轮，system prompt 里的红线和逐字稿不变、靠 KV cache 摊薄成本。
- 逐字稿全文塞 system prompt 在 60 题量级是可行的；更大的库再考虑按题切块检索。
- 模型选低延迟档（首 token 时间优先于推理深度），提词场景要的是 2 秒内出起手句。

## 立场

提词器最大的实际风险是**当场说出一个你从没说过的数字**——面试官记了笔记，下一轮就是漂移事故。红线注入解决的就是这个。至于要不要在面试里用实时工具，自己判断；Greenroom 的主张始终是赛前把准备做透，临场工具只兜底、不代答。
