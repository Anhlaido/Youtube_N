# 🚀 SESSION BOOT — Physics YouTube Pipeline v3.5
> **For AI:** Read this file FIRST. It contains ENOUGH context to answer 90% of normal requests WITHOUT loading any other files.
> Only load additional files when explicitly instructed in the "When to Load More Files" section below.
> **Updated:** 2026-06-02 | v3.5 (Stable)

---

## ⚡ QUICK STATUS (10-Second Read)

| Item | Status |
|---|---|
| **Completed Tasks** | 3/22 Physics 10 (`bai3_doluong_saiso` ✅ 98, `bai4_dodichchuyen_quangduong` ✅ 99, `bai5_tocdo_vantoc` ✅ 99) |
| **Next Task** | `bai7_dothi_dodichchuyen` — pending start |
| **Proposals** | 1 approved (`proposal_2026_05_20_1`) — `learning/proposals/` is empty |
| **Core File** | `config/agent_core.md` (read when writing scripts) |
| **System Version** | v3.5 — stable |

---

## 🗺️ PHYSICS 10 TASK MAP

| Task ID | Topic | Status | Score |
|---|---|---|---|
| `bai3_doluong_saiso` | Thực hành tính sai số trong phép đo. Ghi kết quả đo | ✅ Completed | 98 |
| `bai4_dodichchuyen_quangduong` | Độ dịch chuyển và quãng đường đi được | ✅ Completed | 99 |
| `bai5_tocdo_vantoc` | Tốc độ và vận tốc | ✅ Completed | 99 |
| `bai7_dothi_dodichchuyen` | Đồ thị độ dịch chuyển - thời gian | ⬜ Pending | — |
| `bai8+9_chuyendongbiendoi` | Gia tốc và chuyển động thẳng biến đổi đều | ⬜ Pending | — |
| `bai10_roitudo` | Sự rơi tự do | ⬜ Pending | — |
| `bai12_chuyendongnem` | Chuyển động ném | ⬜ Pending | — |
| `bai13_tonghop_phantich_luc` | Tổng hợp và phân tích lực | ⬜ Pending | — |
| `bai14_dinhluat_1newton` | Định luật I Newton | ⬜ Pending | — |
| `bai15_dinhluat_2newton` | Định luật II Newton | ⬜ Pending | — |
| `bai16_dinhluat_3newton` | Định luật III Newton | ⬜ Pending | — |
| `bai17_trongluc_luccang` | Trọng lực và lực căng dây | ⬜ Pending | — |
| `bai18_lucmasat` | Lực ma sát | ⬜ Pending | — |
| `bai19_luccan_lucnang` | Lực cản và lực nâng | ⬜ Pending | — |
| `bai21_moment_luc` | Moment lực và điều kiện cân bằng | ⬜ Pending | — |
| `bai23+24_nangluong_cong_congsuat` | Công và công suất | ⬜ Pending | — |
| `bai25_dongnang_thenang` | Động năng và thế năng | ⬜ Pending | — |
| `bai26_conang_baotoan_conang` | Cơ năng và bảo toàn cơ năng | ⬜ Pending | — |
| `bai28+29_dongluong_DL_baotoan_dongluong` | Động lượng và bảo toàn động lượng | ⬜ Pending | — |
| `bai31_chuyendongtron` | Động học của chuyển động tròn | ⬜ Pending | — |
| `bai32_luchuongtam` | Gia tốc hướng tâm và lực hướng tâm | ⬜ Pending | — |
| `bai34_apsuatchatlong` | Áp suất chất lỏng | ⬜ Pending | — |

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
  wiki.md               ← Channel orientation "Vật Lí và Cuộc sống"
  chuyen_de_nang_cao.md ← Deep-dive topics
  nang_luc.json         ← 3 core competency components of GDPT 2018
  textbook/lop10/       ← Grade 10 textbook (22 chapters/lessons, OCR'ed & complete)

tools/                  ← 🆕 Executable validation & pipeline tools
  validate.py           ← Real script validation (LaTeX, word count, terminology, structure)
  pipeline_checklist.md ← Step-by-step execution tracker (copy per task)

input/
  task_index.json       ← List of 22 tasks + statuses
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

### [2026-06-02] — Slide Generator Feature & Slide Compilation Completed
- **Work done:**
  - Implemented `.md` to `.pptx` slide compilation feature using LaTeX TikZ drawings and `python-pptx`.
  - Resolved Ghostscript ImageMagick dependency errors by migrating the PDF-to-PNG conversion layer to use `pymupdf` (`fitz`) with transparent alpha rendering at 300 DPI, rendering vector graphics without external executables.
  - Created `config/slide_rules.md` (defining color hex values, widescreen layout metrics, and TikZ standards) and updated `config/agent_core.md` pipeline.
  - Created `tools/slide_generator/SKILL.md` documenting the slides JSON schema.
  - Created `tools/compile_slides.py` compiler program.
  - Successfully generated slide specifications (`slides.json`) and compiled widescreen `.pptx` presentations for:
    - Lesson 3: `bai3_doluong_saiso` (BÀI 3: SAI SỐ TRONG PHÉP ĐO)
    - Lesson 4: `bai4_dodichchuyen_quangduong` (BÀI 4: ĐỘ DỊCH CHUYỂN VÀ QUÃNG ĐƯỜNG)
    - Lesson 5: `bai5_tocdo_vantoc` (BÀI 5: TỐC ĐỘ VÀ VẬN TỐC)
  - Verified all TikZ vector drawings (coordinate systems, error boxes, bullseyes, river crossing vector addition, grid movement) compile perfectly to crisp PNGs and place automatically in a clean, modern, sans-serif presentation layout.

### [2026-06-02] — bai5_tocdo_vantoc Completed
- **Work done:**
  - Finished the script `output/bai5_tocdo_vantoc/bai5_tocdo_vantoc.md` by writing the remaining Segment 5, Segment 6, Recap, CTA, and Production Notes.
  - Resolved terminology error regarding "vận tốc tức thời" by adapting to standard 2018 terms.
  - Shortened narration sentences to ensure 0 sentences exceed 25 words.
  - Checked word count at 4,414 words, passing the validation script successfully.
  - Created `visual_script.md`, `metadata.md`, and `review_report.md` for Lesson 5.

### [2026-06-02] — bai4_dodichchuyen_quangduong Completed
- **Work done:**
  - Finished the script `output/bai4_dodichchuyen_quangduong/bai4_dodichchuyen_quangduong.md` by drafting Segment 5 (summing displacements), Segment 6 (map practice and worked examples), Recap, CTA, and Production Notes.
  - Trimmed sentences to ensure 0 long sentences in spoken narration and a word count of 4,419 words (~29.5 min), passing the validator.
  - Strictly aligned the script contents with the textbook subfolder contents.
  - Generated `visual_script.md`, `metadata.md`, and `review_report.md` (QA score 99/100, PASS).
  - Re-structured the entire system to match the 22 textbook lessons, deleting old combined tasks and folders.

### [2026-06-02] — bai3_doluong_saiso Completed
- **Work done:**
  - Standardized the measurement and error lesson under `bai3_doluong_saiso`.
  - Renamed the output folder from `doluong_saiso` to `bai3_doluong_saiso` and updated internal file formats.
