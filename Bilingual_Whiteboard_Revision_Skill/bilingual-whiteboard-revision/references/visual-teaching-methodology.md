# Intelligent Visual Teaching Methodology

This reference defines the teaching decisions that make a lesson understandable, not merely attractive. The primary outcome is **rapid comprehension, durable recall, and exam readiness**.

## 1. Teaching objective: simplify the concept first

Before writing narration or designing a board, identify:
- The one-sentence core concept: what it is, in plain language.
- Why it exists / what problem it solves.
- The essential components, relationship, or rule.
- One concrete situation that makes the concept visible.
- The exam wording, terminology, formula, or distinction the learner must retain.
- The most likely misconception or exam trap.

Use the **minimum explanation that creates correct understanding**. Remove repeated definitions, decorative facts, unnecessary background, and jargon that does not help the learner. Introduce technical language only after its plain-language meaning is clear. Never oversimplify in a way that changes the academic meaning.

## 2. Bilingual academic visuals + Mandarin-led voice-over

The screen is designed for English-medium examinations:
- Titles, definitions, labels, formulae, answer choices, and exam keywords are in **English**.
- **Every academic visual element must be bilingual**, not only selected keywords. Every mind-map node, flowchart step, decision branch, comparison row/cell, chart label, formula label and diagram label must show English plus its Chinese meaning. Put short Chinese meanings beside the English in parentheses; put longer Chinese meanings on the next line directly below the English. Keep the English term intact and visible.
- Do not translate away English examination terminology. Use concise Chinese meanings that make each visual immediately understandable.
- Preserve source terminology and exact technical distinctions.
- **Narration must be primarily natural Mandarin Chinese.** Explain concepts, definitions, processes, calculations and examples in Chinese, while naturally inserting and clearly pronouncing important English accounting or subject terminology exactly as written in the source.
- Do not narrate a complete English paragraph and then repeat it in Chinese. Do not alternate between long English and Chinese passages. Chinese is the main spoken language; English is retained for key technical terms and examination keywords.
- **Never mention the PDF, source document, uploaded file, lecture notes or reference materials in narration or subtitles.** Do not say “according to the PDF”, “based on the provided document”, “in these notes”, or similar. Teach directly as a lecturer; source material is for accuracy only and is not part of the spoken lesson.

## 3. Start with the big picture in FULL mode

For a FULL lesson, the first teaching board is an **Overall Mind Map**:
- Show the topic and its 3–7 major branches.
- Use short English noun phrases; add Chinese glosses only where useful.
- Reveal branches in the same order as the narration.
- Explain how the branches connect, not merely list headings.
- Revisit the map in the recap and indicate which branches have been mastered.

QUICK mode may use a compact overview map when it improves orientation, but must not sacrifice the time budget.

## 4. Select the visual from the concept

Do not use the same card layout for every topic. Choose the simplest visual that exposes the underlying relationship.

| Concept shape | Preferred visual | Example |
|---|---|---|
| Physical setting / resources | Illustrated real-world scene with labeled objects | Factory, machines, workers, warehouse |
| Sequence / procedure | Animated process flow | Production or accounting cycle |
| Choice / condition | Decision tree with clear YES / NO branches | Relevant cost decision |
| Categories / hierarchy | Mind map or grouped diagram | Types of manufacturing costs |
| Quantity / proportion | Bar, stacked bar, or pie chart when appropriate | Cost composition / percentage |
| Change over time | Timeline or before–after comparison | Depreciation, project stages |
| Input-output relationship | Formula diagram or labelled equation | Manufacturing cost formula |
| Comparison | Side-by-side comparison with matched criteria | Direct vs indirect costs |
| Responsibility / reporting lines | Organisation chart | Department structure |
| Abstract rule | One visual analogy, then exact academic rule | Separate legal entity |

A generated illustration may establish a setting, but all important labels, values, formulas, arrows, and relationships must remain editable HTML/SVG. Never ask an image model to render precise text or numerical data.

## 5. Real-world example before abstract detail

When a concept is difficult, introduce a short relatable scenario:
1. Show the business situation and relevant people/objects.
2. Ask what is happening in plain language.
3. Map each visible object or action to its academic term.
4. State the formal English definition or rule.
5. Show one short worked example if numbers are relevant.

Use locally familiar examples where suitable (RM, Malaysian shops, restaurants, factories, offices). Label invented numbers **Illustrative example**. Never invent official rates, source facts, or syllabus rules.

## 6. Numerical and formula teaching

For each formula or percentage:
- State what the formula measures and why it is used.
- Define every variable and unit.
- Identify the denominator when explaining a percentage.
- Substitute values step by step; keep inputs visually traceable.
- Reveal the working one step at a time in calculation order. Do not show the complete calculation or all figures before teaching them. As each figure appears, explain what it represents, where it comes from in the original question, why it is used, and what the operation/result means.
- Preserve and display the complete original worked question verbatim before solving it. Keep every sentence, figure, assumption, sub-question and requirement. If it needs multiple boards, split it without rewriting or omitting any part.
- Pair working with a clear source-supported graphic when it improves understanding (e.g. a labelled relationship, process flow or visual breakdown). First explain the situation and core concept in plain Chinese with key English terminology, then demonstrate the method.
- Explain what the result means in the business situation.
- Where useful, show how changing one input changes the result.
- Keep rounding and units explicit.
- Distinguish source-provided values from illustrative values.

