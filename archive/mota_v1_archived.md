# Physics YouTube Content Factory v3.1 (Production-Ready)

> **AI Content Factory có kiểm soát** — Hệ thống multi-agent sản xuất & tối ưu kịch bản video Vật lí THPT
> Tác giả & cố vấn chuyên môn: **Th.S Chu Minh**

---

## 1. Mục tiêu hệ thống

Hệ thống này không chỉ tạo kịch bản — mà phải:

* ✅ **Đúng kiến thức vật lí (grounded)**
* ✅ **Giữ chân người xem (high-retention YouTube)**
* ✅ **Cải tiến theo dữ liệu thật (analytics-driven)**
* ✅ **Tiến hóa có kiểm soát (human-in-the-loop)**

---

## 2. Triết lý thiết kế (cập nhật)

* **Edutainment có kiểm chứng** > Viral vô căn cứ
* **Retention + Accuracy = Core KPI**
* **AI không được tự sửa hệ thống trực tiếp**
* **Mọi cải tiến phải qua proposal → duyệt → apply**
* **Markdown là lớp hiển thị, không phải ràng buộc dữ liệu**

---

## 3. Kiến trúc tổng thể (v3.1)

```text
Youtube_N/
├── README.md
├── mota_v3.1.md
│
├── config/                    ← Logic hệ thống (read-only với AI)
│   ├── agent.md
│   ├── agent_test.md
│   ├── prompt.md
│   ├── workflow.md
│   ├── example_script.md
│   └── memories.md
│
├── input/
│   ├── tasks/
│   └── task_index.json
│
├── knowledge/                 ← Ground truth (BẮT BUỘC dùng)
│   ├── textbook/              ← SGK / tài liệu chuẩn
│   ├── formulas.md            ← Công thức chuẩn
│   ├── misconceptions.md      ← Hiểu lầm phổ biến
│   ├── khung_chuong_trinh.json
│   └── cap_do_tu_duy.json
│
├── output/
│   └── <task_id>/
│       ├── [task_id].md
│       ├── metadata.md
│       ├── thumbnail_prompt.md
│       ├── review_report.md
│       ├── visual_script.md
│       └── creative_brief.md
│
├── analytics/                 ← Dữ liệu thật từ YouTube
│   └── video_metrics.json
│
├── learning/                  ← Hệ thống cải tiến có kiểm soát
│   ├── proposals/             ← Learner đề xuất thay đổi
│   ├── approved/              ← Thay đổi đã duyệt
│   ├── rejected/
│   └── history/
│
└── logs/
```

---

## 4. Nguyên tắc QUAN TRỌNG (Anti-chaos rules)

### ❌ AI KHÔNG ĐƯỢC:

* Sửa trực tiếp `config/`
* Tự thay đổi prompt/agent
* Tự “update hệ thống”

### ✅ AI CHỈ ĐƯỢC:

* Tạo proposal trong `learning/proposals/`
* Giải thích rõ:

  * vấn đề
  * nguyên nhân
  * giải pháp
  * expected impact

👉 Con người duyệt → mới apply

---

## 5. 3 Agent (định nghĩa lại rõ ràng)

---

## 🎬 5.1. Agent Creator

**Vai trò:** Viết kịch bản + đề xuất visual

### Bắt buộc:

1. **Mọi kiến thức phải grounded**

   * Trích từ `knowledge/`
   * Không được “tự bịa”

2. Khi dùng công thức:

   * Giải thích ý nghĩa vật lí
   * Nêu điều kiện áp dụng

3. Sinh thêm:

```markdown
## Visual Suggestions
- Scene 1: ...
- Scene 2: ...
```

---

### Output:

* `[task_id].md`
* `visual_script.md` (mô tả hoặc code manim/julia nếu có)

---

## 🔍 5.2. Agent Tester (nâng cấp mạnh)

Không chỉ chấm điểm — mà **kiểm chứng**

---

### Cơ chế kiểm tra:

#### 1. Kiến thức vật lí (BẮT BUỘC PASS)

* So với `knowledge/`
* Sai → FAIL ngay (không cần tính điểm)

---

#### 2. Kiểm tra công thức:

* Đúng biến?
* Đúng đơn vị?
* Đúng điều kiện áp dụng?

---

#### 3. Ví dụ số:

* Tính lại kết quả
* Sai → FAIL

---

#### 4. Retention:

* Hook có open loop?
* Có re-hook mỗi 60–90s?

---

### Output:

```markdown
## Verdict
PASS / FAIL

## Critical Errors (nếu có)
- ...

## Score Breakdown
...
```

---

## 🧠 5.3. Agent Learner (bị giới hạn quyền)

### Input:

* review_report
* script final
* analytics (nếu có)

---

### Output:

```markdown
learning/proposals/proposal_<id>.md
```

---

### Format proposal:

```markdown
## Problem
Retention drop ở 0:30

## Root Cause
Hook quá dài, chưa tạo curiosity gap

## Proposed Change
Rút hook từ 20s → 10s, thêm câu hỏi nghịch lý

## Affected Files
- agent.md (hook section)

## Expected Impact
+10% retention first 30s
```

---

## ❗ KHÔNG được:

* Sửa file
* Ghi đè config

---

## 6. Pipeline (viết lại thực tế hơn)

```text
Bước 0: Load Task
Bước 1: Grounding (đọc knowledge bắt buộc)
Bước 2: Research (keyword + ví dụ)
Bước 3: Draft (Creator)
Bước 4: Test (Tester)
    ↺ FAIL → sửa (max 3)
Bước 5: Output
Bước 6: Analytics update (nếu có)
Bước 7: Learning → proposal
```

---

## 7. Grounding Layer (PHẦN QUAN TRỌNG NHẤT)

### Rule:

> Nếu không tìm thấy trong knowledge → KHÔNG được nói

---

### Knowledge gồm:

* SGK vật lí
* Công thức chuẩn
* Hiểu lầm phổ biến

---

### Ví dụ:

❌ Sai:

> Lực hướng tâm là một loại lực mới

✅ Đúng:

> Lực hướng tâm không phải lực riêng, mà là vai trò của lực tổng hợp

---

## 8. Visual System (bổ sung)

Mỗi script phải có:

```markdown
## Visual Script
| Time | Visual | Mô tả |
```

---

### Khuyến khích:

* Manim
* Diagram
* Simulation (Julia/Python)

---

## 9. Analytics Feedback Loop

File:

```json
analytics/video_metrics.json
```

---

### Ví dụ:

```json
{
  "video_001": {
    "ctr": 0.06,
    "retention_30s": 0.42,
    "avg_watch_time": 120
  }
}
```

---

### Rule cho Learner:

* retention < 40% → sửa Hook
* drop giữa video → sửa pacing
* CTR thấp → sửa title + thumbnail

---

## 10. Output chuẩn

```text
output/<task_id>/
├── [task_id].md
├── metadata.md
├── thumbnail_prompt.md
├── review_report.md
├── visual_script.md
└── creative_brief.md
```

---

## 11. Những thứ bị loại bỏ (so với v3.0)

* ❌ AI tự update config trực tiếp
* ❌ Chấm điểm mà không verify
* ❌ Knowledge chỉ là metadata
* ❌ Không có analytics thật

---

## 12. KPI hệ thống

Không phải “viết hay” mà là:

* Retention > 45%
* CTR > 6%
* Sai kiến thức = 0

---

## 13. Tóm tắt triết lý v3.1

> **v3.0 = AI thông minh nhưng nguy hiểm**
> **v3.1 = AI bị kiểm soát nhưng đáng tin**

