#!/usr/bin/env python3
import os
import sys
import json
import subprocess
import re

def clean_bullets_to_latex(bullets):
    lines = []
    current_level = -1
    transition_idx = 2  # Start at 2 so the slide starts blank (Transition 1 shows only the title and diagram)
    
    for bullet in bullets:
        # Determine indentation level
        level = 0
        text = bullet
        
        if text.startswith("    - ") or text.startswith("    * "):
            level = 2
            text = text[6:]
        elif text.startswith("  - ") or text.startswith("  * "):
            level = 1
            text = text[4:]
        elif text.startswith("- ") or text.startswith("* "):
            level = 0
            text = text[2:]
            
        # Escape raw ampersands for LaTeX
        text = text.replace(r"\&", "&").replace("&", r"\&")
            
        # Check if the line consists entirely of a math equation
        stripped_text = text.strip()
        is_only_math = stripped_text.startswith('$') and stripped_text.endswith('$') and stripped_text.count('$') == 2
        
        # Adjust itemize level nesting
        if level > current_level:
            for _ in range(level - current_level):
                lines.append("  " * (level) + r"\begin{itemize}")
        elif level < current_level:
            for i in range(current_level - level):
                lvl = current_level - i
                lines.append("  " * (lvl) + r"\end{itemize}")
                
        if is_only_math:
            lines.append("  " * (level + 1) + rf"\item<{transition_idx}->[] {stripped_text}")
        else:
            # Replace markdown bold **text** with \textbf{text}
            text = re.sub(r'\*\*(.*?)\*\*', r'\\textbf{\1}', text)
            lines.append("  " * (level + 1) + rf"\item<{transition_idx}-> {text}")
            
        current_level = level
        transition_idx += 1
        
    # Close any open itemize lists
    for i in range(current_level + 1):
        lvl = current_level - i
        lines.append("  " * (lvl) + r"\end{itemize}")
        
    return "\n".join(lines)

def get_slide_font_size(bullets, has_tikz):
    total_length = sum(len(b) for b in bullets)
    num_items = len(bullets)
    
    if has_tikz:
        # Two columns restrict width, so we need smaller fonts
        if num_items > 7 or total_length > 350:
            return r"\scriptsize"
        elif num_items > 4 or total_length > 200:
            return r"\footnotesize"
        return r"\small"
    else:
        if num_items > 7 or total_length > 450:
            return r"\scriptsize"
        elif num_items > 5 or total_length > 350:
            return r"\small"
        elif num_items > 6 or total_length > 500:
            return r"\footnotesize"
        return ""

def generate_beamer_tex(spec_data):
    theme = spec_data.get("theme", {})
    bg_color_hex = theme.get("background_color", "#F3F6FA").lstrip('#')
    title_color_hex = theme.get("title_color", "#1A202C").lstrip('#')
    text_color_hex = theme.get("text_color", "#2D3748").lstrip('#')
    
    # Header of LaTeX Beamer document
    tex = [
        r"\documentclass[aspectratio=169, 11pt]{beamer}",
        r"\usepackage[utf8]{inputenc}",
        r"\usepackage[vietnamese]{babel}",
        r"\usepackage{amsmath}",
        r"\usepackage{amssymb}",
        r"\usepackage{amsfonts}",
        r"\usepackage{siunitx}",
        r"\usepackage{tikz}",
        r"\usetikzlibrary{arrows,arrows.meta,calc,decorations.markings}",
        "",
        r"% Classic LaTeX scientific fonts",
        r"\usefonttheme{serif}",
        "",
        r"% Disable navigation bar symbols",
        r"\setbeamertemplate{navigation symbols}{}",
        "",
        r"% Design & color custom theme",
        f"\\definecolor{{BgColor}}{{HTML}}{{{bg_color_hex}}}",
        f"\\definecolor{{TitleColor}}{{HTML}}{{{title_color_hex}}}",
        f"\\definecolor{{TextColor}}{{HTML}}{{{text_color_hex}}}",
        r"\definecolor{AccentColor}{HTML}{3182CE}",
        "",
        r"\setbeamercolor{background canvas}{bg=BgColor}",
        r"\setbeamercolor{normal text}{fg=TextColor}",
        r"\setbeamercolor{title}{fg=TitleColor}",
        r"\setbeamercolor{frametitle}{fg=TitleColor}",
        r"\setbeamercolor{structure}{fg=AccentColor}",
        "",
        r"\setbeamerfont{frametitle}{size=\large, series=\bfseries}",
        r"\setbeamerfont{normal text}{size=\normalsize}",
        "",
        r"% Bullet points styling",
        r"\setbeamertemplate{itemize items}[circle]",
        r"\setbeamertemplate{itemize subitem}{\tiny$\bullet$}",
        "",
        r"% Adjust layout padding",
        r"\usepackage{setspace}",
        r"\setstretch{1.25}",
        "",
        r"\begin{document}",
        ""
    ]
    
    slides = spec_data.get("slides", [])
    for idx, slide in enumerate(slides):
        slide_type = slide.get("type", "content")
        title = slide.get("title", "").replace(r"\&", "&").replace("&", r"\&")
        
        if slide_type == "title":
            subtitle = slide.get("subtitle", "").replace(r"\&", "&").replace("&", r"\&")
            tex.append(r"\begin{frame}[plain]")
            tex.append(r"  \centering")
            tex.append(r"  \vspace{1.8cm}")
            tex.append(rf"  {{\huge \bfseries \color{{TitleColor}} {title}}} \\[0.5cm]")
            if subtitle:
                tex.append(rf"  {{\large \color{{TextColor!80}} {subtitle}}}")
            tex.append(r"\end{frame}")
            tex.append("")
        else:
            bullets = slide.get("bullets", [])
            tikz_code = slide.get("tikz", "")
            
            font_size = get_slide_font_size(bullets, bool(tikz_code))
            tex.append(rf"\begin{{frame}}{{{title}}}")
            if font_size:
                tex.append(f"  {font_size}")
                if font_size in [r"\footnotesize", r"\scriptsize"]:
                    tex.append(r"  \setstretch{1.0}")
            
            if tikz_code:
                # Two-column layout
                tex.append(r"  \begin{columns}[c]")
                tex.append(r"    \begin{column}{0.55\textwidth}")
                tex.append(clean_bullets_to_latex(bullets))
                tex.append(r"    \end{column}")
                tex.append(r"    \begin{column}{0.45\textwidth}")
                tex.append(r"      \centering")
                # Wrap TikZ code inside a \resizebox to guarantee it fits the column width
                clean_tikz = tikz_code.strip()
                tex.append(r"      \resizebox{0.9\linewidth}{!}{%")
                tex.append("        " + clean_tikz.replace("\n", "\n        "))
                tex.append(r"      }")
                tex.append(r"    \end{column}")
                tex.append(r"  \end{columns}")
            else:
                # Single column
                tex.append(clean_bullets_to_latex(bullets))
                
            tex.append(r"\end{frame}")
            tex.append("")
            
    tex.append(r"\end{document}")
    return "\n".join(tex)

