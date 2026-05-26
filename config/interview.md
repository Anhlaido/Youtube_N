# 🎤 Pre-production Interview — Pre-scripting Interview

> The system asks the user these questions **before starting to write any video script**.
> Answering all questions is not mandatory — but more information ensures the script fits the user's intent.

---

## Mandatory Questions (Must Answer)

### 1. 🎯 Video Goal
> After watching, what should the student understand or be able to do?
> *(Example: "Understand velocity, distinguish between speed and velocity, plot an x-t graph")*

### 2. 👤 Specific Target Audience
> Exactly who is this video targeting?
> - [ ] Grade 10 students starting out (no prior knowledge)
> - [ ] Students reviewing (already learned, need structural review)
> - [ ] Students preparing for exams (needs to be highly focused, fast-paced, and concise)
> - [ ] Other: ___

### 3. ⏱️ Target Duration
> How long should the video be?
> *(Suggestion: 25-30 minutes — deep-dive, favored by YouTube's recommendation algorithm)*

---

## Optional Questions (Recommended)

### 4. 💡 Hook Concept
> Do you have a hook idea or opening scene in mind?
> *(Example: "Start with a traffic accident clip", "Begin with a question about GPS", or "Let the AI choose")*

### 5. 🔑 Core Concepts to Highlight
> Which concepts are the most important and need deep explanations?
> *(Example: "Focus on distinguishing speed vs. velocity, many students mix these up")*

### 6. 🚫 Content to Avoid
> Is there anything you DO NOT want to appear in the video?
> *(Example: "No math problem-solving in this video", "Do not mention circular motion", "Avoid violent examples")*

### 7. 🎬 Visual Concepts
> Do you have any specific ideas for images or animations?
> *(Example: "Want an animation of cars driving on a road", "Use real clips of cars passing by")*

### 8. 🔗 Video Linking (Prev/Next)
> What video does this follow, and what will the next video be?
> *(Helps create appropriate cliffhangers/teasers at the CTA step)*

### 9. 📝 Special Notes
> Any other special requests?
> *(Example: "Mention last year's exam question on this topic", "Compare with the old curriculum format")*

---

## How to Use

### When the user answers fully:
The system saves the answers into the **`notes` and `user_brief`** fields of the task's JSON configuration, then launches the pipeline.

### When the user provides minimal answers (only the 3 mandatory questions):
The system uses the default task JSON + ground truth knowledge to automatically fill in the missing details.

### When the user says "tự làm" or "do it yourself":
Skip the interview step and run the pipeline directly using the default task JSON.

---

## Post-Interview Output

The interview results are compiled into a `creative_brief.md` file in the task's output directory:

```markdown
# Creative Brief — [Lesson Title]

## Goal
- [From Q1]

## Target Audience
- [From Q2]

## Target Duration
- [From Q3]

## Hook Concept
- [From Q4 or "AI Choice"]

## Core Focus
- [From Q5]

## Content to Avoid
- [From Q6]

## Visual Concept
- [From Q7]

## Video Connections
- Previous: [From Q8]
- Next: [From Q8]

## Special Notes
- [From Q9]
```
