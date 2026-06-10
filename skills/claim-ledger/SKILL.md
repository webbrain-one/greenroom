---
name: claim-ledger
description: Maintains a cross-round consistency ledger of everything the candidate claims — numbers, titles, timelines, namings, attributions — detects drift between resume, scripts and what was actually said in each round, and locks unified versions. Use when the user mentions 口径 / 对一下口径 / 我之前是怎么说的 / 这个数字上轮说的是多少 / consistency check, after any debrief, before any new script, or when materials show conflicting versions of the same fact. Do NOT use for fact-checking the outside world (company data, market sizes) — it governs only the candidate's own claims.
license: MIT
metadata:
  author: Yunyue Li
  version: "0.1.0"
---

# claim-ledger · 口径台账

面试是一个跨数月、跨多轮、跨多份材料的口供系统：简历、猎头沟通、HR 初筛、三轮业务面、背调，彼此都可能被交叉核对。雇主侧已经在用结构化工具比对候选人各轮说法；候选人侧几乎没人系统管理自己说过什么。台账解决的就是这件事——**每个事实只有一个对外版本，说过的话有账可查**。

立场说明：台账的目的是让候选人**不需要编**——数字有出处、说法跨轮一致，比临场发挥更敢被追问。它管理的是真话怎么说得稳，不为编造服务。

## 台账文件

工作台根目录 `claims.md`，全局唯一（跨岗位共用，范围列区分）。格式契约见 workspace spec，核心是红线区 + 台账表：

```markdown
## 红线

- 职级统一说 P6，任何场合不说 P7
- 离职原因统一口径：方向调整，点到为止

## 台账

| ID | 口径项 | 统一口径 | 出现过的版本 | 状态 | 范围 | 备注/出处 |
|----|--------|----------|--------------|------|------|-----------|
| C1 | 上家职级 | P6 | P6 / P7(对猎头) | ⚠️漂移 | 通用 | CV=P6，圈子小可核实 |
```

状态机：📝草拟 →（人工拍板）🔒锁定 →（真实面试说出）🗣已出口；任何阶段发现多版本 → ⚠️漂移，收敛后回到 🔒。

**已出口即绑定**：一个口径在真实面试里说出后，该岗位后续轮次必须沿用，加码和改口都是风险（面试官之间会对笔记）。确需收敛（比如说大了），在备注里写收敛计划：下轮主动修正的话术。

## 四个操作

### 1. 建账（init）

扫描工作台全部材料：`profile.md`、简历、`story-bank.md`、所有 `script.md`、所有 debrief。提取**口径项**，每项一行入账。重点抓五类：

- **数字**：业绩、规模、金额、百分比、排名
- **职级与头衔**：内部职级、对外 title、汇报线
- **时间线**：每段任职起止、空窗、重叠
- **命名**：项目/方法的叫法（同一套方法在不同材料里叫 A 和 B 也是漂移）
- **归因与角色**：哪件事说成主导、哪件说成参与

同一事实多版本 → 状态 ⚠️漂移，把所有版本写进「出现过的版本」列。

### 2. 对账（check）⭐ 最常用

输入任何草稿或材料（逐字稿、简历新版本、一段准备说的话），逐项与台账比对，输出对账报告：

| 严重度 | 情形 | 处理 |
|--------|------|------|
| 🔴 违红线 | 与红线区冲突 | 必须改，给出改法 |
| 🟠 漂移 | 与 🔒/🗣 口径数值或说法不一致 | 列出两个版本，建议改稿或（有充分理由时）走收敛流程 |
| 🟡 台账外 | 出现台账没有的新数字/新说法 | 问出处，入账为 📝草拟 |

逐字稿完稿前、每轮面试前，各跑一次对账。

### 3. 锁定（lock）

和用户逐条过 📝草拟 和 ⚠️漂移 项：选定统一版本、写明依据（哪份材料/哪个出处）、改状态 🔒。漂移项要额外确认：旧版本对谁说过（猎头？某轮面试官？），有没有需要主动修正的场合。

### 4. 红线导出（redlines）

从台账生成实时提词工具用的红线块：红线区全文 + 状态 🔒/🗣 且范围匹配当前岗位的行，压成一行一条的硬约束清单（格式见 `docs/realtime-bridge.md`）。这份清单注入实时工具的 system prompt，防止临场提词器自己编数字。

## 纪律

- 台账只录「候选人对外要说的话」，不录外部世界事实（公司估值、行业数据归 intel）。
- 每次 debrief 后必须跑一次：把新出口的口径回写（状态 🗣，范围标 `<slug>·R<n>`），与既有口径冲突的标 ⚠️ 并立刻提醒用户。
- 修改任何 🔒/🗣 行都要在备注里留痕（改前版本 + 改的原因 + 日期）。
