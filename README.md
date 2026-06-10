# greenroom · 候场

**An open-source interview preparation workbench.** Seven Claude skills covering the full prep loop — job intelligence, story bank, verbatim spoken scripts, a cross-round **claim ledger**, mock interviews, post-round debriefs — plus a local-first, single-file console to read everything. Your data lives in one Markdown folder on your machine; nothing is uploaded anywhere.

> The greenroom is where performers wait and prepare before going on stage. 候场：上台之前，把每一句话备好、对好。

**Why it exists.** An interview process is a months-long consistency game: your resume, the recruiter call, HR screening, three interviewer rounds and a background check all get cross-referenced — and employers already run tooling that compares what you said in round 1 against round 3. Candidates have nothing on their side. Greenroom's claim ledger makes every number, title, timeline and naming you use traceable to one canonical version, flags drift, and treats anything you actually said in a round as binding for the next. Not to help you lie — the opposite: **so you never need to improvise a number again.**

## Install

```bash
# Claude Code (plugin, versioned updates)
/plugin marketplace add YunyueLi/greenroom
/plugin install greenroom@greenroom

# or any agent that supports skills
npx skills add YunyueLi/greenroom
```

Manual: copy `skills/*` into `~/.claude/skills/`.

## Quick start

1. Tell Claude: **「我要面试了」** — the `greenroom` skill initializes a private workspace folder (profile, story bank, claim ledger, jobs).
2. Drop a JD in: `job-intel` builds the evidence-matched analysis, interviewer profile and question forecast.
3. `story-bank` → `interview-script` → `claim-ledger` → `mock-interview`, then after the real round: `debrief` writes what you said back into the ledger.
4. Open **`app/greenroom.html`** in a browser, drag your workspace folder in — scripts become quick-reference cards, the ledger becomes a drift-highlighted table. Press the demo button to see a complete fictional example first.

---

## 中文说明

### 这是什么

把一套在真实求职周期里磨出来的面试准备方法，封装成开源的 Claude skills + 一个本地优先的控制台。所有材料是你电脑上一个 Markdown 文件夹（工作台），skills 往里生成内容，控制台直接读取渲染，实时提词工具按同一契约取数。

### 六步闭环

| # | skill | 做什么 | 落到哪 |
|---|-------|--------|--------|
| 入口 | `greenroom` | 初始化工作台、采集敏感口径种子、按状态路由 | 工作台骨架 |
| 1 | `job-intel` | JD 逐条匹配证据、公司/面试官调研、猎头口径双轨核对、下轮考题预测 | `jobs/<slug>/intel.md` |
| 2 | `story-bank` | 真实经历挖成故事卡：事实底座一份、数字带出处、按岗换包装 | `story-bank.md` |
| 3 | `interview-script` | 口语化可朗读逐字稿：速查锚点 + 防 AI 腔铁律 + 台账约束 | `jobs/<slug>/script.md` |
| 4 | `claim-ledger` | 口径台账：建账 / 对账 / 锁定 / 红线导出，漂移标红 | `claims.md` |
| 5 | `mock-interview` | 按面试官人格模拟，追问链五层，评分含口径一致性 | `rounds/mock-N.md` |
| 6 | `debrief` | 面后复盘：问答复原、**已出口口径回写台账**、下轮剧透捕捉 | `rounds/rN-debrief.md` |

闭环闭在第 6 步：这一轮说出口的话，从此约束下一轮的稿子和模拟。

### 为什么核心是口径台账

面试里最伤的失分往往与能力无关：职级对猎头说高了半级、同一个数字两轮说了两个版本、项目命名前后漂移。这些事故的共性是**没有账**——材料散在简历、聊天记录和记忆里，没人替你比对。台账把五类口径（数字、职级与头衔、时间线、命名、归因与角色）逐项管理：📝草拟 → 🔒锁定 → 🗣已出口，多版本即 ⚠️漂移标红。逐字稿生成时强制对账，台账外的数字写不进稿子；模拟面试把「口径一致性」列为评分维度；红线还能导出给实时提词工具，防它临场编数字。

### 逐字稿和市面工具的差别

市面产品输出要点大纲或一眼 AI 腔的完整句。Greenroom 的逐字稿按「沉稳高管的口语」标准写：写出来就是说出来的样子，朗读不顺嘴就重写。配一整套写作铁律（`skills/interview-script/references/style-zh.md`）：姿态四禁（示弱 / 元叙述 / 表忠心 / 自我标榜）、AI 味句式零容忍、升华尾巴与犀利判断的分界、分点加粗序号的临场可读格式。英文面试有对应的 `style-en.md`。

### 控制台

`app/greenroom.html`，单文件零依赖，双击即开：

- **总览**：岗位卡 + 六步进度点 + 漂移警告
- **逐字稿**：题卡视图（题号 / 谁高频问标签 / 速查引语 / 折叠口径），左侧题目录随滚动高亮，**速查模式**一键只留背诵锚点
- **口径台账**：红线置顶、漂移行标红、一键复制红线
- **实时助手**：内置提词客户端——双引擎转写（本地 FunASR 优先 / Chrome Web Speech 回退）、静音自动触发、流式提词（起手句高亮 + ⚠️ 口径提醒）、追加快捷指令（短/展开/换/英文/怎么接/追问）、打字兜底；连接你自己的本地后端，协议两个接口（见 `docs/realtime-bridge.md`）
- **弹药库 / 轮次记录 / 方法论**，⌘K 全局搜索
- 数据载入三选一：内置虚构示例、拖文件夹进页面、Chromium 下直接选目录。全部解析在浏览器本地完成，无任何上传。

改了 `examples/demo-workspace/` 后跑 `python3 tools/embed-demo.py` 重新嵌入示例。

### 实时提词对接

控制台内置「实时助手」视图（上表），后端自带：实现 `GET /config` + `POST /api/answer` 两个接口的本地服务即可接入，工作台是它的受控上下文源——红线（硬约束）+ 逐字稿（取材库）注入 system prompt，临场提词器无权编造台账外的数字。不想自建后端也可以用每个岗位的「导出实时提词上下文」按钮把上下文包粘进任何提词工具。协议与组装契约见 `docs/realtime-bridge.md`。

### 立场与隐私

- **诚实增强**：所有 skills 禁止编造经历和数字，缺了就问你要。台账存在的意义是让你不需要编。
- **本地优先**：简历、薪资、离职原因是一个人最敏感的数据。工作台只是一个文件夹，建议 `git init` 私有管理；本仓库只含方法和虚构示例（`examples/demo-workspace/`，人物数字全部虚构）。

### 文档

- [工作台数据契约](docs/workspace-spec.md) — 目录结构、各文件格式、解析规则
- [实时提词对接](docs/realtime-bridge.md)
- 示例工作台：[examples/demo-workspace/](examples/demo-workspace/)

### Roadmap

- [x] 控制台内置实时提词客户端（双引擎转写 + 流式提词，v0.2.0）
- [ ] 控制台：逐字稿朗读计时器（按题目标时长练）
- [ ] 控制台：口径对账的纯前端辅助检查（扫描稿内数字 vs 台账）
- [ ] skill：offer 谈判与背调口径模块
- [ ] 实时提词参考后端开源 + Electron 隐身窗、系统音频直采

## License

MIT © 2026 [Yunyue Li](https://github.com/YunyueLi)
