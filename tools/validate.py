#!/usr/bin/env python3
"""
Physics YouTube Pipeline — Script Validation Tools v1.0
========================================================
Actual executable validation for video scripts.
Usage:
    python validate.py <script.md>                    # Run all checks
    python validate.py <script.md> --check latex       # LaTeX only
    python validate.py <script.md> --check words       # Word count only
    python validate.py <script.md> --check terminology  # Terminology only
"""

import re
import sys
import json
import io
from pathlib import Path

# Fix Windows console encoding (cp1252 → utf-8)
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# --- Configuration ---
TARGET_WORD_MIN = 3750
TARGET_WORD_MAX = 4500
WORDS_PER_MINUTE = 150
TARGET_DURATION_MIN = 25  # minutes
TARGET_DURATION_MAX = 30  # minutes
MAX_SENTENCE_WORDS = 25   # Constraint #3 from agent_core.md

# --- Resolve project root ---
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent  # tools/ is inside project root


# ============================================================
# 1. LATEX VALIDATION
# ============================================================
def check_latex(content: str) -> dict:
    """Validate LaTeX formula formatting in the script."""
    issues = []
    
    # Remove code blocks (``` ... ```) to avoid false positives
    content_no_code = re.sub(r'```[\s\S]*?```', '', content)
    
    # Check for unbalanced $ signs
    # First, find all $$ (block) and $ (inline) positions
    block_formulas = re.findall(r'\$\$(.+?)\$\$', content_no_code, re.DOTALL)
    
    # Remove block formulas before checking inline
    content_no_block = re.sub(r'\$\$(.+?)\$\$', '', content_no_code, flags=re.DOTALL)
    inline_formulas = re.findall(r'\$(.+?)\$', content_no_block)
    
    # Count remaining lone $ signs (potential errors)
    content_cleaned = re.sub(r'\$\$(.+?)\$\$', '', content_no_code, flags=re.DOTALL)
    content_cleaned = re.sub(r'\$(.+?)\$', '', content_cleaned)
    lone_dollars = content_cleaned.count('$')
    
    if lone_dollars > 0:
        # Find line numbers of lone $ signs
        lines = content.split('\n')
        for i, line in enumerate(lines, 1):
            # Skip code blocks
            stripped = line.strip()
            if stripped.startswith('```'):
                continue
            # Check for unmatched $ in this line
            test_line = re.sub(r'\$\$(.+?)\$\$', '', line)
            test_line = re.sub(r'\$(.+?)\$', '', test_line)
            if '$' in test_line:
                issues.append({
                    'severity': 'HIGH',
                    'line': i,
                    'message': f'Ký hiệu $ không đóng/mở đúng cặp',
                    'content': line.strip()[:80]
                })
    
    # Check for plain-text formulas (common patterns that should be LaTeX)
    plain_formula_patterns = [
        (r'(?<!\$)\b[Ff]\s*=\s*m\s*[·×*]\s*a\b(?!\$)', 'F = ma nên dùng LaTeX: $F = ma$'),
        (r'(?<!\$)\b[Vv]\s*=\s*[Vv]0\s*\+\s*a\s*[·×*]\s*t\b(?!\$)', 'v = v0 + at nên dùng LaTeX'),
        (r'(?<!\$)\b[Ss]\s*=\s*v0\s*[·×*]\s*t\b(?!\$)', 's = v0*t nên dùng LaTeX'),
    ]
    
    for pattern, msg in plain_formula_patterns:
        matches = re.finditer(pattern, content_no_code)
        for match in matches:
            # Find line number
            pos = match.start()
            line_num = content_no_code[:pos].count('\n') + 1
            issues.append({
                'severity': 'MED',
                'line': line_num,
                'message': msg,
                'content': match.group()[:80]
            })
    
    # Check for empty formulas
    empty_inline = re.findall(r'\$\s*\$', content_no_code)
    empty_block = re.findall(r'\$\$\s*\$\$', content_no_code)
    
    if empty_inline or empty_block:
        issues.append({
            'severity': 'MED',
            'line': 0,
            'message': f'Có {len(empty_inline) + len(empty_block)} công thức rỗng ($$ hoặc $$$$)',
            'content': ''
        })
    
    return {
        'name': 'LaTeX Validation',
        'pass': len([i for i in issues if i['severity'] == 'HIGH']) == 0,
        'block_formulas': len(block_formulas),
        'inline_formulas': len(inline_formulas),
        'issues': issues
    }


