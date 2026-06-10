---
name: debrief
description: Post-interview review that closes the loop — reconstructs the Q&A from transcript or memory, extracts every claim actually uttered and writes it back to the claim ledger as binding, captures interviewer intel and next-round forecasts. Use when the user says they just finished an interview, 刚面完 / 复盘一下 / 面试录音转文字给你 / 这轮被问了什么, or pastes an interview transcript or recollection. Do NOT use for practice sessions (mock-interview) or pre-interview research (job-intel).
license: MIT
metadata:
  author: Yunyue Li
  version: "0.1.0"
---

# debrief · 面后复盘

每轮真实面试后 24 小时内做一次（记忆衰减很快）。产出 `jobs/<slug>/rounds/rN-debrief.md`，并把「已出口口径」回写台账——这一步是六步闭环的闭合点：**这轮说过的话，从此约束下一轮**。

## 输入采集

最好的输入是录音转写。没有就引导回忆倾倒，按这个顺序问（一次 2-3 个问题，别审讯）：

1. 从进场开始按时间顺序过：第一个问题是什么？你怎么答的？
2. 每个问题：面试官当时的反应（追问了？点头？记笔记？换话题？）
3. 你**说出口的数字和说法**：职级、业绩数字、时间线、离职原因怎么说的——逐个确认（这是回账的原料，宁可多问一句）
4. 哪题卡壳了或答完自己不满意？
5. 面试官透露了什么：团队情况、岗位实情、下轮安排、他自己的背景
6. 反问环节你问了什么、对方答了什么

明确告诉用户：记不清的就说记不清，复原里会标「不确定」，比硬凑可靠。

## 产出 rN-debrief.md

frontmatter：`type: debrief / job: <slug> / round: N / updated: <date>`。五个部分：

### 1. 问答复原

按时间顺序，`**Q:**` / `**A:**`（A 记要点和关键原话）。不确定处标 `（不确定）`。面试官的反应用括号注在对应位置。

### 2. 已出口口径提取 ⭐ 闭环动作

从复原里抓出所有候选人说出口的口径项（数字/职级/时间线/命名/归因），逐条与 `claims.md` 比对后**直接回写台账**：

- 与台账一致 → 该行状态升为 🗣已出口，范围加 `<slug>·R<n>`
- 与台账冲突（说错了/说漂了/临场加码）→ 标 ⚠️漂移，把本轮版本记入「出现过的版本」，**当面提醒用户**：下轮是沿用新口径还是主动收敛，给出两种话术
- 台账没有的新口径 → 新增行，状态 🗣已出口（出口即绑定），问出处补备注

回写完成后在 debrief 里留一份摘要表（本轮出口口径 N 条：一致 X / 冲突 Y / 新增 Z）。

### 3. 面试官情报更新

观察到的风格（追问型？要数字型？）、在意什么（哪个话题追了三层）、他主动透露的信息（团队/方向/他的背景）。回写进 `intel.md` 的面试官档案。

### 4. 下轮预测与建议

- 本轮剧透的下轮信息：谁面、考什么（面试官经常顺嘴说"下一轮会让你聊聊 X"——这是最高价值情报）
- 本轮暴露的弱点 → 下轮大概率重点核查的点
- 给 interview-script 的修订清单：哪些题答得不顺要重写、下轮要新增什么题

### 5. 待办

按优先级列 3-5 条（核实什么、补什么材料、改什么稿、跟猎头确认什么）。

## 收尾

汇报：复原了几题、回写口径几条（冲突几条要用户拍板）、下轮预测、建议的下一步。有 ⚠️ 冲突时，主动建议跑 claim-ledger 锁定。
