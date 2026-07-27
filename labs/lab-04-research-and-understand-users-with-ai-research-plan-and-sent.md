# Lab 4 — Research and Understand Users with AI — Research Plan and Sentiment Analysis

**Topic 02:** Empathise and Define with AI  |  **Day 1**  |  **Approx. 60 min**  |  **Course:** Generative AI for Design Thinking (C924)

## Scenario

Meridian Community Health is a fictional neighbourhood clinic. Patients love the caring staff but are frustrated by the visit experience: booking an appointment is confusing and slow, the waiting room is crowded and it is never clear how long the wait will be, consultations feel rushed, and many patients leave unsure of their follow-up care. Meridian's small improvement team wants to redesign the end-to-end patient experience — book, arrive and wait, consult, and follow-up — in a human-centred way, and has asked you to run the project using Design Thinking with generative AI. Across this course you take the challenge through all five stages — Empathise, Define, Ideate, Prototype and Test — and on into storytelling, an AI-accelerated design sprint and delivery, assembling a Meridian Design Thinking Playbook. A challenge brief and sample inputs (patient reviews, survey responses and usability feedback) are supplied in labs/reference-pack/. Use this scenario only if you cannot use a real, non-confidential challenge of your own; your own challenge is always welcome.

## Goal

Run the first half of the Empathise stage with AI: draft a user-research plan and an interview discussion guide, then run sentiment analysis on the supplied patient reviews and survey responses to surface what patients love and what frustrates them, grouped by stage of the visit.

## What you'll build

A user-research plan and a 20-minute patient interview discussion guide (open, non-leading questions), and a sentiment analysis of the supplied reviews and survey responses — overall sentiment, main emotions, what patients love, top frustrations grouped by visit stage, and the most telling verbatim quotes — sanity-checked against the raw text.

**Tools and techniques:** ChatGPT / Claude / Gemini, the supplied Meridian patient reviews and survey responses (labs/reference-pack/), your Lab 2 prompt library, sentiment-analysis prompting, an interview-guide structure

## Prerequisites

- Completed Lab 3 (you have a framed challenge and an opportunity map).
- The supplied Meridian patient reviews and survey responses open (labs/reference-pack/), and Your responsible-AI checklist and prompt library from Lab 2 open beside you.

## Steps

### Step 1

Draft the research plan and interview guide. Ask your assistant to prepare an interview discussion guide for patients about their visit experience. Paste the prompt below.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
You are a UX researcher. We are redesigning the patient experience at Meridian, a neighbourhood clinic (booking, waiting, consult, follow-up). Draft a 20-minute patient interview discussion guide: a warm-up, 6-8 open, non-leading questions that explore each part of the visit and the feelings around it, and a wrap-up. Avoid leading questions and yes/no questions. Add three tips for interviewing with empathy.
```

### Step 2

Run sentiment analysis on real voice. Open the supplied reviews and survey responses (labs/reference-pack/meridian-patient-reviews.md) and paste them into the prompt below to classify sentiment and surface themes.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
You are analysing patient feedback. Here are patient reviews and open-ended survey responses for Meridian clinic: <PASTE THE REVIEWS AND RESPONSES>. Analyse them: (1) overall sentiment split (positive / neutral / negative) with an approximate proportion, (2) the main emotions expressed, (3) the top things patients love, (4) the top frustrations, grouped by stage of the visit (booking, waiting, consult, follow-up), and (5) three of the most telling verbatim quotes. Note where the sample is too small to be confident.
```

### Step 3

Sanity-check the analysis against the raw text yourself. Read a handful of the reviews and confirm the AI's sentiment and themes actually match what people wrote — correct anything the AI over-stated or invented. This is the human-in-the-loop step.

### Step 4

Deepen one theme. Pick the single strongest frustration and ask the assistant to pull every supporting quote and phrase for it, so you understand it fully before you build an empathy map. Paste the prompt below.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
From the same feedback, focus on this frustration: <NAME THE FRUSTRATION>. List every review or response that touches it, the exact words patients used, which visit stage it sits in, and which patient groups seem most affected. Flag where the evidence is thin.
```

### Step 5

Save the research plan, interview guide and sentiment analysis as the first part of the Empathise section of your playbook. Note one line on the single strongest patient frustration and which patient group feels it most.

## Test it

You have an empathy-led interview guide (open, non-leading questions) and a sentiment analysis of the supplied feedback — overall sentiment, emotions, what patients love, frustrations grouped by visit stage and verbatim quotes — that you have checked against the raw text, with the strongest frustration identified, all saved in your playbook.

## Troubleshooting

- **The sentiment analysis over-states a trend.** Sample sizes here are small — tell the AI to flag low-confidence findings, and read a few raw reviews yourself to confirm.
- **The AI invents a quote or a fact.** It may only use the supplied text — re-prompt with 'use only what the feedback says' and correct anything not supported by a real review.
- **The themes are too generic.** Force the AI to group frustrations by visit stage (booking, waiting, consult, follow-up) and to attach the evidence for each.

## Challenge

Take one visit stage and predict what a real 20-minute patient interview would add beyond what the reviews already tell you — the gap is why you still talk to real people.

## Reflection

LO4 — In your own words: Run the Empathise stage with AI — conduct AI-assisted user research and sentiment analysis, and build an empathy map and personas grounded in real feedback?

## Deliverable

Keep the interview guide and the sentiment analysis (with the strongest frustration identified) as the first part of the Empathise section of your playbook.

---

*Generative AI for Design Thinking (C924) · C924 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
