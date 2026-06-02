# LaTeX Beamer Slide Specification & Generation Skill

This skill explains how to define presentation slide decks in a structured JSON format and compile them to premium widescreen Beamer PDF presentations using pdflatex.

---

## 📋 Action Instructions

1. **Analyze Lesson Script:** Read the generated script file (`output/<task_id>/<task_id>.md`). Identify the core definitions, formulas, and visual diagrams described in the segments.
2. **Draft Slides JSON:** Create a file named `slides.json` under `output/<task_id>/`. Limit the total number of slides to **10-15 slides** for a 25-30 minute lesson.
3. **Draft TikZ Drawings:** For slides illustrating vector additions, axes, or physical situations, write clean, self-contained TikZ code blocks. For curves and tangents, utilize `decorations.markings` library to ensure dots and tangent arrows are mathematically aligned to the path (avoid manual coordinate/angle guessing). Place TikZ code in the `"tikz"` field of the slide object.
4. **Compile Slides:** Execute the slide compiler command:
   ```powershell
   $env:PYTHONIOENCODING='utf-8'; python tools/compile_slides.py output/<task_id>/slides.json
   ```
5. **Verify output:** Open the generated PDF presentation (`output/<task_id>/<task_id>_slides.pdf`) and LaTeX source file (`output/<task_id>/<task_id>_slides.tex`). Verify that all TikZ diagrams compiled successfully and text layout displays properly.

---

## 🗂️ JSON Schema Specification (`slides.json`)

The slide spec is a single JSON object containing a `theme` and a list of `slides`.

### 1. The Theme Object
* `background_color`: Hex code for background (default: `#F3F6FA`).
* `title_color`: Hex code for slide headings (default: `#1A202C`).
* `text_color`: Hex code for normal body text (default: `#2D3748`).

### 2. The Slide Object
Each slide in the array can be of type `"title"` or `"content"`.
* **Title Slide:**
  ```json
  {
    "type": "title",
    "title": "BÀI 5: TỐC ĐỘ VÀ VẬN TỐC",
    "subtitle": "Kênh Vật Lí và Cuộc sống"
  }
  ```
* **Content Slide:**
  ```json
  {
    "type": "content",
    "title": "Tốc độ trung bình",
    "bullets": [
      "- Đại lượng đo mức độ nhanh hay chậm của chuyển động.",
      "- Biểu thức xác định:",
      "  * Công thức quãng đường: $v = \\frac{s}{t}$",
      "  * Công thức tổng quát: $v = \\frac{\\Delta s}{\\Delta t}$",
      "- Ví dụ: VĐV chạy $100\\text{ m}$ hết $9{,}98\\text{ s} \\to v \\approx 10{,}02\\text{ m/s}$."
    ],
    "tikz": ""
  }
  ```
* **Content Slide with Diagram:**
  ```json
  {
    "type": "content",
    "title": "Vận tốc trung bình",
    "bullets": [
      "- Đại lượng vectơ xác định tốc độ và hướng chuyển động.",
      "- Công thức tính vận tốc trung bình:",
      "  * $\\vec{v} = \\frac{\\vec{d}}{t}$",
      "- Độ dịch chuyển $\\vec{d}$ là đại lượng vectơ có hướng.",
      "- Vận tốc có hướng trùng với hướng của độ dịch chuyển."
    ],
    "tikz": "\\begin{tikzpicture}[scale=1.5, >=stealth]\n\\draw[->, thick, blue] (0,0) -- (3,0) node[midway, below] {$\\vec{d}$};\n\\filldraw (0,0) circle (2pt) node[left] {A};\n\\filldraw (3,0) circle (2pt) node[right] {B};\n\\end{tikzpicture}"
  }
  ```