# ============================================================
# 2. WORD COUNT & DURATION ESTIMATION
# ============================================================
def count_words(content: str) -> dict:
    """Count Vietnamese words and estimate video duration."""
    issues = []
    
    # Remove markdown formatting for accurate word count
    text = content
    text = re.sub(r'```[\s\S]*?```', '', text)        # Remove code blocks
    text = re.sub(r'#+\s+\[.*?\].*', '', text)         # Remove section headers like ### [HOOK]
    text = re.sub(r'[🎬❓🔗🔄💡🔓]', '', text)          # Remove emoji markers
    text = re.sub(r'\*\*.*?Visual.*?\*\*:.*', '', text)  # Remove visual cues (English)
    text = re.sub(r'\|.*\|', '', text)                  # Remove table rows (Production Notes)
    text = re.sub(r'!\[.*?\]\(.*?\)', '', text)          # Remove image links
    text = re.sub(r'\[.*?\]\(.*?\)', '', text)           # Remove markdown links
    text = re.sub(r'---+', '', text)                    # Remove horizontal rules
    text = re.sub(r'\$\$.*?\$\$', '[formula]', text, flags=re.DOTALL)  # Replace block formulas
    text = re.sub(r'\$.*?\$', '[formula]', text)         # Replace inline formulas
    text = re.sub(r'[#*_>`~\[\]]', '', text)             # Remove remaining markdown chars
    
    # Count words (Vietnamese words are space-separated)
    words = [w for w in text.split() if len(w) > 0]
    total_words = len(words)
    
    # Estimate duration
    est_minutes = total_words / WORDS_PER_MINUTE
    
    # Check against targets
    if total_words < TARGET_WORD_MIN:
        issues.append({
            'severity': 'HIGH',
            'line': 0,
            'message': f'Thiếu {TARGET_WORD_MIN - total_words} từ (có {total_words}, cần ≥ {TARGET_WORD_MIN})',
            'content': f'Ước tính: {est_minutes:.1f} phút (cần {TARGET_DURATION_MIN}-{TARGET_DURATION_MAX} phút)'
        })
    elif total_words > TARGET_WORD_MAX:
        issues.append({
            'severity': 'MED',
            'line': 0,
            'message': f'Dư {total_words - TARGET_WORD_MAX} từ (có {total_words}, max {TARGET_WORD_MAX})',
            'content': f'Ước tính: {est_minutes:.1f} phút — cần cắt giảm'
        })
    
    # Check for long sentences (> MAX_SENTENCE_WORDS words)
    # Only check Vietnamese narration lines (not headers, not visual cues)
    lines = content.split('\n')
    long_sentences = []
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        # Skip non-narration lines
        if (not stripped or stripped.startswith('#') or stripped.startswith('|') 
            or stripped.startswith('```') or stripped.startswith('- 🎬')
            or stripped.startswith('- ❓') or stripped.startswith('- 🔗')
            or stripped.startswith('---') or stripped.startswith('>')):
            continue
        
        # Clean line for word counting
        clean = re.sub(r'\$.*?\$', 'X', stripped)
        clean = re.sub(r'\*\*.*?\*\*', 'X', clean)
        word_count = len(clean.split())
        
        if word_count > MAX_SENTENCE_WORDS:
            long_sentences.append(i)
            issues.append({
                'severity': 'MED',
                'line': i,
                'message': f'Câu có {word_count} từ (max {MAX_SENTENCE_WORDS})',
                'content': stripped[:80] + ('...' if len(stripped) > 80 else '')
            })
    
    return {
        'name': 'Word Count & Duration',
        'pass': TARGET_WORD_MIN <= total_words <= TARGET_WORD_MAX,
        'total_words': total_words,
        'estimated_minutes': round(est_minutes, 1),
        'long_sentences': len(long_sentences),
        'issues': issues
    }


