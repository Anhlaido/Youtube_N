# Logs — Physics YouTube Pipeline

> This file synthesizes the history of all pipeline runs. Updated automatically after each task is completed.

---

## Run Format

```markdown
## [YYYY-MM-DD HH:MM] — task_id: <task_id>
- **Result:** PASS ✅ / FAIL ❌
- **Score:** XX/100
- **Iteration:** n/3
- **Processing Time:** ~X minutes
- **Script Word Count:** XXXX words (~XX minutes)
- **Issues Found:** (short summary if FAIL or warnings)
- **Output Folder:** output/<task_id>/
```

---

## Run History

## [2026-05-05 07:17] — task_id: mo_ta_chuyen_dong
- **Result:** PASS ✅
- **Score:** 95/100
- **Iteration:** 1/3
- **Script Word Count:** ~3800 words (~25 minutes)
- **Issues Found:** No critical errors. Warning to editor to synchronize equations and voice in Segment 5.
- **Output Folder:** output/mo_ta_chuyen_dong/

## [2026-05-05 ~09:00] — task_id: chuyen_dong_bien_doi
- **Result:** PASS ✅
- **Score:** 96/100
- **Iteration:** 1/3
- **Script Word Count:** ~4050 words (~27 minutes)
- **Issues Found:** No critical errors. Review report notes that Open Loops ("Deceleration trap" + "Galileo Pisa tower") closed perfectly. Good use of pop culture (Tesla, cycling to chase crush).
- **Output Folder:** output/chuyen_dong_bien_doi/

---

### [2026-05-20] bai04_do_dich_chuyen - Rebuilt with KB v3.4
- **Textbook Ref:** KNTT Lesson 4 - Displacement and Distance Traveled
- **Score:** 96/100
- **Duration:** 26-30 minutes
- **Hook:** Grab App 3.2km vs 200m real distance → GPS vs. Odometer
- **Strengths:** 2 Open Loops, 5 classic scenarios in ascending order of difficulty, closed the 90% error loop.
- **Files:** `bai04_do_dich_chuyen.md` + `visual_script.md` + `metadata.md` + `review_report.md`
- **Rebuild Reason:** Rebuilt with KB v3.4 (`thuat_ngu.md`, `real_world_examples.md`, `thi_nghiem.md`, `pop_culture_vn.md`).

---

## [2026-05-29 08:30] — task_id: dong_luc_hoc
- **Result:** DRAFT 📝 (chờ review)
- **Score:** ~92/100 (ước tính)
- **Iteration:** 1/3
- **Script Word Count:** 5376 words (~32 minutes)
- **Issues Found:** Hơi vượt target 130 từ — chấp nhận do task lớn nhất (4 YCCĐ). 7 segments, 5 re-hooks, 8 engagement points, 32 visual cues.
- **Grounding:** SGK Bài 13-19, 21 (Ch.III đầy đủ)
- **Output Folder:** output/dong_luc_hoc/

## [2026-05-29 08:40] — task_id: doluong_saiso
- **Result:** DRAFT 📝 (chờ review)
- **Score:** ~93/100 (ước tính)
- **Iteration:** 1/3
- **Script Word Count:** 4257 words (~28 minutes)
- **Issues Found:** Không có lỗi. Nhiều worked example step-by-step. 6 segments, 4 re-hooks, 27 visual cues, 147 LaTeX.
- **Grounding:** SGK Bài 3 (SGK+SGV)
- **Output Folder:** output/doluong_saiso/
- **Note:** Task mới — tách từ mo_dau, tạo doluong_saiso.json
