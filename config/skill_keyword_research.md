# Skill: YouTube Keyword Research & Trend Analysis

## Description
Specialized skill for researching and analyzing trending keywords on YouTube, Google, and TikTok in the high school Physics domain. Unlike `web_search_trends` (which finds general real-world examples), this skill focuses 100% on **SEO and student search behavior**.

---

## When to Use
- **Step 2** (Planning & Research) — before writing scripts.
- **Step 5** (Output Packaging) — when generating `metadata.md`.

---

## Execution Procedure

### 1. Analyze Search Intent
For each lesson, identify the student's search intent:
- **Informational**: "what is inertia", "Newton's laws explained"
- **Problem-solving**: "grade 10 physics exercises", "how to solve F=ma problems"
- **Curiosity**: "why do you fall when the bus brakes", "physics in Marvel"
- **Exam-prep**: "grade 10 physics formulas chapter 1", "grade 10 physics exam questions"

### 2. Keyword Research
Find search trends across multiple sources:
- **YouTube Search Suggest**: Type the core keyword → record auto-complete suggestions.
- **Google Trends**: Compare search volume for different keyword variations.
- **TikTok/Reels**: Trending hashtags related to physics and education.
- **Competitors**: Check the most popular videos from Vietnamese physics channels.

### 3. Categorize Keywords

| Type | Description | Example |
|---|---|---|
| **Primary** | Main keyword, high search volume | "quán tính là gì" |
| **Secondary** | Supporting long-tail keywords | "tại sao ngã khi xe phanh gấp vật lí" |
| **Trending** | Highly seasonal or viral topics | "vật lí trong Oppenheimer" |
| **Competitor** | Keywords competitors are ranking for | "vật lí 10 bài 5 dễ hiểu" |

### 4. Output Format
Integrate research results directly into `metadata.md`:

**In `metadata.md`:**
```markdown
# Metadata — [Lesson Title]

## Title Options
1. 🎯 **SEO-first**: [Title with primary keyword at the beginning]
2. 🔥 **Viral hook**: [Curiosity-driven question title]
3. 😱 **Controlled clickbait**: [Attention-grabbing but scientifically accurate title]
4. 📚 **Exam-focused**: [Targeting exam-prep searches]
5. 🎬 **Pop culture**: [Movie/game/trend reference title]

## SEO Keywords
- **Primary**: [Main keyword]
- **Secondary**: [3-5 supporting keywords]
- **Trending**: [Viral keywords]
- **Tags**: [10-15 tags for YouTube indexing]
- **Description keywords**: [Keywords to weave into the video description]
```

---

## Important Guidelines
- Prioritize **Vietnamese** keywords (since the target audience is Vietnamese students).
- Keywords must be integrated **naturally** without keyword stuffing.
- Update seasonal trends: beginning of the school year (September), exam season (April-May), summer (June-July).
- Cross-reference with `key_concepts` and `real_world_hooks` in the task input.
