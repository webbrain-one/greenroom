<div align="center">

# greenroom · 候场

**Prep the whole interview, not just answers.**

*Give it your résumé and a target JD — greenroom researches the company and your interviewers, mines your real experience into reusable cards, writes scripts you can actually say out loud, runs a realistic mock, and debriefs each round into the next. One Markdown folder on your machine; nothing uploaded.*

[![License: MIT](https://img.shields.io/badge/License-MIT-111.svg)](LICENSE)
&nbsp;[![Release](https://img.shields.io/github/v/release/YunyueLi/greenroom?style=flat&color=111&label=Release)](https://github.com/YunyueLi/greenroom/releases)
&nbsp;[![Stars](https://img.shields.io/github/stars/YunyueLi/greenroom?style=flat&color=111&label=Stars)](https://github.com/YunyueLi/greenroom)
&nbsp;[![中文](https://img.shields.io/badge/README-中文-111.svg)](README.zh-CN.md)

### ▶ [**Try the live demo**](https://yunyueli.github.io/greenroom/) — the full console in your browser, no install

<sub>[Landing](https://yunyueli.github.io/greenroom/) · [Use it](#which-way-is-for-you) · [What’s inside](#whats-inside) · [How it works](#how-it-works) · [Roles encyclopedia](#roles-encyclopedia)</sub>

</div>

---

The demo above runs the whole console in your browser on a fictional candidate — click around the résumé timeline, the experience bank, 155 role playbooks, a mock interview. Nothing to install, nothing uploaded. When you’re ready to prep for real, point it at your own folder.

> 候场 — the room where performers wait and prepare before going on stage. 上台之前，把每一句话备好、对好。

```
résumé + target JD ─▶ job intel        (company · interviewers · likely questions)
                   ─▶ experience bank  (your facts, one source of truth, angled per role)
                   ─▶ industry brief   ─▶ verbatim spoken scripts (written to be read aloud)
                   ─▶ mock interview   (a persona built from the research + a coach report)
                   ─▶ debrief          ─▶ feeds the next round
```

## Which way is for you?

| | **Try the demo** | **Prep with Claude** | **Console + your data** |
| --- | --- | --- | --- |
| **For** | See what it is | Generate the full prep | Read & run with your folder |
| **Setup** | Just open it | Install the skills | Download one file / run `serve.py` |
| **Needs a key?** | No | Your Claude | Only for live copilot / mock (BYOK) |
| **Your data** | Fictional demo | Your machine | Your machine |
| **Go** | **[Open the demo ▶](https://yunyueli.github.io/greenroom/)** | [↓ Install](#install) | [↓ Run the console](#run-the-console) |

> New here? **[Open the hosted demo](https://yunyueli.github.io/greenroom/)** — it’s the real product on fictional data. The rest of this README is for prepping with your own material.

## Install

```bash
# Claude Code — plugin, versioned updates
/plugin marketplace add YunyueLi/greenroom
/plugin install greenroom@greenroom

# or any agent that supports skills
npx skills add YunyueLi/greenroom
```

Then tell Claude: **“I’m interviewing for the X role at Y, here’s my résumé and the JD.”** The `greenroom` skill runs the pipeline end to end and writes everything into a workspace folder. Manual install: copy `skills/*` into `~/.claude/skills/`.

## Run the console

The console is a single zero-dependency HTML file. Two ways:

```bash
# point it at your folder — auto-connects, no folder picking
python3 serve.py ~/my-greenroom
```

Or **[download `greenroom-console.html`](https://github.com/YunyueLi/greenroom/releases/latest)** from the latest release, open it, and drag your workspace folder in (or press the demo button). Add `MODEL_API_KEY=sk-…` to a `.env` in your workspace to unlock the live copilot and mock interviews — any OpenAI-compatible provider (DeepSeek / OpenAI / …) via `MODEL_API_BASE` + `MODEL_NAME`. No key needed for reading and browsing.

## What’s inside

- **The whole pipeline as skills.** Eight composable skills — `job-intel`, `story-bank`, `industry-brief`, `interview-script`, `mock-interview`, `debrief`, plus the `greenroom` orchestrator and `claim-ledger` — each usable on its own or chained by one sentence.
- **Verbatim scripts, not outlines.** Most tools hand you a bullet list or an obviously AI-written paragraph. greenroom writes spoken-word scripts you can read aloud as-is, to a real style standard (stance, anti-AI-cliché rules, on-the-spot readable formatting). Give it a writing sample and it matches your voice. EN/中文 both covered.
- **A 155-role encyclopedia.** Function × industry: 155 role playbooks across 15 industries — product, engineering, algorithm·AI, data, design, ops, sales, finance, and verticals from esports to silicon to legal. Each one has must-know concepts, the questions actually asked, the insider “what they’re really screening for,” and a three-deep follow-up chain. Browse it in the [demo](https://yunyueli.github.io/greenroom/#/knowledge).
- **A local-first single-file console.** Overview, résumé (typeset + a life timeline), experience bank, reading library, roles encyclopedia, a live copilot, and a mock-interview room — one HTML file, no build, bilingual (中文 / English).
- **Mock interview + live copilot.** A coach that role-plays your interviewer from the real research and grades you; an in-round prompter fed by the same workspace, with a floating window that sits under your camera. BYOK, any OpenAI-compatible model.
- **No Claude? Generate it anyway.** The console’s “Add role” screen takes a dropped résumé + a pasted JD and generates the workspace files directly (`serve.py /api/setup`).
- **Honest about screen-share.** No fake “undetectable” claims — macOS 15.4+ killed window-hiding for everyone, and the console says so. The only safe in-room prompt is a second device.
- **A claim ledger, quietly in the background.** One canonical version of each number and date, so your résumé and your rounds don’t contradict each other. It lives in the footer; it just keeps things consistent.

## How it works

Your workspace is **one folder of Markdown** — résumé, job files, experience cards, scripts, claims. The console parses it in the browser; the live copilot reads the same files. The generation engine today is **Claude skills**, but the workspace contract is open — a CLI or a hosted agent implements it just the same.

| Layer | What |
| --- | --- |
| **Workspace** | A Markdown folder — the single source of truth ([spec](docs/workspace-spec.md)) |
| **Skills** | The eight-step pipeline; output templates that match the contract |
| **`serve.py`** | A zero-dependency reference backend — serves the folder, proxies the model (`/api/answer` · `/api/mock` · `/api/setup`) |

Everything is local-first. Résumé, salary, reasons for leaving — none of it is uploaded. The repo ships only the method, the public knowledge, and a fictional example workspace.

## Roles encyclopedia

A public, browsable knowledge base built on a **function × industry** model — any combination produces content, no empty cells. Functions are the base (11 mutually-exclusive groups, each defined by its primary deliverable); industries are a context layer with a hardcore brief (landscape, must-knows, the questions that industry asks, how each function differs there). It’s in the repo under `knowledge/` and rendered in the [demo](https://yunyueli.github.io/greenroom/#/knowledge) — **contributions welcome**, the fuller it gets the faster everyone’s cold start. See [knowledge/README.md](knowledge/README.md).

## Repo layout

| Path | What | Status |
| --- | --- | --- |
| `skills/` | The eight-step prep pipeline (Claude skills, open frontmatter) | ✅ |
| `app/greenroom.html` | The product — single-file, zero-dependency, bilingual console | ✅ |
| `serve.py` | Reference backend (Python stdlib): serve folder + model proxy + workspace generation | ✅ |
| `knowledge/` | Roles encyclopedia — 155 playbooks × 15 industries (function × industry) | ✅ |
| `index.html` | Landing page (GitHub Pages) | ✅ |
| `examples/demo-workspace/` | A fictional candidate, for the demo and cold-start verification | ✅ |
| `docs/` | [Workspace contract](docs/workspace-spec.md) · [live-copilot protocol](docs/realtime-bridge.md) | ✅ |
| `tools/` | Build-time embedders (demo / knowledge / pixel-art avatars) | ✅ |
| Desktop app (Tauri) | Double-click, system-audio capture, floating window | 🚧 roadmap |

## Design language

Warm paper, pure ink; a bold serif (Fraunces) + clean sans (Inter) + mono (JetBrains Mono); pixel-art ID-badge avatars for every role ([DiceBear](https://www.dicebear.com/) Pixel Art, CC0, baked in at build time, zero runtime requests). The console is the visual baseline.

## License

[MIT](./LICENSE) © 2026 [Yunyue Li](https://github.com/YunyueLi)
