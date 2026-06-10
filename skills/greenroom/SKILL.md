---
name: greenroom
description: Interview preparation workbench entry point. Initializes a local Greenroom workspace and routes to the right prep step (job intel, story bank, verbatim script, claim ledger, mock interview, debrief). Use when the user says they have an interview coming up, wants to prepare for a job interview, mentions 面试准备 / 我要面试了 / 帮我准备面试 / 收到面试邀约 / 开始新一轮求职, or asks "where do I start" with interview prep — even if they don't name a specific document. Do NOT use for writing resumes from scratch, salary negotiation after offer, or live in-interview assistance.
license: MIT
metadata:
  author: Yunyue Li
  version: "0.1.0"
---

# Greenroom · 候场

Greenroom 把一次面试备战拆成六步闭环。这个 skill 是入口：识别用户处在哪一步，初始化工作台，把活路由给对应的专项 skill。

## 六步闭环

| # | 步骤 | 做什么 | 专项 skill | 产出文件 |
|---|------|--------|-----------|----------|
| 1 | 岗位情报 | JD 拆解、公司/面试官调研、考题预测 | job-intel | `jobs/<slug>/intel.md` |
| 2 | 弹药库 | 把真实经历挖成故事卡，按岗换包装 | story-bank | `story-bank.md` |
| 3 | 逐字稿 | 口语化、可朗读、防 AI 腔的答题稿 | interview-script | `jobs/<slug>/script.md` |
| 4 | 口径台账 | 统一每个数字和说法，检测漂移 | claim-ledger | `claims.md` |
| 5 | 模拟面试 | 按面试官人格压力追问 + 评分 | mock-interview | `jobs/<slug>/rounds/mock-N.md` |
| 6 | 面后复盘 | 复原问答、提取已出口口径回写台账 | debrief | `jobs/<slug>/rounds/rN-debrief.md` |

闭环的含义：第 6 步提取的「已出口口径」回写台账，约束下一轮的逐字稿和模拟，跨轮不自相矛盾。台账（第 4 步）贯穿所有步骤：逐字稿里的每个数字都要对得上账。

## 第一步：找到或创建工作台

工作台是一个本地文件夹，格式契约见仓库 `docs/workspace-spec.md`。判定顺序：

1. 当前目录或其子目录里找 `profile.md` + `jobs/`（或 frontmatter 带 `type: profile` 的文件）→ 找到即用，向用户确认一句。
2. 找不到 → 问用户工作台在哪；用户说没有 → 走初始化。

### 初始化流程

1. 问清两件事：工作台建在哪个路径；候选人简历（贴文本或给文件路径）。
2. 创建目录骨架：

```
<workspace>/
├── profile.md
├── story-bank.md
├── claims.md
└── jobs/
```

3. 从简历提取生成 `profile.md`（frontmatter `type: profile`）：履历线（时间倒序）、教育背景、关键数字。
4. **敏感事实采集**（口径台账的种子，这一步是 Greenroom 区别于普通面试准备的起点）。逐项问，用户可跳过：
   - 上家职级和薪资（对外怎么说、对内真实值）
   - 真实离职原因 vs 对外口径
   - 简历上每个数字的出处（哪份报表/哪次复盘）
   - 时间线上有没有需要统一说法的断档或重叠
5. 把采集结果写进 `claims.md`：红线区放绝不能说错的（职级、离职口径），台账区每行一个口径项，状态 📝草拟，提醒用户用 claim-ledger 逐条锁定。
6. 建议用户在工作台目录 `git init`，私有保存。**提醒：工作台含敏感数据，永远不要放进公开仓库。**

## 第二步：状态路由

读工作台现状，按缺什么推荐下一步。规则表：

| 工作台状态 | 下一步 |
|-----------|--------|
| 没有 `jobs/<slug>/job.md`（用户提到新岗位） | 建岗位目录 + job.md，然后跑 job-intel |
| 有 job.md、没 intel.md | job-intel |
| story-bank.md 为空或缺该岗位角度 | story-bank |
| 有情报和弹药、没 script.md | interview-script |
| 有 script.md、claims.md 里有 📝草拟 或 ⚠️漂移 | claim-ledger 对账锁定 |
| 稿子和台账齐了、面试在 48 小时内 | mock-interview |
| 用户说"刚面完" | debrief |

路由方式：直接说明该做哪步、调用对应 skill（插件安装下是 `/greenroom:job-intel` 等；standalone 安装下按 skill 名触发）。如果用户一句话里带了材料（贴了 JD、贴了面试回忆），别走流程问答，直接进对应步骤。

## 姿态约定（贯穿所有步骤）

- **诚实增强，而非作弊**。Greenroom 的立场：让用户把真实经历讲到最好，每个数字有出处、跨轮一致。生成内容时禁止编造用户没有的经历和数字，缺什么就问。
- 用户时间紧。能从工作台文件里读到的信息不要再问一遍。
- 中文用户默认全程中文交付。
