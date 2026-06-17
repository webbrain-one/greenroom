# Changelog

All notable changes to greenroom. Versions track `.claude-plugin/plugin.json`.

## v0.28.0 — 2026-06
**Brand identity: a real icon, favicons, an OG image and a PWA manifest.** greenroom gets its own mark — a backstage dressing-room door ajar with a warm glow and a gold star (the green room before you walk on stage), on the brand-green field.
- **Icon set:** `icon.svg` master (squircle) plus a full-bleed `brand/icon-square.svg`, rasterized to `favicon-32.png`, `apple-touch-icon.png` (180), and maskable `icon-192/512.png` — all reproducible via `brand/build-icons.sh` (headless Chrome, no extra deps).
- **Social + PWA:** a 1200×630 `og.png` (mark + wordmark + tagline) wired into the landing's Open Graph and Twitter card; `site.webmanifest` with maskable icons and theme color; favicon links and `theme-color` added to `index.html` `<head>`.
- **Console + README:** `app/greenroom.html` carries the mark as an inline data-URI favicon (resolves from any serve root); both README headers now show it.

## v0.27.0 — 2026-06
**Closed roles sink into a collapsed section instead of cluttering the overview.** Once a role's `status` is `closed`, it leaves the active grid and drops into a folded **Closed / 已关闭** area at the bottom of the overview — collapsed by default, with a count.
- **console (`app/greenroom.html`):** the overview partitions roles into active vs. closed. Active roles render in the grid as before; closed roles move into a native `<details>` disclosure below (zero-JS toggle, dimmed cards). The headline **Active roles / 在投岗位** stat — plus the script-question and round totals — now counts active roles only, matching its own label. Two new bilingual i18n keys (`sect_closed`, `ov_all_closed`) and an all-closed fallback line for the active grid.
- **demo:** the demo workspace gains a closed role (云梭智能) so the folded section is visible under `?demo`.

**Rounds are now a vertical timeline.** The Rounds tab moved from a flat list of cards to a dated timeline — each round sits on a rail node colored by kind (green Debrief / amber Prep / neutral Mock · Doc), with the date on the left and the card to the right.
- **console (`app/greenroom.html`):** rounds render as a `.rtimeline` — a left date column + a connecting rail with per-kind dots, and the expandable card beside it. Cards are collapsed by default (a tap-to-open disclosure with an animated caret); the date stays on one line down to mobile. Reuses the existing Debrief/Prep/Mock/Doc kinds and colors — no new strings.

## v0.26.0 — 2026-06
**The console no longer silently drops job files, and pre-round prep gets a first-class card.** The job view recognized only five file types (job / intel / script / debrief / mock); any other `.md` in a job folder — a pre-round battle-plan, a stray note — was parsed and then thrown away with no warning. Now nothing vanishes.
- **console (`app/greenroom.html`):** `buildWorkspace` keeps every unrecognized `.md` instead of discarding it. New `round-prep` type renders as a **Prep / 备战** card in Rounds (amber, distinct from the green Debrief card), sorted before that round's debrief and open by default when it's the latest; any other unknown type falls back to a neutral **Doc / 材料** card. Robust round-number parse (`R2` → 2). Two new bilingual i18n keys (`rk_prep`, `rk_doc`).
- **docs & examples:** `workspace-spec.md` documents the `round-prep` type and the no-silent-drop guarantee; the demo workspace gains a `round-prep` example so the Prep card shows under `?demo`.

## v0.25.0 — 2026-06
**Breaking — removed the claim-ledger skill and the cross-round "claims log" feature, product-wide.** Tracking whether your wording stays consistent across rounds was a premise that didn't earn its complexity: real interviewers don't diff your answers across rounds, and keeping a ledger pulled focus from the actual deliverable. greenroom now centers squarely on getting your whole interview kit ready — job intel, story bank, say-it-out-loud scripts, a 155-role encyclopedia, mock interviews with coaching, and live prompting.
- **skills:** deleted `claim-ledger`; the suite is now **7 skills** (greenroom orchestrator + job-intel / story-bank / interview-script / industry-brief / mock-interview / debrief). Stripped claim/ledger references from the remaining skills and both plugin manifests. The anti-fabrication rule — *numbers carry their source, never invent one* — stays; that's honesty, not ledger-keeping.
- **console (`app/greenroom.html`):** removed the Claims view, its route, parser, CSS, command-palette entries, the overview drift banner, the export-redlines path, and ~21 orphaned i18n keys. Landing copy and the realtime/mock blurbs no longer mention a ledger.
- **backend (`serve.py`):** dropped the `claims.md` injection, the ⚠️ redline reminder, and the coach's口径-reconciliation pass; mock coaching now scores four content dimensions (structure / evidence / role-fit / follow-up resilience). Kept *only use numbers that appear in the script*.
- **docs & examples:** `claims.md` removed from `workspace-spec.md` and the demo workspace; `realtime-bridge.md` no longer defines a claims/redline contract.