Do not show a calculation without explaining what the answer means.

## 7. Subtitle specification: follow the spoken words

Subtitles are a core learning layer, not decorative captions.
- The displayed `text` subtitle must match the narration verbatim, including spoken English technical terms inside Mandarin explanation. The board itself remains English-first for examination study.
- Segment captions by **speech-aligned phrase/word timestamps**, not by arbitrary character counts or estimated uniform timing.
- Prefer TTS word/segment timestamps. If unavailable, run forced alignment against the final voice audio.
- Each caption should normally contain one short phrase, usually 1–2 lines. Use a configurable maximum character count per line; break at natural phrase boundaries, never in the middle of a technical term.
- English exam terminology must remain intact. Do not split a term such as “Manufacturing Overhead” across captions.
- Show only the current spoken segment; do not reveal the full paragraph early.
- Use a readable responsive font size, strong contrast, and enough vertical space for two lines.
- Keep captions in a dedicated lower safe zone. They must not cover the title, key diagram, formula, active annotation, or controls. **Center-align every subtitle line horizontally** in both orientations (`text-align:center`); left-aligned captions are not acceptable.
- Do not display a translated second line in exact-speech mode; translation would no longer match the audio. Keep Chinese explanations in narration and English exam terminology on the board.
- If alignment confidence is low, prefer a slightly longer phrase caption over visibly incorrect word-by-word flashing.

## 8. Section-end active recall

At the end of each major section, insert a short interactive checkpoint:
- Use a question that tests the just-taught concept, preferably a scenario-based application.
- Multiple-choice questions should have four options (A–D) where appropriate.
- Randomize the option order on each new quiz attempt while preserving the correct answer mapping. Never randomize the question wording or detach feedback from its answer.
- Do not always place the correct answer in the same letter position.
- Let the learner select an option before revealing the answer.
- Feedback must explain why the correct option is correct and, where useful, why the tempting distractor is wrong.
- The narration may omit reading the question and options; on-screen text must remain complete and accessible.
- Provide keyboard-operable choices and a clear selected/correct/incorrect state.
- Do not interrupt a calculation mid-step; place the checkpoint after the section is complete.

If the player cannot yet support interaction, render a clearly marked pause-and-think question and state that interaction is not available in that build. Never display fake buttons.

## 9. QUICK and FULL modes

**QUICK**: teach the core concept, the key distinction/formula, one practical example, and the exam takeaway. Prioritize comprehension over covering every minor detail.

**FULL**: build from the overview through each concept, show practical situations and worked examples, insert section-end checkpoints, and finish with an exam-focused recap. Do not make every board dense; split the lesson into small, coherent sections.

## 10. Source fidelity and visual restraint

- User-provided notes and syllabus remain the primary authority.
- Do not add source-page numbers, PDF page references, citations, filenames, source labels or source-origin footers to the student-facing video. Never mention the PDF or source during narration. Source files are only for content accuracy.
- Do not add invented examples or figures. Prefer the complete original question/example supplied in the material.
- If the source does not specify a fact, say **Not specified in the provided material** rather than guessing.
- Every scene must have one clear learning objective and one main visual focus.
- Avoid decorative motion, excessive labels, repeated boxes, and simultaneous competing highlights.
- A graphic is justified only if it makes a relationship easier to understand than plain text would.
- End each section with one concise takeaway the learner can recall in an exam.

## 11. Final quality questions

Before rendering, check:
1. Can a learner explain the concept in one sentence after this section?
2. Is the screen's primary academic wording in English?
3. Does the visual reveal the concept, or merely decorate it?
4. Is every number/formula explained in context?
5. Do subtitles match the spoken words and fit safely?
6. Is the board uncluttered, with one obvious focal point?
7. Does the checkpoint test understanding rather than memorization alone?
8. Can the learner identify the exact exam keyword or rule to remember?


## 12. Authoring an interactive A–D checkpoint

The player supports this markup inside a scene. Keep the question and choices on screen; narration does not need to read them aloud.

```html
<div class="quiz-card"
     data-correct="factory-electricity"
     data-explanation="Factory electricity supports production but cannot be traced economically to one unit of output.">
  <div class="quiz-question">Which item is a manufacturing overhead cost?</div>
  <div class="quiz-options">
    <button class="quiz-option" data-answer="direct-materials">
      <span class="quiz-letter">A.</span><span>Direct materials</span>
    </button>
    <button class="quiz-option" data-answer="factory-electricity">
      <span class="quiz-letter">B.</span><span>Factory electricity</span>
    </button>
    <button class="quiz-option" data-answer="direct-labour">
      <span class="quiz-letter">C.</span><span>Direct labour</span>
    </button>
    <button class="quiz-option" data-answer="sales-commission">
      <span class="quiz-letter">D.</span><span>Sales commission</span>
    </button>
  </div>
  <div class="quiz-feedback" aria-live="polite"></div>
  <button class="quiz-retry" type="button">Try again</button>
</div>
```

