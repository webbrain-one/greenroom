<div align="center">

<img src="icon-512.png" width="104" alt="greenroom">

# greenroom · 候场

**备齐整场面试，不只是答案。**

*给它你的简历和目标 JD —— greenroom 调研公司与面试官、把你的真实经历整理成可复用的经历卡、写出能直接念出口的逐字稿、跑一场拟真模拟面试、再把每一轮复盘喂给下一轮。全部活在你电脑上的一个 Markdown 文件夹里，零上传。*

[![License: MIT](https://img.shields.io/badge/License-MIT-111.svg)](LICENSE)
&nbsp;[![Release](https://img.shields.io/github/v/release/YunyueLi/greenroom?style=flat&color=111&label=Release)](https://github.com/YunyueLi/greenroom/releases)
&nbsp;[![Stars](https://img.shields.io/github/stars/YunyueLi/greenroom?style=flat&color=111&label=Stars)](https://github.com/YunyueLi/greenroom)
&nbsp;[![English](https://img.shields.io/badge/README-English-111.svg)](README.md)

### ▶ [**在线 demo**](https://yunyueli.github.io/greenroom/) —— 完整控制台在浏览器里跑，免安装

<sub>[落地页](https://yunyueli.github.io/greenroom/) · [怎么用](#怎么用) · [里面有什么](#里面有什么) · [工作原理](#工作原理) · [岗位百科](#岗位百科)</sub>

</div>

---

上面的 demo 在你浏览器里跑完整控制台，数据是一位虚构候选人 —— 点开简历时间轴、经历库、155 个岗位画像、一场模拟面试随便逛。零安装、零上传。要正式备战时，把它指向你自己的文件夹。

> 候场 —— 演员上台之前等待和准备的房间。上台之前，把每一句话备好、对好。

```
简历 + 目标 JD ─▶ 岗位调研   （公司 · 面试官 · 可能的考题）
              ─▶ 经历库     （你的事实，一份底座，按岗位换角度）
              ─▶ 行业通识   ─▶ 逐字稿（按口语标准写，能直接念出口）
              ─▶ 模拟面试   （用真实调研搭的面试官人格 + 教练报告）
              ─▶ 复盘       ─▶ 喂给下一轮
```

## 怎么用

| | **看 demo** | **配合 Claude 备战** | **控制台 + 你的数据** |
| --- | --- | --- | --- |
| **适合** | 先看看是什么 | 生成全套材料 | 读 + 用自己的文件夹跑 |
| **配置** | 打开就行 | 装上 skills | 下载单文件 / 跑 `serve.py` |
| **要 key 吗** | 不要 | 用你的 Claude | 仅实时助手/模拟面试要（自带 key） |
| **数据在哪** | 虚构示例 | 你的电脑 | 你的电脑 |
| **入口** | **[打开 demo ▶](https://yunyueli.github.io/greenroom/)** | [↓ 安装](#安装) | [↓ 跑控制台](#跑控制台) |

> 第一次来？**[直接打开在线 demo](https://yunyueli.github.io/greenroom/)** —— 就是真产品跑在虚构数据上。README 剩下的部分是给你用自己的材料备战看的。

## 安装

```bash
# Claude Code —— 插件，版本化更新
/plugin marketplace add YunyueLi/greenroom
/plugin install greenroom@greenroom

# 或任何支持 skills 的 agent
npx skills add YunyueLi/greenroom
```

然后告诉 Claude：**「我要面试 Y 公司的 X 岗位，这是我的简历和 JD。」** `greenroom` skill 会把全流程跑完，把材料写进一个工作台文件夹。手动安装：把 `skills/*` 拷进 `~/.claude/skills/`。

## 跑控制台

控制台是单个零依赖的 HTML 文件。两种方式：

```bash
# 指向你的文件夹 —— 自动连上，免选目录
python3 serve.py ~/my-greenroom
```

或从 [最新 release 下载 `greenroom-console.html`](https://github.com/YunyueLi/greenroom/releases/latest)，打开后把工作台文件夹拖进去（或点示例按钮）。在工作台根目录的 `.env` 里写 `MODEL_API_KEY=sk-…` 即可解锁实时助手和模拟面试 —— 任意 OpenAI 兼容接口（DeepSeek / OpenAI / …），用 `MODEL_API_BASE` + `MODEL_NAME` 指定。纯阅读和浏览不需要 key。

## 里面有什么

- **全流程封装成 skills。** 七个可组合的 skill —— `job-intel`、`story-bank`、`industry-brief`、`interview-script`、`mock-interview`、`debrief`，加上入口 `greenroom` —— 每个能单独用，也能一句话串起来。
- **逐字稿，不是要点提纲。** 多数工具给你一份 bullet 列表或一眼 AI 腔的段落。greenroom 按口语标准写出能直接念的逐字稿，配一整套写作铁律（姿态、AI 腔禁令、临场可读的格式）。给它一段你的文字样本，它就按你的口吻调。中英文都覆盖。
- **155 个岗位的百科。** 职能 × 行业：15 个行业、155 个岗位画像 —— 产品、研发、算法·AI、数据、设计、运营、销售、投资，以及从电竞到芯片到法律的垂直行业。每个都有必考概念、真正会被问的题、内行视角（面试官到底在筛什么）、和三层追问链。在 [demo](https://yunyueli.github.io/greenroom/#/knowledge) 里逛。
- **本地优先的单文件控制台。** 总览、简历（排版 + 人生时间轴）、经历库、资料库、岗位百科、实时助手、模拟面试间 —— 一个 HTML 文件，零构建，中英双语。
- **模拟面试 + 实时助手。** 一个用真实调研扮演你面试官、并给你打分的教练；一个由同一份工作台喂数的临场提词器，带一个可以贴在摄像头下方的悬浮窗。自带 key，任意 OpenAI 兼容模型。
- **没有 Claude 也能生成。** 控制台的「添加岗位」页接受拖入的简历 + 粘贴的 JD，直接生成工作台文件（`serve.py /api/setup`）。
- **对投屏诚实。** 没有虚假的「隐身」宣传 —— macOS 15.4+ 起苹果替所有人废除了窗口反捕获，控制台直说这件事。唯一安全的临场提词是第二台设备。
- **数字都带出处。** 逐字稿里每个数字都附着它的来源，被追问「这个怎么算的」时当场答得出，也绝不编造。

## 工作原理

你的工作台是**一个 Markdown 文件夹** —— 简历、岗位文件、经历卡、逐字稿。控制台在浏览器里解析它；实时助手读同一批文件。今天的生成引擎是 **Claude skills**，但工作台契约是开放的 —— 换成 CLI 或托管 agent 实现同样成立。

| 层 | 是什么 |
| --- | --- |
| **工作台** | 一个 Markdown 文件夹 —— 唯一事实源（[契约](docs/workspace-spec.md)） |
| **Skills** | 七步流程；产出模板对齐契约 |
| **`serve.py`** | 零依赖参考后端 —— 服务文件夹、代理模型（`/api/answer` · `/api/mock` · `/api/setup`） |

全程本地优先。简历、薪资、离职原因，都不上传。本仓库只含方法、公共知识和一份虚构示例工作台。

## 岗位百科

一个公开、可浏览的知识库，建在 **职能 × 行业** 模型上 —— 任意组合都有内容，没有空格子。职能是基底（11 组两两互斥，每组按第一性产出定义）；行业是语境层，各配一份硬核导读（格局、面试必懂、这个行业的高频题、各职能在此行业有何不同）。它在仓库 `knowledge/` 下，也渲染在 [demo](https://yunyueli.github.io/greenroom/#/knowledge) 里 —— **欢迎贡献**，攒得越全，每个新用户的冷启动越快。见 [knowledge/README.md](knowledge/README.md)。

## 仓库结构

| 路径 | 是什么 | 状态 |
| --- | --- | --- |
| `skills/` | 七步备战流程（Claude skills） | ✅ |
| `app/greenroom.html` | 产品本体 —— 单文件、零依赖、双语控制台 | ✅ |
| `serve.py` | 参考后端（Python 标准库）：服务文件夹 + 模型代理 + 工作台生成 | ✅ |
| `knowledge/` | 岗位百科 —— 155 画像 × 15 行业（职能 × 行业） | ✅ |
| `index.html` | 落地页（GitHub Pages） | ✅ |
| `examples/demo-workspace/` | 一位虚构候选人，用于 demo 和冷启动验证 | ✅ |
| `docs/` | [工作台契约](docs/workspace-spec.md) · [实时提词协议](docs/realtime-bridge.md) | ✅ |
| `tools/` | 构建期嵌入脚本（示例 / 知识 / 像素头像） | ✅ |
| 桌面 app（Tauri） | 双击即用、系统音频直采、悬浮窗 | 🚧 路线图 |

## 设计语言

暖纸底、纯墨色；粗衬线（Fraunces）+ 干净无衬线（Inter）+ 等宽（JetBrains Mono）；每个岗位一张像素风工卡头像（[DiceBear](https://www.dicebear.com/) Pixel Art，CC0，构建期预生成嵌入，运行时零网络请求）。控制台是视觉基线。

## License

[MIT](./LICENSE) © 2026 [厉云越](https://github.com/YunyueLi)
