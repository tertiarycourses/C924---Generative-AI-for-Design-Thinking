# Lab 2 — Write Effective Design Prompts and Apply Responsible, Human-in-the-Loop AI

**Topic 01:** Foundations of Design Thinking and Generative AI  |  **Day 1**  |  **Approx. 60 min**  |  **Course:** Generative AI for Design Thinking (C924)

## Scenario

Meridian Community Health is a fictional neighbourhood clinic. Patients love the caring staff but are frustrated by the visit experience: booking an appointment is confusing and slow, the waiting room is crowded and it is never clear how long the wait will be, consultations feel rushed, and many patients leave unsure of their follow-up care. Meridian's small improvement team wants to redesign the end-to-end patient experience — book, arrive and wait, consult, and follow-up — in a human-centred way, and has asked you to run the project using Design Thinking with generative AI. Across this course you take the challenge through all five stages — Empathise, Define, Ideate, Prototype and Test — and on into storytelling, an AI-accelerated design sprint and delivery, assembling a Meridian Design Thinking Playbook. A challenge brief and sample inputs (patient reviews, survey responses and usability feedback) are supplied in labs/reference-pack/. Use this scenario only if you cannot use a real, non-confidential challenge of your own; your own challenge is always welcome.

## Goal

Learn the structured design-prompt pattern (role, context, task, format, constraints), turn a weak prompt into a strong one, build a small reusable prompt library, and write a responsible, human-in-the-loop AI checklist you apply to every output for the rest of the course.

## What you'll build

A weak-vs-structured prompt example that shows the difference, a reusable structured design-prompt template with marked slots, a small prompt library for recurring design tasks, and a one-page responsible, human-in-the-loop AI checklist — all saved in your playbook.

**Tools and techniques:** ChatGPT / Claude / Gemini, the structured prompt pattern (role, context, task, format, constraints), a reusable prompt template, a responsible-AI checklist

## Prerequisites

- Completed Lab 1 (your AI toolkit is set up and you have captured the challenge brief).
- Your Meridian-Design-Thinking-Playbook folder and the supplied Meridian challenge brief (labs/reference-pack/) open.

## Steps

### Step 1

Feel the difference structure makes. First send the vague version ('How can AI help with design thinking for a clinic?') to an assistant, then send the structured version below, and compare how much more usable the second draft is.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
You are an experienced service designer. CONTEXT: we are redesigning the patient experience at Meridian, a neighbourhood clinic; patients find booking confusing, waits unclear, consults rushed and follow-up forgotten. TASK: list the five Design Thinking stages and, for each, name one specific way a generative AI tool could help us on this clinic challenge. FORMAT: a table with columns Stage, How AI helps, What a human must still own. CONSTRAINTS: be concrete to this clinic; do not invent facts about Meridian beyond the brief.
```

### Step 2

Save a reusable prompt template with clearly marked slots so you can reuse it in every later lab: [ROLE], [CONTEXT], [TASK], [FORMAT], [CONSTRAINTS]. Ask the assistant to give you a clean blank template, then save it in your folder.

### Step 3

Build a small prompt library. Ask the assistant to help you draft reusable templates for the recurring design-thinking tasks you will meet in this course. Paste the prompt below, then save the library.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
Using the pattern ROLE / CONTEXT / TASK / FORMAT / CONSTRAINTS with [square-bracket] slots, draft 5 reusable prompt templates for these recurring design-thinking tasks: (1) sentiment analysis of user feedback, (2) building an empathy map, (3) brainstorming ideas from a How-Might-We question, (4) drafting a usability test plan, and (5) writing an executive summary. Keep each template short and clearly slotted.
```

### Step 4

Compare across tools if you can. Run your structured Step 1 prompt in a second assistant and note which gave the more useful, more grounded draft and any differences in tone or format. If you only have one, note its strengths for design work.

### Step 5

Write a short responsible, human-in-the-loop AI checklist to apply to every output for the rest of the course: protect personal and patient data (never paste real records), check every AI insight and persona against real people, watch for bias and invented detail, and be transparent about AI assistance. Save it as a page of your playbook.

### Step 6

Save the weak-vs-structured example, your prompt template, your prompt library and your responsible-AI checklist together. Keep the checklist open beside you for every later lab.

## Test it

You have a weak-vs-structured prompt example that clearly shows the difference, a reusable structured design-prompt template with marked slots, a small prompt library of 4-5 templates for the recurring tasks, and a one-page responsible, human-in-the-loop AI checklist — all saved in your playbook.

## Troubleshooting

- **The structured prompt still gives a generic answer.** Make the context slot more specific to Meridian and tighten the constraints; vague context is the usual cause.
- **The template has no clear slots.** Ask the assistant to mark every variable part with [SQUARE BRACKETS] so anyone can reuse it without rewriting it.
- **Unsure what counts as sensitive data.** Treat anything that identifies a real person, a patient, a credential or proprietary material as off-limits for a public assistant — when in doubt, leave it out.

## Challenge

Rewrite the structured prompt for a completely different challenge of your own (not a clinic) using the same five slots, proving the template travels beyond Meridian.

## Reflection

LO2 — In your own words: Write effective prompts for innovation and apply responsible, human-in-the-loop AI practice to every stage of the process?

## Deliverable

Keep your prompt library and one-page responsible-AI checklist open beside you for every remaining lab — they are the craft and the discipline the whole course relies on.

---

*Generative AI for Design Thinking (C924) · C924 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
