# 🚀 SESSION BOOT — Physics YouTube Pipeline v3.5
> **For AI:** Read this file FIRST. It contains ENOUGH context to answer 90% of normal requests WITHOUT loading any other files.
> Only load additional files when explicitly instructed in the "When to Load More Files" section below.
> **Updated:** 2026-05-24 | v3.5 (Stable)

---

## ⚡ QUICK STATUS (10-Second Read)

| Item | Status |
|---|---|
| **Completed Tasks** | 2/7 Physics 10 (`mo_ta_chuyen_dong` ✅ 95 pts, `chuyen_dong_bien_doi` ✅ 96 pts) |
| **Next Task** | `dong_luc_hoc` or `mo_dau` — awaiting instruction |
| **Proposals** | 1 approved (`proposal_2026_05_20_1`) — `learning/proposals/` is empty, ready for new entries |
| **Core File** | `config/agent_core.md` (read when writing scripts) |
| **System Version** | v3.5 — stable |

---

## 🗺️ PHYSICS 10 TASK MAP

| Task ID | Topic | Status | Score |
|---|---|---|---|
| `mo_dau` | Introduction to Physics | ⬜ Pending | — |
| `mo_ta_chuyen_dong` | Describing Motion | ✅ Completed | 95 |
| `chuyen_dong_bien_doi` | Uniformly Accelerated Motion (Acceleration, v-t graphs) | ✅ Completed | 96 |
| `dong_luc_hoc` | Dynamics (3 Newton's Laws + Force Classification, 28-35 min) | ⬜ Pending | — |
| `cong_nang_luong` | Work, Energy, Power | ⬜ Pending | — |
| `dong_luong` | Momentum (Conservation, Impulse, Collisions) | ⬜ Pending | — |
| `chuyen_dong_tron_bien_dang` | Circular Motion + Deformation of Solids | ⬜ Pending | — |

---

## 🤖 COMMANDS → ACTIONS (Quick Reference)

| User Command | AI Action | Required Additional Files |
|---|---|---|
| `"Run task <name>"` / `"Chạy task <tên>"` | Ask 3 interview questions (or skip if "do it yourself" / "tự làm") → run pipeline | `agent_core.md` + task JSON + `formulas.md` + `misconceptions.md` + curriculum |
| `"Write task <name> now"` / `"Viết luôn task <tên>"` | Skip interview + outline, write script directly | Same as above |
| `"Check system"` / `"Kiểm tra hệ thống"` | Report status from this file + `task_index.json` | `task_index.json` |
| `"Plan roadmap"` / `"Lên kế hoạch"` | Consult channel roadmap | `channel_roadmap.md` + `task_index.json` |
| `"Approve proposal"` / `"Duyệt proposal"` | List proposals waiting for approval | `learning/proposals/` |
| `"Activate Learner"` / `"Kích hoạt Learner"` | Analyze completed task, generate proposal | `learning_agent.md` + `review_report.md` |
| `"OCR book"` / `"OCR sách"` | Run OCR pipeline | `ocr_prompt.md` |

---

## 🧠 GOLDEN RULES (Always Apply)

```
✅ Script file:      output/<task_id>/<task_id>.md  (NOT script.md)
✅ Step 2.5:         ALWAYS present a 10-15 line outline BEFORE writing 4000 words
                     (unless user says "write directly" / "viết luôn")
✅ Learner:          NEVER modify configs directly — only create Proposals in learning/proposals/
✅ Video format:     25-30 minutes | 5-7 Segments | Ascending Value | Re-hook every 3-5 minutes
✅ Script Language:  The output video script narration MUST be written in Vietnamese
✅ Log:              After each task → log to logs/summary.md
✅ Deprecated:       agent.md, prompt.md, memories.md → deleted (previously archived)
```

---

## 🏗️ FILE ARCHITECTURE (Quick Reference)

```
config/
  agent_core.md       ← Read when writing scripts (Role, Pipeline, Format, Constraints, Tools)
  agent_test.md       ← Scoring Rubric (Tester reads)
  context_map.json    ← Lazy-loading map — TOKEN OPTIMIZATION
  drafting_protocol.md← Multi-turn 3-stage drafting rules (REQUIRED for script writing)
  learning_agent.md   ← Learner process (read only when needed)
  channel_roadmap.md  ← Channel strategy (read only when planning)
  interview.md        ← Pre-production interview questions (Step 0)
  example_script.md   ← Sample script for tone/voice/hook reference

knowledge/
  formulas.md           ← Standard formulas (Complete Phys 10) — REQUIRED
  misconceptions.md     ← Common student misconceptions (24 entries) — REQUIRED
  thuat_ngu.md          ← Terminology mapping for GDPT 2018 — REQUIRED
  real_world_examples.md ← Vietnamese real-world examples database
  thi_nghiem.md         ← Simple experiment database (home/school)
  pop_culture_vn.md     ← Pop culture references (2024-2026)
  vl10_curriculum.json  ← Learning outcomes for Grade 10
  vl11_curriculum.json  ← Learning outcomes for Grade 11
  vl12_curriculum.json  ← Learning outcomes for Grade 12
  wiki.md               ← Channel orientation "Vật lí vui"
  chuyen_de_nang_cao.md ← Deep-dive topics
  nang_luc.json         ← 3 core competency components of GDPT 2018
  textbook/lop10/       ← Grade 10 textbook (9 chapters, OCR'ed)
    ⚠️ Chapters III-VI  → MISSING — needs OCR

tools/                  ← 🆕 Executable validation & pipeline tools
  validate.py           ← Real script validation (LaTeX, word count, terminology, structure)
  pipeline_checklist.md ← Step-by-step execution tracker (copy per task)

input/
  task_index.json       ← List of 7 tasks + statuses
  tasks/<task_id>.json  ← Individual task details

output/<task_id>/
  <task_id>.md, visual_script.md, metadata.md,
  review_report.md, [creative_brief.md]
output/_golden/         ← 🆕 Golden test case baseline (placeholder until first ≥90 script)

learning/
  proposals/  ← Proposals pending review
  approved/   ← Approved + applied proposals
  rejected/   ← Rejected proposals
  history/    ← Long-term archive

logs/summary.md       ← Pipeline execution history
```

---

## 💬 CHAT MEMORY — Work Session Logs

> **Purpose:** Allows new AI sessions to grasp the current context instantly without asking again.
> **Rule:** Update this section at the end of each session BEFORE finishing.

### [2026-05-24] — v3.5 System Consistency Sync (Current)
- **Work done:**
  - Full system audit: unified version across all files to v3.5.
  - Fixed incorrect rename notes (files `thuat_ngu.md`, `thi_nghiem.md`, `chuyen_de_nang_cao.md` retain their Vietnamese names).
  - Added `drafting_protocol.md` to `context_map.json`.
  - Updated `project_config.json` knowledge section (added 5 missing files).
  - Unified Production Notes column format (5 cols) in `script_template.md`.
  - Expanded `wiki.md` to reflect full v3.5 system capabilities.

### [2026-05-24] — System Translation to English
- **Work done:**
  - Translated all core system files, configurations, indices, and knowledge base files into English to optimize token usage and AI understanding.
  - Retained Vietnamese for user-agent chat communication and the generated YouTube video script narration contents.
  - Note: Knowledge files (`thuat_ngu.md`, `thi_nghiem.md`, `chuyen_de_nang_cao.md`) kept their original Vietnamese filenames for consistency with all cross-references.

### [2026-05-20] — Knowledge Base Expansion
- **Work done:**
  - Gap analysis on language, physics content, and missing data.
  - Created `knowledge/thuat_ngu.md` — standard GDPT 2018 terminology.
  - Created `knowledge/real_world_examples.md` — Vietnamese real-world examples (50+ entries).
  - Created `knowledge/thi_nghiem.md` — Simple experiments with WOW factors.
  - Created `knowledge/pop_culture_vn.md` — Pop culture references for students.
  - Expanded `formulas.md` (free fall, friction, tension, moment rules) and `misconceptions.md` (v-t/x-t graphs + moment of force, now 24 entries).
  - Updated `context_map.json`: added `thuat_ngu.md` to required, and 3 new files to load-on-demand.

### [2026-05-05] — Task chuyen_dong_bien_doi
- Thumbnail: Removed HTML/JSON output, switched to English prompt for Nano Banana.
- Wiki: Created `knowledge/wiki.md` — channel guidelines.
- Task `chuyen_dong_bien_doi` completed: PASS, Score 96/100.

---

## 📌 WHEN TO LOAD MORE FILES?

| Situation | Files to Load | Files NOT to Load |
|---|---|---|
| Writing any script | `agent_core.md` + task JSON + `formulas.md` + `misconceptions.md` + `thuat_ngu.md` + relevant grade curriculum | `channel_roadmap.md`, `learning_agent.md`, `ocr_prompt.md`, `workflow.md` |
| Referencing style/hook | `example_script.md` | — |
| Planning channel roadmap | `channel_roadmap.md` + `task_index.json` | `learning_agent.md` |
| Learner analysis | `learning_agent.md` + `review_report.md` + script | `channel_roadmap.md` |
| Interviewing before writing | `interview.md` + task JSON | — |

> 💡 **Token Saving Principle:** Only load files when absolutely necessary. This file + `agent_core.md` is sufficient for 95% of script-writing work.
