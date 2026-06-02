# Slide Design & LaTeX Beamer Generation Rules

This document establishes the standards for converting lesson scripts into clean, professional, serif widescreen LaTeX Beamer presentations (`.pdf`).

---

## 🎨 Slide Visual Aesthetics (LaTeX Beamer)

Widescreen presentations must feel premium, clean, and highly readable:
* **Format:** 16:9 widescreen (`\documentclass[aspectratio=169, 11pt]{beamer}`).
* **Font:** Classic LaTeX scientific fonts (Computer Modern Serif) configured via `\usefonttheme{serif}`.
* **Transitions:** Progressive disclosure (revealing items one by one on click) is automatically handled by the compiler inserting `\pause` between list items.
* **Line Spacing:** 1.25x line height (configured via `\usepackage{setspace}` and `\setstretch{1.25}`).
* **Density:** Maximum of 4-5 main bullet points per slide. Keep text concise (max 20 words per bullet).
* **Indentation:** Itemize bullet nesting represents logical depth. Max of 2 levels of sub-bullets.

### Theme Color Palette

| Element | Hex Color | RGB Values | Purpose |
|---|---|---|---|
| **Background** | `#F3F6FA` | `(243, 246, 250)` | Light, cool gray-blue tint |
| **Title Text** | `#1A202C` | `(26, 32, 44)` | Dark blue-slate, strong contrast |
| **Body (Level 0)** | `#2D3748` | `(45, 55, 72)` | Deep charcoal-gray |
| **Accent Elements** | `#3182CE` | `(49, 130, 206)` | Modern blue accent for items and borders |

These are configured in Beamer as:
```latex
\definecolor{BgColor}{HTML}{F3F6FA}
\definecolor{TitleColor}{HTML}{1A202C}
\definecolor{TextColor}{HTML}{2D3748}
\definecolor{AccentColor}{HTML}{3182CE}

\setbeamercolor{background canvas}{bg=BgColor}
\setbeamercolor{normal text}{fg=TextColor}
\setbeamercolor{title}{fg=TitleColor}
\setbeamercolor{frametitle}{fg=TitleColor}
\setbeamercolor{structure}{fg=AccentColor}
```

---

## 📐 Slide Layout & Columns

Slide structure is automatically organized by the compiler program:

### 1. Title Slide
Generated using:
```latex
\begin{frame}[plain]
  \centering
  \vspace{1.8cm}
  {\huge \bfseries \color{TitleColor} BÀI HỌC ...} \\[0.5cm]
  {\large \color{TextColor!80} Kênh Vật Lí và Cuộc sống}
\end{frame}
```

### 2. Standard Content Slide (Single-Column)
Uses a clean `itemize` block containing bullet points and formulas.

### 3. Slide with Diagram (Two-Column Layout)
If a slide contains a TikZ drawing, it is split into two columns:
- **Left Column (width `0.55\textwidth`)**: Contains text and formula items.
- **Right Column (width `0.45\textwidth`)**: Contains the TikZ drawing, centered.
```latex
\begin{frame}{Slide Title}
  \begin{columns}[c]
    \begin{column}{0.55\textwidth}
      \begin{itemize}
        \item Text...
      \end{itemize}
    \end{column}
    \begin{column}{0.45\textwidth}
      \centering
      \resizebox{0.9\linewidth}{!}{%
        \begin{tikzpicture}
          % TikZ drawing code
        \end{tikzpicture}%
      }
    \end{column}
  \end{columns}
\end{frame}
```

---

## 📐 TikZ & Math Equation Standards

* **Block Equations**: If a bullet item is a math-only equation (wrapped in `$...$`), it is rendered without a bullet character by utilizing `\item[] $formula$`. This formats the equation left-aligned and indented under its parent item.
* **Inline Math**: Wrapped in `$formula$` as standard LaTeX math.
* **TikZ Scaling**: To guarantee that drawings never overflow the slide margins, the compiler automatically wraps all TikZ drawing code inside `\resizebox{0.9\linewidth}{!}{% ... }` inside the right column. In the JSON slide spec, drawings should still be designed cleanly using appropriate coordinates and bounds.
* **Curved Paths & Tangents**: For curved trajectories where points/dots need to sit exactly on the curve and vectors need to be perfectly tangent, use TikZ's `decorations.markings` library. Do not manually guess coordinate points and vector angles. Using `mark=at position P with { ... }` ensures the drawing origin is exactly on the path and the coordinate system is automatically rotated in the tangent direction.
* **Vietnamese Labels**: For TikZ labels containing Vietnamese characters (e.g. *Nhà*, *Trường*, *Đông*), the compiler includes `\usepackage[utf8]{inputenc}` and `\usepackage[vietnamese]{babel}` in the preamble.
* **Ampersands**: Raw ampersands (`&`) in titles, subtitles, and bullets are automatically escaped as `\&` by the compiler to prevent LaTeX syntax errors.

---

## 🚀 Compiling LaTeX Beamer PDF

To compile slides:
1. Load `slides.json` (the structured specification).
2. Generate the `<task_id>_slides.tex` file containing Beamer LaTeX code.
3. Run `pdflatex -interaction=batchmode <task_id>_slides.tex` twice (to resolve references).
4. Save the compiled presentation `<task_id>_slides.pdf` and clean up auxiliary files (`.aux`, `.log`, `.nav`, `.out`, `.snm`, `.toc`). Keep the `.tex` file so users can customize it manually!
