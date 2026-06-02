# 🎬 Drafting Protocol: Segment-by-Segment Multi-turn Execution

This protocol is used by the Creator Agent to guarantee that kịch bản (scripts) reach the targeted length of **25-30 minutes (3,750 - 4,500 words)** with rich explanations, concrete physics details, and high-retention engagement, without running into LLM output token limits.

## The Token Limitation Challenge
When an LLM attempts to generate a 4,000-word script in a single turn, it naturally abbreviates explanations, compresses segments to ~200 words each, or gets truncated due to output token limits.

## 🛠️ The Multi-Turn Solution: Segment-by-Segment Drafting

Instead of writing the whole script at once, the Creator Agent must execute the draft in **3 separate turns** (or stages), presenting each stage to the system/user before proceeding:

### 🔄 STAGE 1: The Hook, Setup & Early Body (Target: ~1,500 words)
Write the following sections in full detail:
1. **[HOOK]** (0-30s | ~70 words) - Must open at least 2 curiosity loops.
2. **[SETUP]** (30s-1:30 | ~150 words) - Channel intro (Kênh Vật Lí và Cuộc sống) and 5-7 segment roadmap.
3. **[BODY] Segment 1** (3-5 mins | ~500-600 words) - Basic concept, 🎬 Visual, ❓ Engagement, 🔗 Bridge.
4. **[RE-HOOK 1]** (~Minute 5)
5. **[BODY] Segment 2** (3-5 mins | ~600-750 words) - Advanced concept, formulas (LaTeX), numerical example, 🎬 Visual, ❓ Engagement, 🔗 Bridge.
6. **[RE-HOOK 2]** (~Minute 10)

*Wait for system/user acknowledgment (e.g. "Continue drafting Stage 2") before writing.*

### 🔄 STAGE 2: Deep Dive & Application (Target: ~1,500 words)
Write the following sections:
7. **[BODY] Segment 3** (3-5 mins | ~600-750 words) - Misconception debunk (grounded in `misconceptions.md`), 🎬 Visual, ❓ Engagement, 🔗 Bridge.
8. **[RE-HOOK 3]** (~Minute 15)
9. **[BODY] Segment 4** (3-5 mins | ~600-750 words) - Real-world application/exercise solving, 🎬 Visual, ❓ Engagement, 🔗 Bridge.
10. **[RE-HOOK 4]** (~Minute 20)

*Wait for system/user acknowledgment before writing.*

### 🔄 STAGE 3: Big Payoff & Outro (Target: ~1,000 words)
Write the remaining sections:
11. **[BODY] Segment 5** (3-5 mins | ~600-750 words) - Big payoff, answer open curiosity loops, 🎬 Visual, ❓ Engagement.
12. **[RECAP]** (30-60s | ~150 words) - Summary of 3-5 takeaways.
13. **[CTA]** (15-30s | ~70 words) - Link-Curiosity-Promise format.
14. **[PRODUCTION NOTES]** - The timestamp table with VFX, Visual, and Audio notes.

---

## ⚡ Expansion Rules for Segment Writers
To maintain length and value:
* **Deepen Analogies**: Instead of saying "Imagine a car on a road", describe the scene: the friction of tires on wet asphalt in Hanoi, the reaction time of a driver seeing a red light, and draw a comparison with slides or game controls.
* **Math Detour**: Dedicate 150 words to walking through a numerical example step-by-step.
* **Concept Grounding**: Explain the physical meaning of every variable in the formulas.
