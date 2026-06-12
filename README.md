# greenroom · 候场

**[▶ Live demo](https://yunyueli.github.io/greenroom/) — runs the full console in your browser on fictional data, nothing uploaded.**

**An open-source interview preparation workbench.** Give it your resume, a target company and the JD — eight Claude skills run the full pipeline: company and interviewer research, an experience bank mined from what you actually did, verbatim spoken scripts, industry reference reading, mock interviews and post-round debriefs. A quiet claim ledger keeps every number and statement consistent across rounds. Everything lives in one Markdown folder on your machine, read by a local-first single-file console; nothing is uploaded anywhere.

> The greenroom is where performers wait and prepare before going on stage. 候场：上台之前，把每一句话备好、对好。

**Why it exists.** An interview process is a months-long consistency game: your resume, the recruiter call, HR screening, several interviewer rounds and a background check all get cross-referenced — and employers already run tooling that compares what you said in round 1 against round 3. Greenroom prepares the whole package from real material, and keeps what you say traceable to one canonical version per fact. Not to help you lie — the opposite: **so you never need to improvise a number again.**

## Install

```bash
# Claude Code (plugin, versioned updates)
/plugin marketplace add YunyueLi/greenroom
/plugin install greenroom@greenroom

# or any agent that supports skills
npx skills add YunyueLi/greenroom
```

Manual: copy `skills/*` into `~/.claude/skills/`.

**Just want the console?** [Download `greenroom-console.html`](https://github.com/YunyueLi/greenroom/releases/latest) from the latest release — a single zero-dependency file. Open it, drag your workspace folder in (or press the demo button). No install, no build, nothing uploaded.

## Quick start

1. Tell Claude: **「我要面试了，这是我的简历，目标是 X 公司的 Y 岗位，JD 如下」** — the `greenroom` skill runs the pipeline end to end: workspace init → research → experience bank → industry brief → verbatim scripts. **No Claude?** Run `serve.py` with a `MODEL_API_KEY` and use the in-console「添加岗位 / Add role」screen instead: drop your resume, paste the JD — it generates the workspace files directly (skills still produce the deeper research/scripts).
2. Run **`python3 serve.py ~/my-greenroom`** — the console opens in your browser with the workspace auto-connected (no folder picking). Add `MODEL_API_KEY=sk-xxx` to a `.env` in the workspace to unlock the live copilot and mock interviews (any OpenAI-compatible API via `MODEL_API_BASE`/`MODEL_NAME`; jobs under `jobs/` become personas automatically). Or open `app/greenroom.html` directly and drag the folder in; press the demo button to see a complete fictional example.
3. Before the round: `mock-interview`. Within 24h after: `debrief` — what you said gets recorded and constrains the next round.
4. During the round (optional): the built-in live copilot view connects to a local backend you run, fed by the same workspace. A floating always-on-top prompt window (Document PiP) can sit right under your camera.

The console UI is bilingual (中文 / English, toggle in the top bar).

---

## 中文说明

### 这是什么

把一套在真实求职周期里磨出来的面试准备方法开源：给出简历、目标公司、岗位 JD 和表达风格偏好，生成全套备战材料；材料全部是你电脑上一个 Markdown 文件夹（工作台），控制台直接读取渲染，实时提词后端按同一契约取数。当前的生成引擎是 Claude skills；工作台契约是开放的，换成 CLI 或托管 agent 实现同样成立。

### 全流程

一句话触发（`greenroom` 入口 skill），或按步单独调用：

| 步 | skill | 做什么 | 落到哪 |
|----|-------|--------|--------|
| 0 | `greenroom` | 入口：初始化工作台、采集敏感事实、串全流程或单步路由 | 工作台骨架 |
| 1 | `job-intel` | 公司与面试官调研、JD 逐条对照经历、猎头口径核对、考题预测 | `jobs/<slug>/intel.md` |
| 2 | `story-bank` | 真实经历整理成经历卡：事实和数字一份、都标出处，讲法按岗位选 | `story-bank.md` |
| 3 | `industry-brief` | 行业与岗位通识：格局、岗位画像、高频概念、可引用观点 | `library/*.md` |
| 4 | `interview-script` | 口语化、可直接朗读的逐字稿，按用户风格偏好调整表达 | `jobs/<slug>/script.md` |
| 5 | `mock-interview` | 按面试官背景模拟，连续追问，评分含口径一致性 | `rounds/mock-N.md` |
| 6 | `debrief` | 面后复盘：复原问答、记录已说出的口径、回写工作台 | `rounds/rN-debrief.md` |

`claim-ledger`（口径记录）是贯穿全程的底层机制：每个数字写进稿子前先核对、每轮面试后回写。它在界面里权重很低（页脚入口），起作用的方式是默默约束生成——同一个事实，简历、三轮面试、背调听到的是同一个版本。

### 逐字稿和市面工具的差别

市面产品输出要点大纲，或一眼 AI 腔的完整句。Greenroom 的逐字稿按口语标准写：写出来就是说出来的样子，朗读不顺嘴就重写；用户给风格样本就按样本调。配一整套写作标准（`skills/interview-script/references/style-zh.md`）：姿态（不示弱、不元叙述、不表忠心）、AI 腔句式零容忍、分点加粗序号的临场可读格式。英文面试有对应的 `style-en.md`。

### 资料与岗位百科

- 工作台 `library/` 目录放参考阅读（行业通识、范本拆解、长文摘记），控制台「资料」页直接阅读；`industry-brief` 的产出落在这里。
- 仓库 `knowledge/` 维护按**行业 × 岗位 × 方向**组织的公共面试知识（高频题、通识、追问模式），`industry-brief` 优先引用它做底。这部分与个人数据无关，欢迎贡献——条目越全，新用户的冷启动越快。

### 控制台

`app/greenroom.html`，单文件零依赖，中英双语（顶栏切换）：

- **总览**：岗位卡 + 五步进度 + 准备状态
- **简历**：工作台 `resume.md` 的排版视图，可打印 / 存 PDF，可打开 PDF 原件
- **逐字稿**：题卡视图（题号 / 谁高频问 / 要点提纲 / 折叠口径），左侧题目录随滚动高亮，速查模式一键只看提纲
- **经历库**：左侧卡片索引随滚动高亮，告别从头翻到尾
- **资料**：左侧分组目录树 + 右侧阅读窗，文内目录、上一篇/下一篇
- **岗位百科**：随产品内置的行业 × 岗位公共条目，每岗一张像素头像工卡（岗位名作种子确定性生成，行业决定服装色与眼镜/帽子概率），点开即读
- **实时助手**：内置提词客户端——视口内布局（提词卡内部滚动，长答案不再把转写和操作条顶走）、双引擎转写（本地 FunASR 优先 / Chrome Web Speech 回退）、输入设备可选 + 电平实测（BlackHole 系统音频排障）、静音自动触发、流式提词、悬浮提词小窗（置顶，可拖到摄像头下方）、追加指令、打字兜底；连接你自己跑的本地后端
- **搜索**：⌘F / Ctrl+F 全局跳转（岗位、题目、资料、岗位百科、口径）
- 口径记录与方法论在页脚入口，需要时再看
- 数据载入：本地服务直连（`serve.py` 或自建后端，免选文件夹）→ 记住的目录句柄 → 拖文件夹 / 选目录 / 内置示例。全部解析在本机完成，无任何上传。
- **实时助手与模拟面试**：`serve.py` 即参考后端——工作台 `.env` 里写 `MODEL_API_KEY`（可选 `MODEL_API_BASE`/`MODEL_NAME`，任意 OpenAI 兼容接口）即解锁；`jobs/` 下的岗位自动成为可选 persona，红线、逐字稿、JD、面试官情报全部按契约实时读盘，零配置零硬编码。

改了 `examples/demo-workspace/` 跑 `python3 tools/embed-demo.py`，改了 `knowledge/` 跑 `python3 tools/embed-knowledge.py` 重新嵌入。

### 实时提词对接

面试中的提词后端从工作台取数：约束（claims 红线 + 锁定口径）+ 岗位调研（面试官信息与考题预测）+ 逐字稿全文，注入 system prompt——**给用户定制生成的全部岗位 context，就是实时助手的引用源头**，提词器无权使用工作台之外的数字。后端只需实现 `GET /config` + `POST /api/answer` 两个接口（见 `docs/realtime-bridge.md`）；不自建后端也可以用每个岗位的「导出实时提词上下文」按钮。

### 立场与隐私

- 所有 skills 禁止编造经历和数字，缺了就问。口径记录存在的意义是让你不需要编。
- 简历、薪资、离职原因是一个人最敏感的数据。工作台只是一个本地文件夹，建议 `git init` 私有管理；本仓库只含方法、公共知识与虚构示例（`examples/demo-workspace/`）。

### 文档

- [工作台数据契约](docs/workspace-spec.md) — 目录结构、各文件格式、解析规则
- [实时提词对接](docs/realtime-bridge.md) — 上下文组装与后端协议
- [岗位百科（公共知识库）](knowledge/README.md) — 行业 × 岗位条目与贡献规则
- 示例工作台：[examples/demo-workspace/](examples/demo-workspace/)

### Roadmap

- [x] 控制台内置实时提词客户端（v0.2.0）
- [x] 行业 × 岗位公共知识库底座 + industry-brief（v0.3.0）
- [x] 服务直连免选文件夹（serve.py + /workspace/bundle 契约）、简历视图、双语界面、知识库前端、悬浮提词小窗（v0.4.0）
- [x] 行业×岗位知识库 15 行业 89 岗（内行视角+追问链）、模拟面试视图（/api/mock 面试官人格+教练报告口径对账）、实时助手提词一屏化+误触发合并+垫场句（v0.6.0）
- [x] 岗位像素头像：DiceBear pixel-art（CC0），构建期预生成嵌入、每岗唯一、行业气质参数（v0.6.1）
- [x] 提词阅读锚定（开头钉第一行、内容只向下延展、字号不缩）、模拟面试语音作答（FunASR/Web Speech 双引擎）、全局宽度体系（--w-page/--w-read 两档）、footer 置底、投屏安全警示（v0.6.2）
- [ ] 转写说话人分离（diarization，FunASR cam++ 路线）——当前靠 BlackHole 物理通道分离（系统音频=只有面试官）
- [ ] **桌面 app（优先，Tauri，macOS 先行）**——价值在三件事：系统音频直采（ScreenCaptureKit 原生捕获，免 BlackHole 虚拟声卡配置）、常驻悬浮小窗（置顶、贴摄像头位置吸附、毛玻璃质感）、双击即用（直读工作台文件夹，免 Python）。投屏隐身不作卖点：macOS 15.4+ 起 `setContentProtected` / `NSWindow.sharingType` 对 ScreenCaptureKit 失效（苹果有意为之，无公开 API 可绕过，[tauri#14200](https://github.com/tauri-apps/tauri/issues/14200)），任何产品的「隐身窗口」在 Mac 共享整屏时都会被看见——控制台已内置诚实警示；100% 安全的提词方式是第二设备（手机/平板物理隔离）。Windows 的 `WDA_EXCLUDEFROMCAPTURE` 仍有效，作 best-effort 隐私保护
- [ ] **控制台 PWA 化 + 第二设备模式**——manifest + service worker 可安装；serve.py 加 `--lan` 监听参数，手机/平板在同一局域网直连当提词器（物理隔离，投屏绝对安全）
- [ ] knowledge/ 条目扩充：互联网增长、后端工程、咨询、金融等方向
- [x] 工作台生成的非 skills 实现：控制台「添加岗位」页 + serve.py /api/setup（拖简历+公司+岗位+JD → 直接生成 resume/profile/job/intel/骨架，不依赖 Claude，v0.9.0）
- [ ] 控制台：逐字稿朗读计时器；稿内数字与口径记录的前端对账
- [ ] skill：offer 谈判与背调口径模块
- [x] 实时提词 + 模拟面试参考后端并入 serve.py（persona 自动扫 jobs/、OpenAI 兼容任意模型、/api/answer + /api/mock，v0.8.0）

## License

MIT © 2026 [Yunyue Li](https://github.com/YunyueLi)

岗位百科头像使用 [DiceBear](https://www.dicebear.com/) 的 [Pixel Art 风格](https://www.dicebear.com/styles/pixel-art/)（画师 [Plastic Jam](https://www.figma.com/community/file/1198754108850888330)，[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)），由 `tools/embed-avatars.py` 构建期预生成嵌入，运行时零网络请求。
