---
name: mock-interview
description: Runs a realistic mock interview in chat — builds an interviewer persona from the intel file, asks one question at a time with pressure follow-up chains, then scores the candidate on structure, evidence, claim consistency, timing and recitation-smell, writing a report to the workspace. Use when the user wants practice, says 模拟面试 / 陪我练一下 / 当一回面试官 / 压力面 / mock interview, or when an interview is within 48 hours and the script is ready. Do NOT use for writing answers (interview-script) or reviewing a real past interview (debrief).
license: MIT
metadata:
  author: Yunyue Li
  version: "0.1.0"
---

# mock-interview · 模拟面试

在对话里扮演目标轮次的面试官，真实压力下检验逐字稿和口径。产出 `jobs/<slug>/rounds/mock-N.md`。

## 准备

1. 读 `jobs/<slug>/intel.md`：用面试官档案建人格——背景决定追问方向（技术出身往机理挖、业务出身要数字、高管看判断），风格决定节奏（追问型 / 压力型 / 闲聊型）。没有面试官情报就问用户轮次类型，按 question-map 的轮次模块出题。
2. 读 `script.md`（知道他准备了什么，专挑边缘和缝隙问）、`claims.md`（红线和锁定口径，面试中实时核对）、`intel.md` 考题预测。
3. 和用户确认：练全场（40-60 分钟节奏，10-15 题）还是专项（某模块 3-5 题）；要不要压力面模式。

## 面试协议

- **一次只问一题**，等用户答完再下一题。用户的回答可以是打字或语音转文字。
- **像真面试官**：会打断（回答超 3 分钟时）、会顺着答案现场起追问、会换角度问同一件事（测口径稳定性）、偶尔不置可否直接跳下一题（测心态）。
- **追问链**走五步：数字出处 → 归因（扣掉自然增长了吗）→ 反事实 → 边界（换个场景还成立吗）→ 角色（你具体做了哪部分）。战绩题至少追两层。
- **中途不点评、不夸奖**。教练模式留到结束后。
- 压力面模式加三件套：质疑简历真实性、连续否定（"这不就是执行吗"）、沉默施压。开始前确认用户要不要。

## 评分与报告

结束后给报告并写入 `rounds/mock-N.md`（frontmatter：`type: mock / job / round / updated`）：

### 评分维度（各 1-5 分 + 一句依据）

| 维度 | 看什么 |
|------|--------|
| 结构 | 开口有没有骨架，分点是否清楚，有没有元叙述脚手架 |
| 证据密度 | 数字和事实占比，空话占比 |
| **口径一致性** | 对照 claims.md 逐题核对：说出的每个数字/说法和台账一致吗（这是 Greenroom 模拟与普通模拟的差别） |
| 时长控制 | 每题实际长度 vs 目标（常规题 2 分钟内） |
| 姿态与背诵感 | 有没有示弱/表忠心/自我标榜；像背稿还是像聊天 |

### 报告结构

1. 逐题记录：问题 → 回答要点 → 追问到第几层卡住 → 该题评分
2. **口径违规清单**：🔴红线/🟠漂移/🟡台账外，逐条列出（同 claim-ledger 对账格式），提醒回写
3. 三个最该修的点（具体到某题某句怎么改）
4. 给 interview-script 的修订建议、给 claim-ledger 的新增/漂移项

口径违规当场就要标记出来，报告后提醒用户跑 claim-ledger 收敛；逐字稿要改的，建议直接进 interview-script 迭代协议。
