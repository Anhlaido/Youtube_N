# 🔄 Pipeline Execution Checklist

> **Mục đích:** AI theo dõi trạng thái từng bước khi chạy pipeline. Copy template này vào `output/<task_id>/` khi bắt đầu task mới.
> **Cách dùng:** Đánh dấu [x] khi hoàn thành mỗi bước. Ghi kết quả vào cột "Result".

---

## Task: _______________
## Task ID: _______________
## Ngày bắt đầu: _______________

---

| Step | Tên | Trạng thái | Result |
|---|---|---|---|
| 0 | **Interview** | ☐ Done / ☐ Skipped ("tự làm") | creative_brief.md created: ☐ |
| 1 | **Grounding** | ☐ Done | Files loaded: agent_core.md ☐, task JSON ☐, formulas.md ☐, misconceptions.md ☐, thuat_ngu.md ☐, curriculum ☐, drafting_protocol.md ☐ |
| 2 | **Research** | ☐ Done / ☐ Skipped | Trend/keyword notes: ___ |
| 2.5 | **Outline Review** | ☐ Approved / ☐ Edited / ☐ Skipped ("viết luôn") | Outline lines: ___/10-15 |
| 3a | **Stage 1** (Hook + Setup + Seg 1-2) | ☐ Written | Words: ___/~1500 |
| 3b | **Stage 2** (Seg 3-4 + Re-hooks) | ☐ Written | Words: ___/~1500 |
| 3c | **Stage 3** (Seg 5 + Recap + CTA + Notes) | ☐ Written | Words: ___/~1000 |
| 3d | **Validate** | ☐ Run | `python tools/validate.py output/<task_id>/<task_id>.md` → PASS ☐ / FAIL ☐ |
| 4 | **Test (Tester Agent)** | ☐ Done | Score: ___/100 → PASS ☐ / FAIL ☐ |
| 4b | **Revision (if FAIL)** | ☐ N/A / ☐ Iteration ___/3 | Issues fixed: ___ |
| 5 | **Output Packaging** | ☐ Done | Files: <task_id>.md ☐, visual_script.md ☐, metadata.md ☐, review_report.md ☐ |
| 6 | **Logging** | ☐ Done | task_index.json updated ☐, logs/summary.md updated ☐ |
| 7 | **Learner Prompt** | ☐ Asked user / ☐ Skipped | Proposal created: ☐ |

---

## Final Summary

| Metric | Value |
|---|---|
| Total Words | ___ |
| Estimated Duration | ___ min |
| Final Score | ___/100 |
| Iterations | ___/3 |
| Validation Result | PASS / FAIL |