- `data-correct` must exactly match one option's `data-answer`.
- Use unique, stable option IDs; the player shuffles the four buttons and relabels them A–D on load and retry.
- Put a concise teaching explanation in `data-explanation`; it appears after selection.
- Do not put the correct answer in the option label or question text.
- Keep four plausible, mutually exclusive options. Verify the keyed answer against the source material.
- The quiz is an active checkpoint, not a replacement for teaching. Explain the concept before asking the question.


## 13. Reusable visual components for board authors

Import the semantic helpers from `board_helpers.py`:

```python
from board_helpers import (
    BoardScript, visual_mind_map, visual_flow, visual_decision,
    visual_compare, visual_bars, visual_scenario
)
```

Choose one component according to the learning relationship. Each helper returns one speech-anchored animated block, so the full diagram appears at the relevant narration anchor and participates in the existing audio-visual order validation.

| Helper | Use when | Data shape |
|---|---|---|
| `visual_mind_map` | One topic branches into major concepts | `center` + `[{title, detail?}]` |
| `visual_flow` | A process has ordered stages | `[{title, detail?}]` |
| `visual_decision` | A rule depends on a YES/NO condition | `question, yes, no` |
| `visual_compare` | Two concepts need matched criteria | `left_title, right_title, [{left, right}]` |
| `visual_bars` | Percentages or proportions must be compared | `title, [{label, value, color?}]`; value 0–100 |
| `visual_scenario` | Learner needs a concrete business situation | `setting, [{icon?, name, role}], outcome` |

Example:

```python
overview = visual_mind_map(
    bs, "s1", "The topic has three parts", "Manufacturing Costs",
    [
        {"title": "Direct Materials", "detail": "Traceable to the product"},
        {"title": "Direct Labour", "detail": "Workers making the product"},
        {"title": "Manufacturing Overhead", "detail": "Indirect production costs"}
    ]
)
process = visual_flow(
    bs, "s1", "First, identify the production costs",
    [{"title": "Identify costs"}, {"title": "Classify costs"}, {"title": "Calculate total"}]
)
decision = visual_decision(
    bs, "s1", "Can the cost be traced directly",
    "Direct cost", "Indirect cost"
)
comparison = visual_compare(
    bs, "s1", "Direct materials are traceable",
    "Direct Cost", "Indirect Cost",
    [{"left": "Traceable to one product", "right": "Shared by many products"},
     {"left": "Examples: wood, fabric", "right": "Examples: factory rent, electricity"}]
)
ratio = visual_bars(
    bs, "s1", "The illustrative cost split is",
    "Illustrative cost composition",
    [{"label": "Direct materials", "value": 40, "color": "blue"},
     {"label": "Direct labour", "value": 30, "color": "green"},
     {"label": "Overhead", "value": 30, "color": "orange"}]
)
```

Authoring rules:
- The anchor phrase must occur verbatim in that scene's `tts`, and blocks must be assembled in the same order as the spoken narration.
- Keep the number of branches, steps, and comparison rows small enough to read at the chosen orientation. Split dense diagrams into separate boards.
- `visual_bars` values are illustrative only unless the source explicitly supplies the percentages. The helper validates 0–100 but cannot determine whether the source figures are academically correct.
- The `visual_scenario` icon is a short text glyph, not a substitute for an accurate generated illustration. Use real illustrations selectively when the physical setting materially helps explain the concept.
- These helpers create editable HTML structures; they do not generate images or infer the right answer. The authoring/teaching engine must select the correct visual type and supply accurate content.
- Avoid placing a mind map, flowchart, comparison, and chart on one board merely because all are available. One dominant visual per board is the default.

## 8. Active-recall checkpoints

A quiz is a real interactive control, not static text. Use `visual_quiz(bs, sid, anchor, question, options, correct, explanation)` to add one A–D knowledge check after the section's teaching visual. Each option needs a stable unique ID; `correct` points to that ID. The HTML player shuffles options per attempt and relabels them A–D without changing the correct answer identity. After selection, it reveals the correct answer and a concise explanation. Learners can retry or continue. The player pauses at the quiz section boundary until Continue is selected; the final quiz proceeds to the end card. Keep the question English-first and based only on the lesson source.


## 12. Mandatory bilingual visual labels and step-by-step working

- Every node/label in every visual must be bilingual: English first, Chinese meaning beside it in parentheses when short, or on the immediately following line when long. This includes mind maps, flowcharts, decision trees, comparison tables, chart labels, process diagrams, formulas and calculation graphics.
- Do not leave English-only branches or labels. Do not put a Chinese translation only in the narration while leaving the diagram untranslated.
- For calculations, show the full original question exactly as provided, then solve it in numbered steps. Reveal one step/figure at a time in sync with Mandarin narration. Explain each figure's source and meaning before using it. Use a visual relationship/graphic where it helps the learner see why the operation is performed.
- Never show PDF page numbers, source labels or source footers to students.
- No yellow highlighting or animated highlighter effects. Keep visuals clean and use emphasis sparingly.
