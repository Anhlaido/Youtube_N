# 📖 User Guide — Physics YouTube Content Factory v3.5

> Prepared for the channel producer (Kênh Vật Lí và Cuộc sống)

---

## ✅ Current System Status

| Component | Status | Notes |
|---|---|---|
| `knowledge/` | ✅ Ready | `formulas.md` (complete Phys 10), `misconceptions.md` (24 entries), `vl10/11/12_curriculum.json` |
| `config/` | ✅ v3.5 | `agent_core.md` (main config), `context_map.json` v3.5 (lazy loading), deprecated files removed |
| `input/tasks/` | ✅ 7 Phys 10 tasks | 2 completed, 5 pending |
| `analytics/` | ⏳ Awaiting data | Will activate after the first video launch on the channel |
| `learning/` | ✅ Active | 1 proposal approved, learner triggers configured |
| `output/` | ✅ 2 videos | `mo_ta_chuyen_dong/` (95 pts), `chuyen_dong_bien_doi/` (96 pts) |
| `logs/` | ✅ Active | `summary.md` — 2 completion logs |

### The 3 System Agents

| Agent | Role | Config File | v3.5 Permissions |
|---|---|---|---|
| 🎬 Creator | Writes the video script | `config/agent_core.md` | Read config, write outputs |
| 🔍 Tester | Quality assurance & validation | `config/agent_test.md` | Read config, score scripts |
| 🧠 Learner | Proposes improvements | `config/learning_agent.md` | ❌ CANNOT modify configs, only creates proposals |

---

## 🚀 How to Create a Script

### Step 1: Send the command
Send the following command in the chat:
```
Run task chuyen_dong_bien_doi
```
*(Or use Vietnamese: "Chạy task chuyen_dong_bien_doi")*

### Step 2: Answer the interview questions (Step 0)
The system will ask **3 mandatory questions**:
1. 🎯 Video goal (What should the student learn?)
2. 👤 Target audience (Beginner / Review / Exam prep?)
3. ⏱️ Target duration (Suggested: 25-30 minutes)

> 💡 Type **"tự làm"** or **"do it yourself"** to skip the interview and run directly from the task's default JSON.

### Step 3: Approve the Outline ⭐ (Step 2.5 — NEW in v3.2, enhanced in v3.5)
Before writing the full ~4000-word script, the AI will present a **10-15 line outline** for your review. This saves ~60% of tokens when direction adjustments are needed.

> 💡 Type **"viết luôn"** or **"write directly"** to skip the outline review step.

### Step 4: Automated 9-Step Pipeline
The system runs through these steps:

| Step | Name | Description |
|---|---|---|
| 0 | Interview | Pre-production interview → `creative_brief.md` |
| 1 | Grounding | Loads task details + curriculum + formulas + misconceptions + terminology |
| 2 | Research | Identifies trends, keywords, and viral examples |
| 2.5 | Outline Review ⭐ | Gets user approval on the script outline |
| 3 | Drafting | Writes the ~4000-word script (25-30 mins, 5-7 segments) |
| 4 | Testing | Evaluates quality (requires score $\ge 80\%$ to PASS) |
| 5 | Output | Packages output files into `output/<task_id>/` |
| 6 | Analytics | Updates YouTube performance metrics (if available) |
| 7 | Proposal | Learner agent creates system improvement proposals |

---

## 📂 Output Deliverables
You will receive the following files in `output/<task_id>/`:
```
output/dong_luc_hoc/
├── dong_luc_hoc.md        ← 25-30 min script in Vietnamese (name = task_id)
├── visual_script.md       ← Detailed scene-by-scene visual instructions (English)
├── metadata.md            ← Proposed title, 5 Title Variants, Keywords, Tags (English)
├── review_report.md       ← QA score and testing report (English)
└── creative_brief.md      ← Compiled brief from the interview step (English)
```

---


## 📋 The 7 Physics 10 Videos

| # | Task ID | Topic | Duration | Status |
|---|---|---|---|---|
| 1 | `mo_dau` | Introduction to Physics | 25-30 min | ◻ Pending |
| 2 | `mo_ta_chuyen_dong` | Describing Motion | 25-30 min | ✅ Completed (95 pts) |
| 3 | `chuyen_dong_bien_doi` | Uniformly Accelerated Motion | 25-30 min | ✅ Completed (96 pts) |
| 4 | `dong_luc_hoc` | Dynamics (Forces & Newton's Laws) | 28-35 min | ◻ Pending |
| 5 | `cong_nang_luong` | Work, Energy, Power | 25-30 min | ◻ Pending |
| 6 | `dong_luong` | Momentum | 25-30 min | ◻ Pending |
| 7 | `chuyen_dong_tron_bien_dang` | Circular Motion & Solid Deformation | 25-30 min | ◻ Pending |

---

## ⚙️ Advanced Customization

| What to Customize | Config File to Edit |
|---|---|
| Tone, style, and script format guidelines | `config/agent_core.md` → Voice & Personality / Output Format |
| Script quality scoring rules | `config/agent_test.md` → Scoring Rubric |
| Pre-production interview questions | `config/interview.md` |
| Long-term channel goals & plan | `config/channel_roadmap.md` |
| Sample tone, voice, and hook reference | `config/example_script.md` |
| Learner agent proposal rules | `config/learning_agent.md` |
| Lazy-loading context parameters | `config/context_map.json` |
| Review Learner improvements | `learning/proposals/` |
| Reference physics formulas | `knowledge/formulas.md` |
| Reference student misconceptions | `knowledge/misconceptions.md` |
| Target learning outcomes | `knowledge/vl10_curriculum.json` |
| Deprecated templates / prompts | Deleted (were: `agent.md`, `prompt.md`, `memories.md`) |

---

## 💡 Pro Tips

- **Quick Status Check:** Read `PROJECT_STATE.md` (the single source of truth for current state).
- **Style Reference:** Refer to `config/example_script.md` for tone of voice and hooks.
- **Fail Resolution:** If a script fails QA testing, the system automatically corrects it up to 3 times.
- **Learner Proposals:** Check `learning/proposals/` regularly to approve or reject improvements.
- **Post-Publish Edits:** To modify an existing script, open `output/<task_id>/<task_id>.md` and request changes.
- **OCR Textbooks:** Use guidelines in `config/ocr_prompt.md` to scan new textbook chapters.