# ============================================================
# 3. TERMINOLOGY VALIDATION (GDPT 2018)
# ============================================================
def check_terminology(content: str) -> dict:
    """Check script against GDPT 2018 terminology standards."""
    issues = []
    
    # Load terminology file
    thuat_ngu_path = PROJECT_ROOT / 'knowledge' / 'thuat_ngu.md'
    
    if not thuat_ngu_path.exists():
        return {
            'name': 'Terminology Check',
            'pass': False,
            'issues': [{'severity': 'HIGH', 'line': 0, 
                        'message': f'Không tìm thấy file {thuat_ngu_path}', 'content': ''}]
        }
    
    # Common wrong terms → correct terms (from GDPT 2018)
    wrong_terms = {
        'Vật lý': 'Vật lí',          # Must use short 'i'
        'vật lý': 'vật lí',
        'VẬT LÝ': 'VẬT LÍ',
        'quãng đường': 'quảng đường',  # Common misspelling — actually "quãng đường" is debated
        'gia tốc tức thời': 'gia tốc',  # Simplified in GDPT 2018
        'vận tốc tức thời': 'tốc độ tức thời',  # Context-dependent
    }
    
    lines = content.split('\n')
    for i, line in enumerate(lines, 1):
        for wrong, correct in wrong_terms.items():
            if wrong in line:
                issues.append({
                    'severity': 'HIGH',
                    'line': i,
                    'message': f'Thuật ngữ sai: "{wrong}" → nên dùng "{correct}"',
                    'content': line.strip()[:80]
                })
    
    # Check for English terms that have Vietnamese equivalents
    english_terms = {
        'velocity': 'vận tốc / tốc độ',
        'acceleration': 'gia tốc',
        'displacement': 'độ dịch chuyển',
        'momentum': 'động lượng',
        'force': 'lực',
        'energy': 'năng lượng',
        'friction': 'ma sát',
        'inertia': 'quán tính',
    }
    
    # Only flag English terms in narration lines (Vietnamese content)
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        # Skip Visual cues, Production Notes, headers (English is expected there)
        if (stripped.startswith('- 🎬') or stripped.startswith('|') 
            or stripped.startswith('#') or stripped.startswith('```')):
            continue
        
        for eng, viet in english_terms.items():
            # Case-insensitive match, but only whole words
            if re.search(rf'\b{eng}\b', stripped, re.IGNORECASE):
                issues.append({
                    'severity': 'MED',
                    'line': i,
                    'message': f'Dùng tiếng Anh "{eng}" trong lời thoại — nên dùng "{viet}"',
                    'content': stripped[:80]
                })
    
    return {
        'name': 'Terminology Check (GDPT 2018)',
        'pass': len([i for i in issues if i['severity'] == 'HIGH']) == 0,
        'issues': issues
    }


# ============================================================
# 4. STRUCTURE VALIDATION
# ============================================================
def check_structure(content: str) -> dict:
    """Validate the script follows the required structure."""
    issues = []
    
    required_sections = {
        '[HOOK]': 'Hook section',
        '[SETUP]': 'Setup section',
        '[BODY]': 'Body section (at least 1 segment)',
        '[RE-HOOK]': 'Re-hook (at least 1)',
        '[RECAP]': 'Recap section',
        '[CTA]': 'CTA section',
        '[PRODUCTION NOTES]': 'Production Notes table',
    }
    
    for section, description in required_sections.items():
        if section not in content:
            issues.append({
                'severity': 'HIGH',
                'line': 0,
                'message': f'Thiếu section bắt buộc: {section} ({description})',
                'content': ''
            })
    
    # Count segments
    segments = re.findall(r'####\s+Segment\s+\d+', content)
    if len(segments) < 5:
        issues.append({
            'severity': 'HIGH',
            'line': 0,
            'message': f'Chỉ có {len(segments)} segment (cần 5-7)',
            'content': ''
        })
    
    # Count re-hooks
    rehooks = re.findall(r'\[RE-HOOK\]', content, re.IGNORECASE)
    if len(rehooks) < 2:
        issues.append({
            'severity': 'HIGH',
            'line': 0,
            'message': f'Chỉ có {len(rehooks)} re-hook (cần ≥ 2 cho video 25+ phút)',
            'content': ''
        })
    
    # Check for Open Loops in Hook
    hook_match = re.search(r'\[HOOK\](.*?)(?=\[SETUP\]|\[BODY\]|###)', content, re.DOTALL)
    if hook_match:
        hook_text = hook_match.group(1)
        open_loops = re.findall(r'Open Loop|🔓', hook_text, re.IGNORECASE)
        if len(open_loops) < 2:
            issues.append({
                'severity': 'MED',
                'line': 0,
                'message': f'Hook chỉ có {len(open_loops)} Open Loop (cần ≥ 2)',
                'content': ''
            })
    
    # Check for Visual cues in segments
    visual_count = len(re.findall(r'🎬\s*\*?\*?Visual', content))
    if visual_count < len(segments):
        issues.append({
            'severity': 'MED',
            'line': 0,
            'message': f'Có {visual_count} visual cues cho {len(segments)} segments (mỗi segment cần ≥ 1)',
            'content': ''
        })
    
    return {
        'name': 'Structure Validation',
        'pass': len([i for i in issues if i['severity'] == 'HIGH']) == 0,
        'segments': len(segments),
        'rehooks': len(rehooks),
        'visuals': visual_count,
        'issues': issues
    }