## v0.24.1 — 2026-06
- **Audio-source toggle moved into the control bar.** The Speaker / System pill now sits inline next to Trigger and Detail (short labels 外放 / 系统) instead of being tucked inside the audio panel — one row, three consistent switches. The panel keeps the device dropdown, status hint and BlackHole setup steps; picking System with no virtual device detected toasts and opens that panel (deferred past the click so the outside-click handler doesn't immediately re-close it).

## v0.24.0 — 2026-06
- **Live copilot settings are now segmented toggles instead of dropdowns.** Trigger (Manual / Auto) and Detail (Brief / Full) became inline segmented pills in the control bar — one tap to switch, no dropdown to open. Their values moved from the `<select>` DOM into `LV.mode` / `LV.detail` state.
- **New audio-source toggle: Speaker vs System audio.** A segmented pill at the top of the audio panel switches between picking the interviewer up through the microphone (zero setup, but catches your own voice) and routing system audio through a virtual device (cleanest). System mode auto-detects a loopback device (BlackHole / Loopback / VB-Audio / Stereo Mix / aggregate / …) and selects it; if none is found it shows the one-time BlackHole setup steps (now revealed only in system mode) or lets you pick manually. The device dropdown and the pill stay in sync, and on Web Speech a note reminds you it only uses the OS default input.

## v0.23.4 — 2026-06
- **Live copilot answer no longer snaps from raw text to formatted on completion.** While streaming it showed raw text (literal `**`, the `【这么起】` marker, blank-line gaps under `white-space:pre-wrap`); the moment generation finished it reflowed into compact formatted HTML — a jarring jump. The stream now renders progressively through the same `lvRenderAnswer` formatter, so bold, the highlighted lead and compact spacing appear as text arrives. `lvFmt` also renders an unclosed trailing `**…` as in-progress bold, so the actively-streaming label doesn't briefly flash literal asterisks.

## v0.23.3 — 2026-06
- **Live copilot's "let it hear only the interviewer" panel is now a centered modal.** It was a bottom-right popover capped at `62vh`, so the audio/BlackHole setup steps scrolled out of view. It now opens as a centered dialog over a dimmed backdrop (`88vh`, content fits without scrolling), closes on backdrop-click and Esc.
- **Fix: the panel's 收起 (Close) button did nothing.** The button carried the `lv-qk` class, so `lvInit`'s `$$('.lv-qk')` binding overwrote its inline `onclick` with the quick-action handler — clicking it fired "ask a question first" instead of closing. Given a dedicated class and handler; Esc now closes the modal without also clearing the prompter.

## v0.23.2 — 2026-06
- **Bug-hunt sweep across parsers, the live copilot, mock interview and the roles encyclopedia.**
  - *Markdown:* `inline()` no longer rewrites `**bold**` / links inside `` `code` `` spans (e.g. `` `npm i **pkg**` `` rendered correctly), via a single-pass alternation.
  - *Frontmatter:* `splitFrontmatter` now tolerates CRLF (Windows-authored files kept their frontmatter) and no longer mistakes a leading `---` thematic break for frontmatter — which had silently eaten the body up to the next `---` (data loss).
  - *Story bank sort:* `whenSortKey` no longer treats any string containing `今` (e.g. 如今/今后) as "present", and anchors the 4-digit-year match so `工号 20245` no longer reads as year 2024.
  - *Story bank parse:* a card whose heading is the file's last line (no trailing newline) no longer loses the last character of its title.
  - *Live copilot:* clearing (Esc / 清空) while an answer is still streaming no longer leaves `generating` stuck true — the prompter was bricked for the rest of the session. A merge clicked mid-stream no longer drops the merged question and corrupts the next-merge anchor.
  - *Mock interview:* the round timer no longer leaks when you navigate away mid-session (the clock now resumes on return); the FunASR socket is captured before nulling so its deferred `close()` actually runs; the grading report re-acquires its node each chunk so it still renders after navigating away and back.
  - *Roles encyclopedia:* four medical roles (CRA / MSL / RA / bioinformatics engineer) carried function-axis names retired in v0.14.0, so they dropped out of every function filter and showed a dead label — remapped to current axes. Function-chip counts now match the grid's empty-cell fallback, and that fallback now honors the selected segment filter.

## v0.23.1 — 2026-06
- **Fix: clicking a transcript question in the TOC bounced to the landing page.** The script (逐字稿) table-of-contents links were plain `<a href="#q-N">` anchors. Because the whole console is hash-routed, clicking one set `location.hash` to `#q-N`, which matches no route and fell through to the start view. The links now scroll via `jumpQ()` without touching the route hash (matching the library TOC's `jumpHeading` pattern); `.stoc a` gains `cursor:pointer` for the now href-less anchors.

## v0.23.0 — 2026-06
- **AI & product playbooks upgraded to the deeper scaffold.** All nine Algorithm·AI roles (LLM / CV / RecSys / Search / NLP / Speech / ML / Risk / AD-perception) are rewritten to the CWF + 6-probe mental models + 5-axis watershed + Bloom-tagged must-knows structure, and the eight remaining Product roles (functional / strategy / data / B2B / monetization / head-of-product / growth / globalization) are back-filled to the same scaffold with their 2026 numbers re-verified. Every role was produced by the deep-write → adversarial-calibration workflow (all atBar, sources attached); calibration caught real errors — DeepSeek-R1 date, GRPO model count, OneRec's fabricated watch-time metric, stale SaaS/eCPM/retention benchmarks.
- **New AI industry brief.** 人工智能 (AI) lands as its own industry, ordered first and separate from the Algorithm·AI *function* axis — covering the 2026 landscape (foundation-model oligopoly, infra layer, the burn-vs-revenue tension and circular financing), per-function differences, and five segments (foundation models / AI apps / AI Infra / AIGC / embodied AI). Function × AI composes like any other industry pairing.

## v0.22.0 — 2026-06
- **Deeper playbook scaffold.** Role entries gain a top-level **Core responsibilities** (CWF) block; mental models follow a 6-probe cognitive-task-analysis checklist (incl. the often-missed self-calibration probe); the watershed renders as a **5-axis table** (strong vs weak, decidable on the spot); must-knows carry **Bloom-level** tags (fail-line vs expert-line). A portrait's **core-tension** line is now optional — kept for design/product roles, dropped where it degrades into generic "speed vs quality". Parser/renderer/CSS/i18n updated, fully backward-compatible with existing entries.
- **ID-badge redesign.** The role detail's lanyard card is rebuilt to a real employee-badge layout (logo · photo · name · dept / function / ID · barcode); the long role description moved out of the card into the body.
- **First technical-role playbook.** Game Client Programmer lands under Internet as the golden sample for the game-programming family, produced by the deep-write → adversarial-calibration workflow (atBar, sources attached).
- **Plain-language labels.** Renamed abstract section labels to plain Chinese: 战例→经典案例, 悬案→行业争论, 分水岭→强弱分界, 追问链→追问方向 (心智模型 / 基准线 / 前沿 kept).

## v0.21.0 — 2026-06
- **Segment-level industry briefs.** An industry file can carry `## 细分导读：<segment>` sections (same fields as the industry brief). When that segment is selected, the console swaps the industry-brief card for a segment-specific one with its own reading page — shipping with a Game brief under Internet. Falls back to the industry brief when a segment has none.
- **Removed the in-page role search** added in v0.20.0: the top-right command palette (⌘F) already searches roles, so the dedicated box was redundant.

## v0.20.0 — 2026-06
- **In-page role search.** The roles encyclopedia gets a search box above the filter chips: it matches roles by name, English title, one-liner and insider vocabulary, plus industries by name and segment — scoped to the encyclopedia, with the global ⌘F palette kept separate. Only the result grid re-renders, so the box never loses focus.
- **World-class playbook format + first verticals.** Role entries adopt a two-tier "怎么想 / 怎么考" (how they think / how they test it) structure — mental models, benchmarks, canonical cases, two-sided open debates, and the watershed between strong and weak candidates — distilled to an insider bar (non-obvious, actionable, fact-checked). The nine product-management roles are rewritten to this bar, and the game-design family lands its first seven playbooks (systems / numerical / combat / level / gameplay / monetization / narrative designer), each adversarially calibrated against authoritative sources with a `来源` line.

## v0.19.1 — 2026-06
- **Reading freshness now fires on date-named files.** When a `library/` doc has no `updated:` frontmatter, the date is parsed from its filename (`…_2026.06.10.md`, `…-2026-06.md`; a 20xx year prefix is required so version strings like `V5.1` aren't mistaken for dates). Intel notes named by date light up their freshness pill and newest-first sort without needing frontmatter.

## v0.19.0 — 2026-06
- **Time on the card walls.** Story cards now carry an optional `**时间**：<org> · <span>` line that renders as a context anchor under the title (where & when, at a glance) and unlocks a **By time / By story** sort toggle — no second timeline, the resume view already owns that. Reading docs (`library/`) surface relative freshness from their `updated:` date ("3 days ago", flagged red past six months) and sort newest-first within each group; undated reference material is untouched. Contract documented in `docs/workspace-spec.md`; `story-bank` skill template updated.

## v0.18.0 — 2026-06
- **Automatic high-resolution company logos.** Add a job (or upload materials via `/api/setup`) and greenroom resolves a crisp official icon on its own — no manual URL hunting. The ladder: App Store official icon (512px, via the iTunes search API) → Clearbit → site `apple-touch-icon` → Google favicon → DuckDuckGo → letter monogram. App Store hits require **domain corroboration** (the developer's site domain or vendor name must match the job's domain) so a generic name like "Converge" can't pull in an unrelated app's icon. The console resolves client-side too (iTunes via JSONP, favicon guarded by a 32px minimum to reject Google's 404 globe placeholder), and `/api/setup` writes the resolved URL straight into `job.md`. New `/api/resolve-logo` endpoint in `serve.py`.

## v0.17.0 — 2026-06
- **Live demo + landing page.** A polished `index.html` deployed to GitHub Pages; the console auto-loads the embedded demo workspace via `?demo`, so visitors land straight in the full product on fictional data — nothing uploaded.

## v0.16.0 — 2026-06
- **Four more industries** filling the gaps surfaced by research: Energy & Environment (solar/wind, storage, carbon & ESG, power, environmental), Agriculture & Food, Travel & Hospitality, Legal Services. Plus clinical roles (clinician, nurse, clinical pharmacist) added to Healthcare. 15 industries, 155 role playbooks.

## v0.15.0 — 2026-06
- **Sports & Entertainment industry** (esports, sports, talent agency, live shows) with esports event ops, club manager, team analyst, caster, talent agent, show producer, sports marketing. Added Game Producer.

## v0.14.0 — 2026-06
- **Roles encyclopedia rebuilt to highest standard.** Function axis redefined into 11 mutually-exclusive groups, each with a primary-deliverable boundary rule (hover to see it): split AI·Data → Algorithm·AI + Data, split Consulting·HR·Legal → Strategy·Consulting + People·Legal·Admin. Role library 60 → 128 base+specialized; every industry's segments filled out.

## v0.13.0–v0.13.1 — 2026-06
- **Function × industry as a composition model (A×B).** Functions are base roles; industries are a context layer with hardcore briefs. Any combination produces content — no empty cells. Added Consumer Retail (incl. beauty). Lanyard badge clip fixed to actually thread through the card hole.

## v0.10.0–v0.12.0 — 2026-06
- Resume life timeline v2 (proportional bands + content cards + leader lines). Orthogonal function × industry filtering with live-linked counts. Live copilot role switcher as an anchored menu. Experience bank profile-card removed.

## v0.8.0–v0.9.2 — 2026-06
- `serve.py` upgraded to a full reference backend (`/api/answer` + `/api/mock` + `/config` + `/api/setup`); personas auto-discovered from `jobs/`. No-Claude "Add role" screen generates the workspace from a dropped resume + pasted JD. Job timelines.

## v0.6.0–v0.7.x — 2026-06
- Mock-interview view (interviewer persona + coach report with claim reconciliation). Roles encyclopedia with DiceBear pixel-art ID badges. Reading anchor for the live prompter; screen-share safety notice. Single-stage immersive mock setup.

## v0.1.0–v0.5.0 — 2026-06
- Initial release: 8 skills (the full prep pipeline) + the claim ledger mechanism + a single-file local-first console (overview, resume, experience bank, library, roles, live copilot) + the workspace data contract. Bilingual UI.