def main():
    if len(sys.argv) < 2:
        print("Usage: python compile_slides.py <path_to_slides.json>")
        sys.exit(1)
        
    spec_path = sys.argv[1]
    if not os.path.exists(spec_path):
        print(f"❌ Slide spec file not found: {spec_path}")
        sys.exit(1)
        
    print(f"🎬 Loading slide specification from: {spec_path}")
    with open(spec_path, "r", encoding="utf-8") as f:
        spec = json.load(f)
        
    # Generate tex content
    tex_content = generate_beamer_tex(spec)
    
    # Slide output directory
    output_dir = os.path.dirname(os.path.abspath(spec_path))
    task_id = os.path.basename(output_dir)
    
    # Save temporary .tex file (keeping it so users can customize it manually!)
    tex_file_path = os.path.join(output_dir, f"{task_id}_slides.tex")
    print(f"📝 Writing LaTeX Beamer code to: {tex_file_path}")
    with open(tex_file_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
        
    # Run pdflatex
    print("🚀 Compiling LaTeX Beamer PDF...")
    original_cwd = os.getcwd()
    try:
        os.chdir(output_dir)
        tex_filename = f"{task_id}_slides.tex"
        # Compile twice to resolve references and sizing
        res = subprocess.run(
            ["pdflatex", "-interaction=batchmode", tex_filename],
            capture_output=True,
            text=True
        )
        if res.returncode != 0:
            print("❌ LaTeX Beamer compilation failed.")
            log_filename = f"{task_id}_slides.log"
            if os.path.exists(log_filename):
                with open(log_filename, "r", encoding="utf-8", errors="replace") as lf:
                    lines = lf.readlines()
                    print("Tail of LaTeX Beamer compilation log:")
                    for line in lines[-30:]:
                        print("  ", line.strip())
            sys.exit(1)
            
        # Second run for correct references/sizing
        subprocess.run(
            ["pdflatex", "-interaction=batchmode", tex_filename],
            capture_output=True,
            text=True
        )
        print(f"✅ Successfully compiled widescreen Beamer presentation PDF!")
    finally:
        os.chdir(original_cwd)
        
    pdf_output_path = os.path.join(output_dir, f"{task_id}_slides.pdf")
    print(f"🎉 Presentation generated: {pdf_output_path}")
    
    # Clean up auxiliary LaTeX files but keep the .tex file
    for ext in ["aux", "log", "nav", "out", "snm", "toc"]:
        filename = os.path.join(output_dir, f"{task_id}_slides.{ext}")
        if os.path.exists(filename):
            try:
                os.remove(filename)
            except Exception:
                pass

if __name__ == "__main__":
    main()
