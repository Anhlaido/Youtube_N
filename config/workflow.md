# Execution Workflow

**Step 0: Pre-production Interview**
- The system interviews the user using the question set in `config/interview.md`.
- 3 mandatory questions: video goal, target audience, target duration.
- 6 optional questions: hook, core concepts, content to avoid, visuals, linking, special notes.
- Compile answers → save `creative_brief.md` to the task's output folder.
- If the user says "tự làm" or "do it yourself" → skip and jump to Step 1.

**Step 1: Data Ingestion & Grounding**
- Creator agent reads task specifications (`read_task_input`) + `creative_brief.md` (if available).
- 🔒 **Mandatory Grounding**: Read `knowledge/formulas.md` and `knowledge/misconceptions.md`.
- 🔒 **Curriculum**: Read the specific file corresponding to the task's `grade`:
  - Grade 10 → `knowledge/vl10_curriculum.json`
  - Grade 11 → `knowledge/vl11_curriculum.json`
  - Grade 12 → `knowledge/vl12_curriculum.json`
  - Extract the exact segment matching `task_id` to retrieve target `yeu_cau_can_dat` (learning outcomes).
- Identify learning outcomes + formulas + misconceptions to avoid.
- Update `task_index.json`: status → `in_progress`.

**Step 2: Planning & Research**
- Agent utilizes `web_search_trends` to look up relevant real-world examples, trends, or memes.
- Agent structures the video outline: Hook (Open Loops) → Setup (roadmap) → Body (Ascending Value + Re-hooks) → Recap → CTA (Link-Curiosity-Promise).
- Cross-reference with `target_duration` and `style` from the task input.

**Step 2.5: Outline Review ⭐**
- Agent presents a **10-15 line summary outline** before drafting the full script:
  - Hook: [Opening hook concept]
  - Open Loop 1 & 2: [Curiosity questions to raise]
  - Segment 1-5: [Segment name + 1-line core idea]
  - Payoff (Final Segment): [Surprise element / closing open loops]
  - CTA: [Teaser for the next video]
- **Awaiting User Feedback:**
  - If user **approves** → proceed to Step 3 (drafting ~4000 words).
  - If user **edits** → update the outline → get re-confirmation → proceed to Step 3.
  - If user says **"write directly"** / **"viết luôn"** / **"tự làm"** → skip Step 2.5 and proceed to Step 3.
- 💡 **Benefit:** Saves ~60% of tokens when adjustments are needed, far better than rewriting a 4000-word completed script.

**Step 3: Drafting**
- Agent drafts the detailed script segment-by-segment in **3 distinct stages** following the multi-turn process in [drafting_protocol.md](file:///d:/Youtube_N/config/drafting_protocol.md) to guarantee the 25+ minutes target duration.
- Self-check: Run `estimate_video_duration` to ensure it matches the target duration of 25-30 minutes (3,750 - 4,500 words).
- Self-check: Run `validate_formula_format` to ensure correct LaTeX syntax (`$...$` / `$$...$$`).
- ⚠️ **CRITICAL:** Ensure the video dialogue and narration are written in **Vietnamese**, while production metadata, visual directions, and headings remain in **English**.

**Step 4: Quality Testing & Feedback**
- Pass the draft script to the Tester Agent.
- Tester Agent scores the draft based on the Scoring Rubric (see `config/agent_test.md`).
- Tester Agent outputs a `review_report.md` file.
- If **FAIL** ($< 80\%$):
  - Log the failure to `logs/`.
  - Save the failed draft as `script_draft_v{n}.md`.
  - Send the draft back to the Creator Agent with the list of issues for correction.
  - Allowed up to 3 iterations.
- If **PASS** ($\ge 80\%$): Proceed to Step 5.

**Step 5: Output Packaging**
- Create folder `output/<task_id>/` (e.g., `output/dong_luc_hoc/`).
- Generate and save the following files (all in `.md` format):
  - `<task_id>.md` — final script narration + Production Notes
  - `visual_script.md` — detailed visual descriptions scene-by-scene
  - `metadata.md` — proposed titles, 5 A/B Title Variants, keywords, tags, target audience
  - `review_report.md` — final report from the Tester Agent
  - `creative_brief.md` — compile brief from the interview step (if applicable)
- Update `input/task_index.json`: status → `completed`, log the passing score.
- Log execution summary to `logs/summary.md`.

**Step 6: Analytics Update (if data is available)**
- If the video is published and analytics are available, update `analytics/video_metrics.json`.
- Learner Agent reads metrics to analyze audience retention, CTR, and watch time.

**Step 7: Learning & Proposal Generation**
- Learner Agent reads `review_report.md` + `analytics/` to extract lessons.
- Compare the final script with `config/example_script.md` to identify new scripting patterns.
- Create a Proposal under `learning/proposals/` (DO NOT modify system config files directly).
- Wait for user approval → apply approved changes to system configs.
- Every 10 tasks, generate a synthesized improvement report.