# ============================================================
# MAIN — Report Generator
# ============================================================
def print_report(results: list, filepath: str):
    """Print a formatted validation report."""
    print(f"\n{'='*60}")
    print(f"  📋 VALIDATION REPORT — {Path(filepath).name}")
    print(f"{'='*60}\n")
    
    all_pass = True
    total_issues = 0
    
    for result in results:
        status = '✅ PASS' if result['pass'] else '❌ FAIL'
        if not result['pass']:
            all_pass = False
        
        print(f"  {status}  {result['name']}")
        
        # Print stats if available
        for key in ['total_words', 'estimated_minutes', 'block_formulas', 
                     'inline_formulas', 'segments', 'rehooks', 'long_sentences']:
            if key in result:
                label = {
                    'total_words': 'Tổng số từ',
                    'estimated_minutes': 'Ước tính thời lượng (phút)',
                    'block_formulas': 'Công thức block ($$...$$)',
                    'inline_formulas': 'Công thức inline ($...$)',
                    'segments': 'Số segment',
                    'rehooks': 'Số re-hook',
                    'long_sentences': 'Câu dài quá giới hạn',
                }.get(key, key)
                print(f"         {label}: {result[key]}")
        
        # Print issues
        for issue in result.get('issues', []):
            total_issues += 1
            sev_icon = {'HIGH': '🔴', 'MED': '🟡', 'LOW': '🟢'}.get(issue['severity'], '⚪')
            line_info = f"L{issue['line']}" if issue['line'] > 0 else ''
            print(f"         {sev_icon} [{issue['severity']}] {line_info} {issue['message']}")
            if issue.get('content'):
                print(f"            → {issue['content']}")
        
        print()
    
    # Final verdict
    print(f"{'='*60}")
    verdict = '✅ PASS — Script đạt yêu cầu' if all_pass else '❌ FAIL — Cần sửa lỗi'
    print(f"  VERDICT: {verdict}")
    print(f"  Tổng lỗi: {total_issues} ({len([i for r in results for i in r.get('issues',[]) if i['severity']=='HIGH'])} HIGH)")
    print(f"{'='*60}\n")
    
    return all_pass


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    filepath = sys.argv[1]
    
    # Parse optional --check flag
    check_filter = None
    if '--check' in sys.argv:
        idx = sys.argv.index('--check')
        if idx + 1 < len(sys.argv):
            check_filter = sys.argv[idx + 1].lower()
    
    # Read file
    path = Path(filepath)
    if not path.exists():
        print(f"❌ File không tồn tại: {filepath}")
        sys.exit(1)
    
    content = path.read_text(encoding='utf-8')
    
    # Run checks
    results = []
    
    checks = {
        'latex': check_latex,
        'words': count_words,
        'terminology': check_terminology,
        'structure': check_structure,
    }
    
    if check_filter:
        if check_filter in checks:
            results.append(checks[check_filter](content))
        else:
            print(f"❌ Check không hợp lệ: {check_filter}")
            print(f"   Các check có sẵn: {', '.join(checks.keys())}")
            sys.exit(1)
    else:
        for check_fn in checks.values():
            results.append(check_fn(content))
    
    # Print report
    all_pass = print_report(results, filepath)
    
    sys.exit(0 if all_pass else 1)


if __name__ == '__main__':
    main()
