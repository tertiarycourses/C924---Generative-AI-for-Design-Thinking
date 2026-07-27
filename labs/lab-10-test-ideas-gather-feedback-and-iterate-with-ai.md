# Lab 10 — Test Ideas, Gather Feedback and Iterate with AI

**Topic 04:** Test, Story-tell and Deliver with AI  |  **Day 2**  |  **Approx. 60 min**  |  **Course:** Generative AI for Design Thinking (C924)

## Scenario

Meridian Community Health is a fictional neighbourhood clinic. Patients love the caring staff but are frustrated by the visit experience: booking an appointment is confusing and slow, the waiting room is crowded and it is never clear how long the wait will be, consultations feel rushed, and many patients leave unsure of their follow-up care. Meridian's small improvement team wants to redesign the end-to-end patient experience — book, arrive and wait, consult, and follow-up — in a human-centred way, and has asked you to run the project using Design Thinking with generative AI. Across this course you take the challenge through all five stages — Empathise, Define, Ideate, Prototype and Test — and on into storytelling, an AI-accelerated design sprint and delivery, assembling a Meridian Design Thinking Playbook. A challenge brief and sample inputs (patient reviews, survey responses and usability feedback) are supplied in labs/reference-pack/. Use this scenario only if you cannot use a real, non-confidential challenge of your own; your own challenge is always welcome.

## Goal

Run the Test stage with AI: draft a usability test plan and tasks for your prototype, generate A/B variations to compare, use AI to analyse feedback and predict likely outcomes as a signal, and decide what to iterate and which stage to loop back to.

## What you'll build

A usability test plan (learning goal, tasks, what to observe) for your prototype, two A/B variations of a key touchpoint, an AI analysis of usability feedback (patterns, severity, ranked fixes) with a clearly-labelled prediction signal, and a prioritised iteration list naming the stage to loop back to.

**Tools and techniques:** ChatGPT / Claude / Gemini for the test plan and analysis, an image or text tool for A/B variations, the supplied sample usability feedback (labs/reference-pack/), a usability-test structure, a feedback-analysis prompt

## Prerequisites

- Completed Lab 9 (you have a prototype and a riskiest assumption).
- The supplied sample usability feedback (labs/reference-pack/), or peers in the room to run a quick test with, and Your responsible-AI checklist and prompt library from Lab 2 open beside you.

## Steps

### Step 1

Draft the usability test plan. Focus it on the riskiest assumption from Lab 9. Paste the prompt below.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
You are a usability researcher. We are testing this prototype: <DESCRIBE YOUR PROTOTYPE>. Our riskiest assumption is: <PASTE YOUR RISKIEST ASSUMPTION>. Draft a lightweight usability test plan: the single learning goal, 3-4 realistic tasks to ask patients to attempt, what to observe for each (success, hesitation, errors, quotes), and 3 short post-task questions. Keep it runnable with 5 patients in a clinic waiting room.
```

### Step 2

Create A/B variations to compare. Generate two versions of your key touchpoint so the test has a real choice. Paste the prompt below (or produce two wireframe images).

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
Create two variations, A and B, of our clinic <TOUCHPOINT, e.g. waiting-time display>, differing in one clear way (for example: A shows an exact estimated minutes figure; B shows a simple position-in-queue and a calm status message). For each, describe the layout and the single hypothesis it tests. Then say what result would make us prefer A over B, or B over A.
```

### Step 3

Analyse feedback with AI. Use the supplied sample usability feedback (labs/reference-pack/meridian-usability-feedback.md), or run a 5-minute peer test in the room and use those notes. Paste it into the prompt below.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
Analyse this usability test feedback for our clinic prototype: <PASTE THE FEEDBACK OR YOUR PEER-TEST NOTES>. Give me: (1) the main patterns across participants, (2) each usability issue with a severity (blocker / major / minor) and the evidence, (3) what worked well, and (4) the top 3 changes to make next, ranked. Be honest where the sample is too small to conclude.
```

### Step 4

Ask for an outcome-prediction signal — and treat it as a signal only. Prompt the AI to predict which variation and which fix would most improve patient experience, and note explicitly that this must be confirmed with real testing.

Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):

```text
Based on the feedback and our two variations, predict which variation is likely to work better for our patients and which single change would most improve the experience, with your reasoning and confidence. Remind me clearly that this is a prediction to validate with real patients, not a conclusion.
```

### Step 5

Sanity-check against real people, then decide what to iterate. Confirm the AI's severity ratings and prediction match what a real patient would feel, then write the prioritised changes you would make and note which stage you would loop back to (often Empathise or Ideate).

### Step 6

Save the test plan, A/B variations, feedback analysis, prediction signal and iteration list as the Test section of your playbook. Note one line on what you would change first and why.

## Test it

You have a focused usability test plan, two A/B variations of a key touchpoint with a clear hypothesis each, an AI analysis of feedback (patterns, severity, ranked fixes) with a clearly-labelled prediction signal you sanity-checked, and a prioritised iteration list naming the stage to loop back to — all saved as the Test section of your playbook.

## Troubleshooting

- **The test plan tests everything.** Focus on the single riskiest assumption; 3-4 tasks and 5 users teach more than a sprawling script.
- **The A/B variations differ in too many ways.** Change one thing between A and B so you can attribute any difference; state the one hypothesis each tests.
- **The AI treats predictions as conclusions.** Insist the outcome prediction is a signal to validate with real patients, and sanity-check severity against how a real patient would feel.

## Challenge

Design how you would run this test with 5 real patients in a waiting room in under 30 minutes, including how you would stay unbiased and protect their privacy.

## Reflection

LO7 — In your own words: Run the Prototype and Test stages with AI — create rapid prototypes, plan usability testing, gather and analyse feedback, and iterate?

## Deliverable

Keep the test plan, A/B variations, feedback analysis, prediction signal and iteration list as the Test section of your playbook.

---

*Generative AI for Design Thinking (C924) · C924 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
