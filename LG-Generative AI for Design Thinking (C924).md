# Generative AI for Design Thinking (C924) — Learner Guide

**Course Code:** C924  |  **Conducted by:** Tertiary Infotech Academy Pte Ltd (UEN 201200696W)  |  **Version v1.0 · 27 July 2026**

## Contents

- [Introduction](#introduction)
- [Course Learning Outcomes](#course-learning-outcomes)
- [Before You Start — Preparation](#before-you-start--preparation)
- [Topic 01 — Foundations of Design Thinking and Generative AI  (25%)](#topic-01--foundations-of-design-thinking-and-generative-ai--25)
  - [Lab 1 — Set Up Your AI Design-Thinking Toolkit and Explore the Popular GenAI Tools](#lab-1--set-up-your-ai-design-thinking-toolkit-and-explore-the-popular-genai-tools)
  - [Lab 2 — Write Effective Design Prompts and Apply Responsible, Human-in-the-Loop AI](#lab-2--write-effective-design-prompts-and-apply-responsible-human-in-the-loop-ai)
  - [Lab 3 — Map the AI-Accelerated Design Thinking Process and Frame Your Challenge](#lab-3--map-the-ai-accelerated-design-thinking-process-and-frame-your-challenge)
- [Topic 02 — Empathise and Define with AI  (30%)](#topic-02--empathise-and-define-with-ai--30)
  - [Lab 4 — Research and Understand Users with AI — Research Plan and Sentiment Analysis](#lab-4--research-and-understand-users-with-ai--research-plan-and-sentiment-analysis)
  - [Lab 5 — Synthesise Insights into an Empathy Map and Personas](#lab-5--synthesise-insights-into-an-empathy-map-and-personas)
  - [Lab 6 — Define the Problem — Cluster Insights, Craft the Point-of-View and How-Might-We Questions](#lab-6--define-the-problem--cluster-insights-craft-the-point-of-view-and-how-might-we-questions)
- [Topic 03 — Ideate and Prototype with AI  (25%)](#topic-03--ideate-and-prototype-with-ai--25)
  - [Lab 7 — Generate Ideas at Scale with AI — Brainstorm, Perspectives and Remix](#lab-7--generate-ideas-at-scale-with-ai--brainstorm-perspectives-and-remix)
  - [Lab 8 — Select, Refine and Visualise Concepts with AI](#lab-8--select-refine-and-visualise-concepts-with-ai)
  - [Lab 9 — Create a Rapid Prototype — Storyboard, Wireframe and Service Blueprint](#lab-9--create-a-rapid-prototype--storyboard-wireframe-and-service-blueprint)
- [Topic 04 — Test, Story-tell and Deliver with AI  (20%)](#topic-04--test-story-tell-and-deliver-with-ai--20)
  - [Lab 10 — Test Ideas, Gather Feedback and Iterate with AI](#lab-10--test-ideas-gather-feedback-and-iterate-with-ai)
  - [Lab 11 — Craft a Compelling Story and Pitch with AI](#lab-11--craft-a-compelling-story-and-pitch-with-ai)
  - [Lab 12 — Run an AI-Accelerated Design Sprint, Measure Success and Assemble the Playbook](#lab-12--run-an-ai-accelerated-design-sprint-measure-success-and-assemble-the-playbook)
- [Wrap-Up](#wrap-up)
- [Next Steps](#next-steps)
- [Glossary](#glossary)


## Introduction

This Learner Guide accompanies the Generative AI for Design Thinking (C924) course, conducted by Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 12 hands-on labs, in the order you will run them across the two days, together with the concepts each lab depends on.

The labs build a single, connected deliverable — the Meridian Design Thinking Playbook, for a fictional neighbourhood clinic called Meridian Community Health that wants to redesign its frustrating patient experience. You start in Lab 1 by setting up ChatGPT, Claude, Gemini and an AI image tool as a design-thinking toolkit, then in every lab you take the challenge one stage further: writing effective design prompts and a responsible-AI checklist, mapping the AI-accelerated process and framing the challenge, running Empathise (AI research, sentiment analysis, an empathy map and personas) and Define (clustering, a point-of-view and How-Might-We questions), Ideate (generate at scale, score, select and visualise), Prototype (storyboard, wireframe, service blueprint) and Test (usability plan, A/B, feedback analysis and iteration), and finally crafting a compelling story and pitch, running an AI-accelerated design sprint and assembling and presenting the playbook. A Meridian challenge brief with sample inputs (patient reviews, survey responses and usability feedback) is supplied in labs/reference-pack/; you may substitute your own non-confidential challenge wherever you prefer.


## Course Learning Outcomes

- LO1: Explain how Design Thinking works in the age of AI, set up an AI design-thinking toolkit (ChatGPT, Claude, Gemini and an image generator), and understand the popular generative AI tools used for innovation.
- LO2: Write effective prompts for innovation and apply responsible, human-in-the-loop AI practice to every stage of the process.
- LO3: Map the AI-accelerated Design Thinking process, frame a human-centred challenge, and map where generative AI adds the most value across the five stages.
- LO4: Run the Empathise stage with AI — conduct AI-assisted user research and sentiment analysis, and build an empathy map and personas grounded in real feedback.
- LO5: Run the Define stage with AI — synthesise insights into themes, and craft a sharp point-of-view statement and How-Might-We questions.
- LO6: Run the Ideate stage with AI — generate ideas at scale, and select, refine and visualise the strongest concepts.
- LO7: Run the Prototype and Test stages with AI — create rapid prototypes, plan usability testing, gather and analyse feedback, and iterate.
- LO8: Story-tell and deliver with AI — craft compelling stories and pitches, run an AI-accelerated design sprint, and measure and embed AI-supported Design Thinking.


## Before You Start — Preparation

**What you need**

- A laptop (Windows or Mac) with a modern web browser (Chrome, Edge, Safari or Firefox) and a reliable internet connection — every generative feature runs in the cloud.
- Access to at least one, ideally all three, generative AI assistants: ChatGPT (chat.openai.com), Claude (claude.ai) and Gemini (gemini.google.com). A free account for each is enough to follow the labs; the trainer will confirm what is available.
- Access to an AI image tool for the concept visuals and wireframes in the Ideate and Prototype labs — the image generation built into ChatGPT, Gemini or Microsoft Copilot / Designer is enough; a dedicated tool (Adobe Firefly, Leonardo.Ai) also works.
- A signed-in account for each tool you will use, tested before Lab 1 with a simple 'hello' prompt so you know it responds.
- A place to keep your work — a documents folder or note-taking app — to save each reviewed AI output and prompt as a section of your Meridian Design Thinking Playbook.
- The supplied Meridian challenge brief and sample inputs (patient reviews, survey responses and usability feedback) in labs/reference-pack/ — or a few notes and sample inputs from your own non-confidential challenge to use instead.

**Verify your setup**

Before Lab 1, confirm you can open and sign in to at least one assistant and one image tool, send a simple prompt and get a reply, and that you have the Meridian challenge brief to hand. If anything is missing, tell the trainer.

```bash
Open chat.openai.com (ChatGPT) · claude.ai (Claude) · gemini.google.com (Gemini)  ·  sign in  ·  send "Hello, are you ready to help me with a design thinking project?"  ·  confirm a reply  ·  run one test image in your image tool
```

**Conventions used in every lab**

- Placeholders such as <YOUR CHALLENGE>, <PASTE REVIEWS> or <USER GROUP> are replaced with your own values before you send a prompt.
- Prompts to paste into ChatGPT, Claude or Gemini are shown in the 'Prompt to use' blocks — adapt the bracketed parts to your own challenge.
- Where a lab says 'any assistant', use whichever of the three you prefer; a few labs ask you to compare the same prompt across two tools or to use an image tool.
- Every lab ends with a 'Test it' step — an explicit check that the reviewed output meets the standard before you move on.
- Keep every reviewed output and prompt in one project folder (Meridian-Design-Thinking-Playbook) so your playbook stays together and consistent.


## Topic 01 — Foundations of Design Thinking and Generative AI  (25%)

Introduction to Design Thinking and Generative AI · Popular GenAI tools (ChatGPT, Claude, image generators) · Writing effective prompts for innovation · The AI-accelerated Design Thinking process

**Key concepts**

- Design Thinking in one view — Design Thinking is a human-centred, iterative way to solve problems by deeply understanding people, framing the right problem, generating many ideas, prototyping quickly and testing with real users; its five stages are Empathise, Define, Ideate, Prototype and Test, often drawn as a double diamond.
- Design Thinking in the age of AI — generative AI does not replace the human-centred mindset; it accelerates the work at every stage, turning hours of research, writing and drafting into minutes so the team spends more time with users, on judgement, and on decisions.
- Traits of a design thinker — empathy, curiosity, comfort with ambiguity, a bias to action and optimism; AI augments these by widening the options you can explore, surfacing patterns you might miss, and giving you a fast first draft to react to.
- How AI augments creativity — a generative AI assistant is a tireless brainstorming, drafting and analysis partner: it proposes more ideas, reframes problems, drafts personas and prototypes, and analyses feedback, so a small team can explore a far larger solution space.
- Popular GenAI tools for innovation — ChatGPT, Claude and Gemini are general-purpose chat assistants that turn a prompt into a draft; paired with an AI image generator (built into ChatGPT or Gemini, Microsoft Copilot/Designer, Adobe Firefly or Leonardo.Ai) they cover research, ideation and prototyping. The prompting and review skills transfer across all of them.
- Prompting is the core skill — a good design prompt gives the AI a role, the context (the challenge, the user, the stage), the exact task, the output format you want and any constraints; a vague ask gives a vague draft, a structured ask gives a usable one.
- The AI-accelerated Design Thinking process — you map the five stages and, for each, decide where AI's speed and breadth help most and where a human must stay in control; AI is layered onto the process, not swapped in for it.
- Human-AI collaboration — the best results pair human empathy and judgement with AI's speed and breadth; the human owns the challenge, the users and the decisions, while the AI drafts, suggests and analyses under review.
- Responsible, human-in-the-loop use — every AI output is a first draft to be checked for accuracy, fairness, bias and invented detail; you protect participants' personal data, never treat an AI persona as a real user, and validate every insight and idea with real people.


### Lab 1 — Set Up Your AI Design-Thinking Toolkit and Explore the Popular GenAI Tools

Learning outcome: Sign in to ChatGPT, Claude, Gemini and an AI image tool, explore how the popular generative AI tools differ on a design task, capture the Meridian challenge brief in your own words, and set up the playbook folder you use in every later lab..

Goal: This lab gets your toolkit ready and gives you a feel for the popular generative AI tools before any design work begins. You sign in to your chosen generative AI assistants (ChatGPT, Claude and Gemini) and confirm an AI image tool is ready, then give the same simple design task to each so you can see how they differ in tone, structure and usefulness for design work. You read the supplied Meridian challenge brief and capture it in your own words as a short design brief, and you note the strengths of each tool for the stages ahead. By the end you have a working toolkit, a first feel for ChatGPT, Claude, Gemini and image generation, a captured challenge brief, and a playbook folder to hold everything. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A ready toolkit (assistants and an image tool signed in and tested), a short written comparison of how ChatGPT, Claude and Gemini handled the same design task, a captured Meridian challenge brief in your own words, and a Meridian-Design-Thinking-Playbook folder — all saved together.   (Tools: ChatGPT (chat.openai.com), Claude (claude.ai), Gemini (gemini.google.com), an AI image tool (image generation in ChatGPT, Gemini, Copilot or a dedicated tool), the supplied Meridian challenge brief, a documents or notes folder.)

**Step-by-step**

1. Create a project folder on your machine called 'Meridian-Design-Thinking-Playbook' so every output you make across the course stays together. Sign in to your chosen assistants (chat.openai.com, claude.ai, gemini.google.com) in separate tabs and confirm your AI image tool is available (image generation in ChatGPT or Gemini, Microsoft Copilot/Designer, or a dedicated tool such as Adobe Firefly or Leonardo.Ai).
2. Test the toolkit so you know it responds. Send the simple prompt below to at least one assistant, then generate one test image in your image tool so you know it works.

   ```bash
   Hello — I'm about to run a design thinking project to redesign a community health clinic's patient experience. In one short paragraph, remind me what the five stages of Design Thinking are and what each is for.
   ```

3. Explore the popular GenAI tools by giving the SAME design task to each you have access to (ChatGPT, Claude, Gemini). Paste the prompt below into each, then compare the answers.

   ```bash
   You are a service design coach. In under 150 words, explain to a small clinic team how generative AI can help at each of the five Design Thinking stages when redesigning a patient experience. Use plain language and one concrete example per stage.
   ```

4. Compare and note the differences. In two or three lines in your playbook, note how the tools differed — length, tone, structure, how concrete each was — and which felt most useful for design work. This is your first evidence that the prompt and your review matter more than which tool you pick.
5. Open the supplied Meridian challenge brief (labs/reference-pack/meridian-challenge-brief.md). Read it, then ask an assistant to help you restate the challenge in your own words as a short design brief. Paste the prompt below (paste the brief where shown).

   ```bash
   You are a design thinking coach. Here is a challenge brief for a clinic redesign: <PASTE THE MERIDIAN BRIEF>. Restate it as a crisp one-paragraph design brief in plain language: who we are designing for, what the problem is, and what a good outcome looks like. Keep it human-centred and free of solutions.
   ```

6. Note the strengths of each tool for the work ahead — for example which you would reach for to analyse long feedback, which to brainstorm, which to generate images — so you can choose deliberately in later labs. Save the tool notes and your captured design brief as the opening pages of your playbook.

**Test it**

You can send a prompt and get a reply in at least one assistant and generate a test image, you have compared how ChatGPT, Claude and Gemini handled the same design task, and you have captured the Meridian challenge in your own words as a short design brief — all saved in your Meridian-Design-Thinking-Playbook folder.

> **Note:** Full commands and screenshots are in labs/lab-01-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 2 — Write Effective Design Prompts and Apply Responsible, Human-in-the-Loop AI

Learning outcome: Learn the structured design-prompt pattern (role, context, task, format, constraints), turn a weak prompt into a strong one, build a small reusable prompt library, and write a responsible, human-in-the-loop AI checklist you apply to every output for the rest of the course..

Goal: Prompting is the core skill of the course, and responsible use is the discipline that keeps it safe. In this lab you learn the structured design-prompt pattern — role, context, task, format, constraints — by improving a deliberately weak prompt and seeing how much more usable the structured draft is. You then save a reusable prompt template with clearly marked slots and build a small prompt library for the recurring design-thinking tasks, so you can reuse it in every later lab. Finally you write a short responsible, human-in-the-loop AI checklist — protect data, check for bias, validate with real people, be transparent — and apply it to every AI output for the rest of the course. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A weak-vs-structured prompt example that shows the difference, a reusable structured design-prompt template with marked slots, a small prompt library for recurring design tasks, and a one-page responsible, human-in-the-loop AI checklist — all saved in your playbook.   (Tools: ChatGPT / Claude / Gemini, the structured prompt pattern (role, context, task, format, constraints), a reusable prompt template, a responsible-AI checklist.)

**Step-by-step**

1. Feel the difference structure makes. First send the vague version ('How can AI help with design thinking for a clinic?') to an assistant, then send the structured version below, and compare how much more usable the second draft is.

   ```bash
   You are an experienced service designer. CONTEXT: we are redesigning the patient experience at Meridian, a neighbourhood clinic; patients find booking confusing, waits unclear, consults rushed and follow-up forgotten. TASK: list the five Design Thinking stages and, for each, name one specific way a generative AI tool could help us on this clinic challenge. FORMAT: a table with columns Stage, How AI helps, What a human must still own. CONSTRAINTS: be concrete to this clinic; do not invent facts about Meridian beyond the brief.
   ```

2. Save a reusable prompt template with clearly marked slots so you can reuse it in every later lab: [ROLE], [CONTEXT], [TASK], [FORMAT], [CONSTRAINTS]. Ask the assistant to give you a clean blank template, then save it in your folder.
3. Build a small prompt library. Ask the assistant to help you draft reusable templates for the recurring design-thinking tasks you will meet in this course. Paste the prompt below, then save the library.

   ```bash
   Using the pattern ROLE / CONTEXT / TASK / FORMAT / CONSTRAINTS with [square-bracket] slots, draft 5 reusable prompt templates for these recurring design-thinking tasks: (1) sentiment analysis of user feedback, (2) building an empathy map, (3) brainstorming ideas from a How-Might-We question, (4) drafting a usability test plan, and (5) writing an executive summary. Keep each template short and clearly slotted.
   ```

4. Compare across tools if you can. Run your structured Step 1 prompt in a second assistant and note which gave the more useful, more grounded draft and any differences in tone or format. If you only have one, note its strengths for design work.
5. Write a short responsible, human-in-the-loop AI checklist to apply to every output for the rest of the course: protect personal and patient data (never paste real records), check every AI insight and persona against real people, watch for bias and invented detail, and be transparent about AI assistance. Save it as a page of your playbook.
6. Save the weak-vs-structured example, your prompt template, your prompt library and your responsible-AI checklist together. Keep the checklist open beside you for every later lab.

**Test it**

You have a weak-vs-structured prompt example that clearly shows the difference, a reusable structured design-prompt template with marked slots, a small prompt library of 4-5 templates for the recurring tasks, and a one-page responsible, human-in-the-loop AI checklist — all saved in your playbook.

> **Note:** Full commands and screenshots are in labs/lab-02-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 3 — Map the AI-Accelerated Design Thinking Process and Frame Your Challenge

Learning outcome: Explore real-world use cases across sectors, sharpen the Meridian challenge into a clear scope with a target user and success measures, and build an opportunity map that shows where generative AI adds the most value across the five stages of the AI-accelerated Design Thinking process..

Goal: Before running the process you need a well-framed challenge and a plan for where AI helps. In this lab you first use your assistant to explore how AI-powered Design Thinking is applied across product, education, healthcare and F&B, and pull out the patterns that apply to a clinic. You then sharpen the Meridian challenge: who exactly you are designing for, the scope (which parts of the visit), what is out of scope, and what a good outcome would look like. Finally you build an opportunity map across the five stages — Empathise, Define, Ideate, Prototype, Test — naming for each stage where generative AI's speed and breadth add value on this challenge and where a human must stay in control. This map is your plan for the AI-accelerated process and guides the rest of the course. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A short scan of AI-powered Design Thinking use cases across sectors, a sharpened Meridian challenge statement (target user, scope, out-of-scope, success measures), and an opportunity map showing where generative AI adds value across the five Design Thinking stages, with responsible-AI safeguards.   (Tools: ChatGPT / Claude / Gemini, your Lab 1 challenge brief and Lab 2 prompt library, a challenge-framing structure (user, scope, success), an opportunity-map table across the five stages.)

**Step-by-step**

1. Explore use cases to learn what is possible. Ask your assistant for real-world patterns of AI-powered Design Thinking across sectors and what transfers to a clinic. Paste the prompt below.

   ```bash
   You are an innovation consultant. Give me a short scan of how AI-powered Design Thinking is used across four sectors — product design, education, healthcare and F&B. For each, give one concrete example of AI helping a design team, then finish with three patterns from these examples that would transfer to redesigning a community clinic's patient experience. Keep it concrete and realistic.
   ```

2. Sharpen the challenge. Ask the assistant to help you turn the Meridian brief into a tightly framed challenge with a target user, scope, out-of-scope and success measures. Paste the prompt below (paste your Lab 1 design brief where shown).

   ```bash
   You are a service designer. Here is our clinic design brief: <PASTE YOUR LAB 1 BRIEF>. Help me frame it sharply. Propose: (1) the primary user we should focus on and why, (2) the scope — which parts of the patient visit we will redesign, (3) what is explicitly out of scope for this project, and (4) three measurable outcomes that would tell us the redesign worked. Give options where it helps and explain your reasoning.
   ```

3. Review and decide. From the AI's options, choose the primary user, the scope, the out-of-scope boundary and the success measures yourself — these are your calls, not the AI's. Write your final framed challenge in one short paragraph in your playbook.
4. Build the opportunity map. Ask the assistant to map where AI adds value across the five stages for this specific challenge. Paste the prompt below.

   ```bash
   For our framed Meridian clinic challenge, build an opportunity map across the five Design Thinking stages. FORMAT: a table with columns Stage (Empathise, Define, Ideate, Prototype, Test), Where generative AI adds most value here, The specific AI tool or technique, and What a human must own at this stage. Be specific to a clinic patient-experience redesign and honest about where AI helps little.
   ```

5. Pressure-test the map with a responsible-AI lens. Ask the assistant where using AI on this challenge could introduce bias, miss vulnerable patients, or over-rely on invented data — and how to guard against each. Add the safeguards to your map.

   ```bash
   Review our opportunity map critically. For a clinic patient-experience redesign, where could relying on AI introduce bias, overlook vulnerable or less digitally-confident patients, or substitute invented data for real user contact? List the top risks and a practical safeguard for each, so we keep the process human-centred and fair.
   ```

6. Finalise: keep the sector scan, your framed challenge and the opportunity map (with safeguards) as one section of your playbook. Note one line on which two stages you expect AI to help most on this challenge, and why.

**Test it**

You have a short cross-sector use-case scan, a sharply framed Meridian challenge (target user, scope, out-of-scope and measurable success), and an opportunity map across the five stages showing where generative AI adds value and where humans stay in control, with responsible-AI safeguards noted — saved in your playbook.

> **Note:** Full commands and screenshots are in labs/lab-03-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


## Topic 02 — Empathise and Define with AI  (30%)

Researching and understanding users with AI · Sentiment analysis, empathy maps and personas · Synthesising insights and defining problems · Framing How-Might-We questions

**Key concepts**

- Empathise — the goal is to deeply understand the people you are designing for: their needs, frustrations, context and emotions, gathered through research, observation and interviews rather than assumptions.
- AI-assisted user research — AI drafts research plans and discussion guides, generates open, non-leading interview questions, and quickly summarises notes, transcripts and open-ended survey responses so you spend more time listening and less time writing up.
- Sentiment analysis — AI reads a large set of reviews, comments or survey responses and classifies the sentiment and emotion behind them, surfacing what people love, what frustrates them, and the strength of feeling, far faster than reading each by hand.
- Empathy maps — from the research, AI drafts an empathy map (what users say, think, do and feel) that builds shared understanding, with every inference marked to check against real users.
- Personas — AI drafts one or more research-grounded personas that represent real user groups — their goals, needs, frustrations and context — which you then correct and validate; an AI persona is a hypothesis, never a real user.
- Define — the goal is to synthesise what you learned into a single, sharp problem statement: framing the right problem is what makes the rest of the process worthwhile.
- Synthesising insights (affinity clustering) — AI groups a mass of raw research notes into themes and patterns, naming the recurring needs and pain points so the signal rises out of the noise.
- Point-of-view statements — AI helps craft a human-centred point-of-view (a specific user + a real need + a surprising insight) that frames the problem without smuggling in a solution.
- Framing How-Might-We questions — AI turns the point-of-view into How-Might-We questions that reframe the problem as an opportunity and open up the solution space for ideation without prescribing the answer.


### Lab 4 — Research and Understand Users with AI — Research Plan and Sentiment Analysis

Learning outcome: Run the first half of the Empathise stage with AI: draft a user-research plan and an interview discussion guide, then run sentiment analysis on the supplied patient reviews and survey responses to surface what patients love and what frustrates them, grouped by stage of the visit..

Goal: Design Thinking begins with understanding real people. In this lab you use AI to accelerate the research work on the Meridian challenge. You start by drafting a short user-research plan and an empathy-led interview discussion guide for patients — open, non-leading questions that explore each part of the visit and the feelings around it. You then run sentiment analysis on the supplied patient reviews and open-ended survey responses, asking the AI to classify the sentiment and emotion and surface what patients love and what frustrates them across booking, waiting, consult and follow-up. Crucially, you sanity-check the AI's analysis against the raw text yourself — an AI summary is a first draft, and small samples mislead. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A user-research plan and a 20-minute patient interview discussion guide (open, non-leading questions), and a sentiment analysis of the supplied reviews and survey responses — overall sentiment, main emotions, what patients love, top frustrations grouped by visit stage, and the most telling verbatim quotes — sanity-checked against the raw text.   (Tools: ChatGPT / Claude / Gemini, the supplied Meridian patient reviews and survey responses (labs/reference-pack/), your Lab 2 prompt library, sentiment-analysis prompting, an interview-guide structure.)

**Step-by-step**

1. Draft the research plan and interview guide. Ask your assistant to prepare an interview discussion guide for patients about their visit experience. Paste the prompt below.

   ```bash
   You are a UX researcher. We are redesigning the patient experience at Meridian, a neighbourhood clinic (booking, waiting, consult, follow-up). Draft a 20-minute patient interview discussion guide: a warm-up, 6-8 open, non-leading questions that explore each part of the visit and the feelings around it, and a wrap-up. Avoid leading questions and yes/no questions. Add three tips for interviewing with empathy.
   ```

2. Run sentiment analysis on real voice. Open the supplied reviews and survey responses (labs/reference-pack/meridian-patient-reviews.md) and paste them into the prompt below to classify sentiment and surface themes.

   ```bash
   You are analysing patient feedback. Here are patient reviews and open-ended survey responses for Meridian clinic: <PASTE THE REVIEWS AND RESPONSES>. Analyse them: (1) overall sentiment split (positive / neutral / negative) with an approximate proportion, (2) the main emotions expressed, (3) the top things patients love, (4) the top frustrations, grouped by stage of the visit (booking, waiting, consult, follow-up), and (5) three of the most telling verbatim quotes. Note where the sample is too small to be confident.
   ```

3. Sanity-check the analysis against the raw text yourself. Read a handful of the reviews and confirm the AI's sentiment and themes actually match what people wrote — correct anything the AI over-stated or invented. This is the human-in-the-loop step.
4. Deepen one theme. Pick the single strongest frustration and ask the assistant to pull every supporting quote and phrase for it, so you understand it fully before you build an empathy map. Paste the prompt below.

   ```bash
   From the same feedback, focus on this frustration: <NAME THE FRUSTRATION>. List every review or response that touches it, the exact words patients used, which visit stage it sits in, and which patient groups seem most affected. Flag where the evidence is thin.
   ```

5. Save the research plan, interview guide and sentiment analysis as the first part of the Empathise section of your playbook. Note one line on the single strongest patient frustration and which patient group feels it most.

**Test it**

You have an empathy-led interview guide (open, non-leading questions) and a sentiment analysis of the supplied feedback — overall sentiment, emotions, what patients love, frustrations grouped by visit stage and verbatim quotes — that you have checked against the raw text, with the strongest frustration identified, all saved in your playbook.

> **Note:** Full commands and screenshots are in labs/lab-04-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 5 — Synthesise Insights into an Empathy Map and Personas

Learning outcome: Run the second half of the Empathise stage with AI: turn your research and sentiment analysis into an empathy map (says, thinks, does, feels) and one or two research-grounded personas for the key patient groups, and plan how to validate them with real patients..

Goal: Research only helps if it becomes shared understanding. In this lab you synthesise your Lab 4 findings into the classic empathy artefacts. You ask the AI to build an empathy map for a typical Meridian patient — what they say, think, do and feel — keeping every item grounded in the feedback and marking every inference to check. You then generate one or two personas that represent distinct patient groups (for example a busy working parent and an older patient less confident with digital tools), each with goals, frustrations, context and a memorable quote. Because an AI persona is a hypothesis and never a real user, you finish by planning exactly which details you must confirm through the real interviews from Lab 4. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

An empathy map (says / thinks / does / feels) for a typical Meridian patient, one or two research-grounded personas for the key patient groups, and a clear validation plan naming which AI-generated details must be confirmed with real patients.   (Tools: ChatGPT / Claude / Gemini, your Lab 4 sentiment analysis and interview guide, an empathy-map structure (says/thinks/does/feels), persona prompting.)

**Step-by-step**

1. Build the empathy map. Ask the assistant to synthesise your research into an empathy map for a typical Meridian patient. Paste the prompt below (paste your Lab 4 analysis where shown).

   ```bash
   From this patient feedback analysis — <PASTE YOUR LAB 4 SENTIMENT ANALYSIS> — build an empathy map for a typical Meridian patient. FORMAT: four sections — SAYS (quotes and phrases), THINKS (beliefs and worries, some unspoken), DOES (actions and behaviours), FEELS (emotions, at which points). Keep every item grounded in the feedback, and mark any item that is an inference we should verify with real patients.
   ```

2. Generate personas for the key groups. Ask the assistant to draft one or two personas that represent distinct patient groups from the research. Paste the prompt below.

   ```bash
   Based on the feedback and empathy map, draft two distinct patient personas for Meridian — for example a busy working parent and an older patient less confident with digital tools. For each: a name and one-line summary, goals for a clinic visit, key frustrations (tied to the feedback), context (tech comfort, schedule, support), and one memorable quote. Flag which details are assumptions we must confirm with real patients.
   ```

3. Strip the stereotypes. Review the personas critically: remove any detail that is a stereotype rather than something the research supports, and make the two personas genuinely distinct. This is your judgement, not the AI's.
4. Draft interview questions per persona. For each persona, ask the assistant for three interview questions tailored to them, so your Lab 4 guide can be adapted to each group. Paste the prompt below.

   ```bash
   For each of our two Meridian personas <NAME THEM>, write three interview questions tailored to that person's likely goals and frustrations, that we could add to our patient interview guide. Keep them open and non-leading.
   ```

5. Plan validation. Note in your playbook exactly which parts of the empathy map and personas are AI inferences you must confirm through real interviews — an AI persona is a hypothesis to test, not a finding.
6. Save the empathy map, personas, per-persona questions and validation notes as the second part of the Empathise section of your playbook. Note one line on the persona whose problem you most want to solve.

**Test it**

You have an empathy map grounded in the feedback with inferences marked, one or two distinct research-grounded personas with goals, frustrations, context and a quote, per-persona interview questions, and a clear note of which AI-generated details must be validated with real patients — all saved as the Empathise section of your playbook.

> **Note:** Full commands and screenshots are in labs/lab-05-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 6 — Define the Problem — Cluster Insights, Craft the Point-of-View and How-Might-We Questions

Learning outcome: Run the Define stage with AI: cluster the empathy research into themes, synthesise a single sharp human-centred point-of-view statement, and generate a set of How-Might-We questions that open the solution space for ideation..

Goal: A well-run Empathise stage produces a lot of raw insight; Define turns it into one sharp problem worth solving. In this lab you use AI to cluster your Lab 4-5 research into themes (affinity clustering), naming the recurring needs and pain points behind the Meridian patient experience. You then synthesise a human-centred point-of-view statement — user, need and insight — that frames the right problem without smuggling in a solution. Finally you turn the point-of-view into a set of How-Might-We questions that reframe the problem as an opportunity and open up ideation in Lab 7. You keep the human judgement central: you choose which theme to focus on and you own the final problem framing. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A themed clustering of the empathy research, a single sharp human-centred point-of-view statement (user + need + insight), and a set of How-Might-We questions (with 3 selected) ready to drive ideation.   (Tools: ChatGPT / Claude / Gemini, your Lab 4-5 empathy map and personas, affinity-clustering prompting, a point-of-view statement structure (user + need + insight), How-Might-We generation.)

**Step-by-step**

1. Cluster the insights into themes. Paste your Empathise findings into the prompt below to run an affinity clustering.

   ```bash
   You are synthesising design research. Here are our empathy map, personas and feedback themes for the Meridian clinic challenge: <PASTE YOUR EMPATHISE FINDINGS>. Cluster the insights into 4-6 themes. For each theme: a short name, the pattern it captures, the user need behind it, and the evidence (which findings support it). Order the themes by how strongly the evidence supports them, and flag any theme that rests on thin evidence.
   ```

2. Choose your focus. From the themes, decide which one problem area you will frame and solve — the choice is yours, guided by user impact and the challenge scope, not the AI's. Note why you chose it.
3. Craft the point-of-view. Ask the assistant to draft several human-centred point-of-view statements for your chosen theme. Paste the prompt below.

   ```bash
   For our chosen theme <NAME THE THEME>, draft three human-centred point-of-view statements in the form: [a specific user] needs [a need, as a verb] because [a surprising insight from the research]. Keep them free of any solution. After the three, explain which is sharpest and why. Base every statement on our research, not on assumptions.
   ```

4. Refine and pick one. Edit the wording yourself so the point-of-view names a real user, a genuine need and a true insight from the research — then commit to a single POV statement and save it.
5. Generate How-Might-We questions. Turn your POV into opportunity questions with the prompt below.

   ```bash
   Turn this point-of-view statement into How-Might-We questions: <PASTE YOUR POV>. Generate 8-10 How-Might-We questions at different scopes — some narrow and concrete, some broad and ambitious — that open up the solution space without prescribing a solution. Then group them and recommend the 3 that best balance impact and openness for a brainstorming session.
   ```

6. Quality-check the framing. Confirm your POV and HMW questions still point at the user's real problem and do not hide a pre-baked solution. Trim any HMW that is really a solution in disguise.
7. Save the themes, your chosen focus, the final point-of-view statement and the selected How-Might-We questions as the Define section of your playbook. Note one line on the How-Might-We question you will ideate against first.

**Test it**

You have a themed clustering of the research, a single sharp human-centred point-of-view statement built from a real user, need and insight, and a set of How-Might-We questions (with 3 selected) that open the solution space without prescribing a solution — all saved as the Define section of your playbook.

> **Note:** Full commands and screenshots are in labs/lab-06-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


## Topic 03 — Ideate and Prototype with AI  (25%)

Generating ideas at scale with AI · Selecting and refining concepts · Creating rapid prototypes with AI · Visualising solutions (concept visuals, wireframes, service blueprints)

**Key concepts**

- Ideate — the goal is to generate a wide range of ideas before narrowing; generative AI is a natural brainstorming partner, producing many diverse concepts from your How-Might-We questions for the team to build on.
- Generating ideas at scale — you prompt the assistant to generate ideas in quantity, take different perspectives (a nurse, a patient, a budget-holder), and combine and remix ideas, pushing past the obvious first answers into novel territory.
- Selecting and refining concepts — AI helps score and rank ideas against criteria (impact, effort, desirability) and refine the shortlist, but you — not the AI — decide which concepts to carry forward.
- Visualising solutions with concept visuals — AI image tools turn the strongest ideas into quick concept visuals so people can react to something concrete rather than argue over words.
- Prototype — the goal is to make ideas tangible cheaply, so you can learn from them; a prototype is anything that makes an idea real enough to test — a storyboard, a wireframe, a mock service flow.
- Creating rapid prototypes with AI — low-code platforms, AI-driven wireframing and image generation let a non-designer turn a chosen concept into a storyboard or clickable-looking prototype in minutes, without design or coding skills.
- Storyboards and wireframes — a storyboard shows how a user experiences a solution step by step; a low-fidelity wireframe shows a screen's structure without final visual design, keeping testers focused on the experience, not the styling.
- Service blueprints — for service experiences, AI helps draft a service blueprint (the user journey plus the front-stage and behind-the-scenes steps that support it) and reveal the gaps and risky moments before you build.
- Speed and learning over polish — every prototype exists to be tested and thrown away or improved; the value is the learning, so keep fidelity low and iterate fast.


### Lab 7 — Generate Ideas at Scale with AI — Brainstorm, Perspectives and Remix

Learning outcome: Run the first half of the Ideate stage with AI: use generative AI to brainstorm many diverse ideas against your How-Might-We question, take different perspectives to push past the obvious, and combine and remix ideas into bolder concepts..

Goal: Ideation is about quantity and diversity before judgement, and generative AI is a natural brainstorming partner. In this lab you take the How-Might-We question from Lab 6 and use AI to generate a large, varied set of ideas, deliberately pushing past the first obvious answers by prompting for different perspectives (a rushed nurse, an anxious patient, a receptionist, a near-zero-budget lens) and by combining and remixing ideas. The point is range: a wall of options you and the team can react to. You keep quantity and novelty ahead of judgement here — scoring and selecting come next, in Lab 8. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A large, varied idea list generated from your How-Might-We question, a set of cross-perspective ideas that a single lens would miss, and a handful of bolder combined concepts that merge two or three ideas into something stronger.   (Tools: ChatGPT / Claude / Gemini for idea generation, your Lab 6 How-Might-We questions, perspective and remix prompting.)

**Step-by-step**

1. Brainstorm in quantity. Paste your selected How-Might-We question into the prompt below to generate a wide first set of ideas.

   ```bash
   You are an ideation partner. Our How-Might-We question is: <PASTE YOUR HMW>. Generate 20 diverse ideas to address it, ranging from small quick wins to ambitious rethinks. Keep each idea to one line. Do not evaluate them yet — aim for range and novelty, not safety. Avoid repeating the same idea in different words.
   ```

2. Push past the obvious with perspectives. Ask the AI to ideate from different viewpoints so you get ideas a single lens would miss.

   ```bash
   Now generate 10 more ideas for the same How-Might-We question, but from specific perspectives: 3 as a rushed nurse, 3 as an anxious first-time patient, 2 as a receptionist, and 2 under a 'near-zero budget' constraint. Label each idea with its perspective. These should feel different from generic ideas.
   ```

3. Combine and remix. Ask the AI to build a few bolder concepts by combining your most promising ideas.

   ```bash
   From all the ideas so far, propose 5 combined concepts that merge two or three individual ideas into something stronger. For each, give it a short name, one sentence on what it is, and one sentence on why it could work for our patients. Note which individual ideas each concept combines.
   ```

4. Stretch with an extreme constraint. Push the solution space once more by asking for ideas under a deliberately extreme framing, to break the obvious-answer rut. Paste the prompt below.

   ```bash
   Generate 5 more ideas under a deliberately extreme constraint: 'what if patients never had to wait at all?' Keep each to one line, and note for each whether any part of it could realistically apply to Meridian.
   ```

5. Save the full idea list — the 20, the perspective ideas, the combined concepts and the stretch ideas — as the first part of the Ideate section of your playbook. Note one line on the 6-8 ideas that feel most promising to carry into scoring.

**Test it**

You have a large and varied idea set from your How-Might-We question, including cross-perspective ideas and a handful of remixed combined concepts, plus a few stretch ideas, and a shortlist of the 6-8 most promising to score next — all saved as the first part of the Ideate section of your playbook.

> **Note:** Full commands and screenshots are in labs/lab-07-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 8 — Select, Refine and Visualise Concepts with AI

Learning outcome: Run the second half of the Ideate stage with AI: score and rank your shortlisted ideas against clear criteria, refine and select the two or three concepts to prototype, and use an AI image tool to turn them into quick concept visuals people can react to..

Goal: Ideation narrows as well as widens. In this lab you take the shortlist from Lab 7 and use AI to help you evaluate it against clear criteria — patient impact, effort to build, desirability — with a one-line rationale per score, so the scoring is a transparent input to your decision rather than a black box. You — not the AI — select the two or three concepts to carry into prototyping, and you refine each into a crisp one-line concept statement. You then use an AI image tool to create a quick concept visual for each, turning words into something concrete that patients and colleagues can react to, which sharpens the choice before any prototyping effort is spent. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A scored idea matrix (impact / effort / desirability with rationale), your selected two or three concepts refined into crisp concept statements, and a concept visual for each created with an AI image tool.   (Tools: ChatGPT / Claude / Gemini for scoring and refining, an AI image tool for concept visuals, an idea-scoring matrix (impact / effort / desirability), concept-visual image prompting.)

**Step-by-step**

1. Score the ideas. Ask the assistant to help you evaluate the shortlist against clear criteria. Paste the prompt below (paste your Lab 7 shortlist where shown).

   ```bash
   Help me score these shortlisted concepts: <LIST YOUR 6-8 SHORTLISTED CONCEPTS>. FORMAT: a table scoring each 1-5 on Patient impact, Effort to build, and Desirability (how much patients would want it), with a one-line rationale per score and a total. Then flag any concept that is high impact and low effort. Remind me the scores are a guide and the team decides.
   ```

2. Select and refine. You choose the two or three concepts to prototype — using the scores as input, not as the decision. For each, write a crisp one-line concept statement (what it is and for whom), and set the rest aside without deleting them.
3. Visualise the strongest ideas. Use your AI image tool to create a quick concept visual for each selected concept so it becomes concrete. Use a prompt like the one below in your image tool, adapting the idea.

   ```bash
   A simple, friendly concept illustration of <DESCRIBE THE IDEA, e.g. a clear digital waiting-time display and a calm redesigned clinic waiting area>, clean flat illustration style, warm and reassuring, no text, concept art for a healthcare service design.
   ```

4. React and refine the visuals. Show the concept visuals to a colleague (or judge them yourself against your personas): does each make the idea clearer and more appealing? Regenerate any that are cluttered or off, keeping the image prompt simple and the style named.
5. Save the scoring matrix, your selected and refined concepts and the concept visuals as the second part of the Ideate section of your playbook. Note one line on the single concept you are most excited to prototype.

**Test it**

You have a scored shortlist against clear criteria with rationale, your own selected two or three concepts refined into crisp statements, and a concept visual for each that makes it concrete — all saved as the Ideate section of your playbook, with one concept chosen to prototype.

> **Note:** Full commands and screenshots are in labs/lab-08-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 9 — Create a Rapid Prototype — Storyboard, Wireframe and Service Blueprint

Learning outcome: Run the Prototype stage with AI: turn your selected concept into a storyboard of the patient experience, generate a low-fidelity wireframe of any digital touchpoint with an AI or low-code tool, and draft a service blueprint that maps the journey and the behind-the-scenes support — then name the riskiest assumption to test..

Goal: A prototype makes an idea tangible enough to test, cheaply. In this lab you take your chosen concept from Lab 8 and prototype it three ways. First you use AI to draft a storyboard — a short sequence of frames showing how a patient experiences the new solution step by step. Then, for any digital touchpoint (say a booking or waiting-time screen), you generate a low-fidelity wireframe using an AI image tool or a low-code / no-code approach, so a non-designer can produce something to react to, and you critique it for clarity. Finally you draft a service blueprint that maps the patient journey across the visit alongside the front-stage and behind-the-scenes steps that must support it — revealing gaps before anything is built. The point is speed and learning, not polish, and you finish by naming the single riskiest assumption to test. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A storyboard of the patient experience for your chosen concept, a low-fidelity wireframe of a digital touchpoint that you critiqued and improved, a service blueprint mapping the journey plus front-stage and back-stage support, and a named riskiest assumption to test in Lab 10.   (Tools: ChatGPT / Claude / Gemini for the storyboard and blueprint, an AI image tool or low-code/no-code wireframing approach, a storyboard structure, a service-blueprint structure (journey / front-stage / back-stage).)

**Step-by-step**

1. Draft the storyboard. Ask the assistant to turn your chosen concept into a step-by-step storyboard of the patient experience. Paste the prompt below.

   ```bash
   You are a service design prototyper. Our chosen concept is: <DESCRIBE YOUR SELECTED CONCEPT>. Create a 6-frame storyboard of how a patient experiences it end to end, from before the visit to after. For each frame: a title, one sentence describing what the patient sees and does, and one sentence on what they feel. Keep it concrete and human. This is a low-fidelity prototype to test, not a finished design.
   ```

2. Generate a wireframe of a digital touchpoint. If your concept has a screen (booking, check-in, waiting-time display, follow-up reminder), create a low-fidelity wireframe. Use an image-tool prompt like the one below, or describe the layout to your assistant and have it produce a text/ASCII wireframe.

   ```bash
   A clean low-fidelity wireframe (grey boxes and placeholder text, no colour, no branding) of a <DESCRIBE THE SCREEN, e.g. clinic check-in and live waiting-time screen> for a community clinic, showing the key elements a patient needs, simple and uncluttered, UX wireframe style.
   ```

3. Critique and improve the wireframe. List the screen's key elements and the one main action you want the patient to take, and ask the assistant to critique whether the layout makes that action obvious for less digitally-confident and older patients. Adjust the wireframe from its feedback.

   ```bash
   Here are the elements of my clinic <SCREEN NAME> wireframe: <LIST ELEMENTS>. The main action a patient should take is <MAIN ACTION>. Critique the layout for clarity and for less digitally-confident and older patients: is the main action obvious, is anything confusing or missing, and what two changes would most improve it?
   ```

4. Draft the service blueprint. Ask the assistant to map the fuller experience behind the concept. Paste the prompt below.

   ```bash
   Draft a service blueprint for our concept across the patient visit (book, arrive and wait, consult, follow-up). FORMAT: a table with rows for Patient actions, Front-stage (what staff/interfaces the patient sees), Back-stage (behind-the-scenes steps and staff), and Support systems (tools, data). Fill each stage. Then flag the two moments most likely to fail or cause frustration, so we can test them.
   ```

5. Name the riskiest assumption. From the blueprint's flagged moments, decide the single riskiest assumption in your prototype — the thing most likely to be wrong — and write it down. This becomes the focus of testing in Lab 10.
6. Save the storyboard, wireframe and service blueprint as the Prototype section of your playbook. Note one line on the riskiest assumption you will test next.

**Test it**

You have a step-by-step storyboard of the patient experience, a low-fidelity wireframe of a digital touchpoint that you critiqued and improved for clarity, a service blueprint mapping the journey plus front-stage and back-stage support with the riskiest moments flagged, and a single named riskiest assumption to test — all saved as the Prototype section of your playbook.

> **Note:** Full commands and screenshots are in labs/lab-09-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


## Topic 04 — Test, Story-tell and Deliver with AI  (20%)

Testing ideas and gathering feedback · Iterating with AI · Crafting compelling stories and pitches · Running AI-accelerated design sprints · Measuring and embedding the practice

**Key concepts**

- Test — the goal is to put the prototype in front of real users, learn what works and what does not, and iterate; testing is where assumptions meet reality.
- AI-enhanced usability testing — AI drafts a usability test plan and tasks focused on your riskiest assumption, generates A/B variations of a design to compare, and analyses open-ended feedback to surface patterns, severity and what to fix.
- Outcome prediction as a signal — AI can predict which variation or change is likely to work best, but the prediction is a signal to validate with real users, never a conclusion in itself.
- Iterating with AI — Design Thinking is iterative, not linear; from the test findings AI helps you prioritise changes and decide which stage to loop back to (often Empathise or Ideate) before the next round.
- Crafting compelling stories — a design decision only lands if the story does; AI helps turn the research, the problem and the tested solution into a clear, human narrative that leads with the user and the impact.
- Pitches and presentations — AI drafts a concise pitch and an executive summary for decision-makers, stating the problem, the insight, the concept and the evidence in the first two minutes, with the detail kept in reserve.
- Running an AI-accelerated design sprint — the five stages can be compressed into a fast, time-boxed sprint; AI accelerates each day's work (map and research, sketch and decide, prototype, test) so a small team reaches a tested concept in days, not weeks.
- Measuring success — you define metrics for AI-supported Design Thinking across process (time-to-insight, ideas tested), quality (how grounded the work is in real users) and outcome (the user-experience measures you set when framing).
- Embedding AI-supported Design Thinking — you turn a one-off project into a repeatable practice with a reusable prompt library and visible responsible-AI guardrails, so the whole team runs empathy, ideation and testing the same way.


### Lab 10 — Test Ideas, Gather Feedback and Iterate with AI

Learning outcome: Run the Test stage with AI: draft a usability test plan and tasks for your prototype, generate A/B variations to compare, use AI to analyse feedback and predict likely outcomes as a signal, and decide what to iterate and which stage to loop back to..

Goal: Testing is where assumptions meet reality. In this lab you use AI to plan and learn from testing your Meridian prototype. You first draft a usability test plan focused on your riskiest assumption from Lab 9: what you want to learn, the tasks you will ask patients to attempt, and what to observe. You then generate two A/B variations of your key touchpoint so you have a real comparison. Next you use AI to analyse feedback — either the supplied sample usability feedback or notes from a quick peer test in the room — surfacing patterns, severity and what to fix, and asking the AI to predict likely outcomes as a signal, never a substitute for real testing. Finally you decide what to iterate, closing the loop back toward Empathise or Ideate — Design Thinking is iterative, not a straight line. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A usability test plan (learning goal, tasks, what to observe) for your prototype, two A/B variations of a key touchpoint, an AI analysis of usability feedback (patterns, severity, ranked fixes) with a clearly-labelled prediction signal, and a prioritised iteration list naming the stage to loop back to.   (Tools: ChatGPT / Claude / Gemini for the test plan and analysis, an image or text tool for A/B variations, the supplied sample usability feedback (labs/reference-pack/), a usability-test structure, a feedback-analysis prompt.)

**Step-by-step**

1. Draft the usability test plan. Focus it on the riskiest assumption from Lab 9. Paste the prompt below.

   ```bash
   You are a usability researcher. We are testing this prototype: <DESCRIBE YOUR PROTOTYPE>. Our riskiest assumption is: <PASTE YOUR RISKIEST ASSUMPTION>. Draft a lightweight usability test plan: the single learning goal, 3-4 realistic tasks to ask patients to attempt, what to observe for each (success, hesitation, errors, quotes), and 3 short post-task questions. Keep it runnable with 5 patients in a clinic waiting room.
   ```

2. Create A/B variations to compare. Generate two versions of your key touchpoint so the test has a real choice. Paste the prompt below (or produce two wireframe images).

   ```bash
   Create two variations, A and B, of our clinic <TOUCHPOINT, e.g. waiting-time display>, differing in one clear way (for example: A shows an exact estimated minutes figure; B shows a simple position-in-queue and a calm status message). For each, describe the layout and the single hypothesis it tests. Then say what result would make us prefer A over B, or B over A.
   ```

3. Analyse feedback with AI. Use the supplied sample usability feedback (labs/reference-pack/meridian-usability-feedback.md), or run a 5-minute peer test in the room and use those notes. Paste it into the prompt below.

   ```bash
   Analyse this usability test feedback for our clinic prototype: <PASTE THE FEEDBACK OR YOUR PEER-TEST NOTES>. Give me: (1) the main patterns across participants, (2) each usability issue with a severity (blocker / major / minor) and the evidence, (3) what worked well, and (4) the top 3 changes to make next, ranked. Be honest where the sample is too small to conclude.
   ```

4. Ask for an outcome-prediction signal — and treat it as a signal only. Prompt the AI to predict which variation and which fix would most improve patient experience, and note explicitly that this must be confirmed with real testing.

   ```bash
   Based on the feedback and our two variations, predict which variation is likely to work better for our patients and which single change would most improve the experience, with your reasoning and confidence. Remind me clearly that this is a prediction to validate with real patients, not a conclusion.
   ```

5. Sanity-check against real people, then decide what to iterate. Confirm the AI's severity ratings and prediction match what a real patient would feel, then write the prioritised changes you would make and note which stage you would loop back to (often Empathise or Ideate).
6. Save the test plan, A/B variations, feedback analysis, prediction signal and iteration list as the Test section of your playbook. Note one line on what you would change first and why.

**Test it**

You have a focused usability test plan, two A/B variations of a key touchpoint with a clear hypothesis each, an AI analysis of feedback (patterns, severity, ranked fixes) with a clearly-labelled prediction signal you sanity-checked, and a prioritised iteration list naming the stage to loop back to — all saved as the Test section of your playbook.

> **Note:** Full commands and screenshots are in labs/lab-10-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 11 — Craft a Compelling Story and Pitch with AI

Learning outcome: Use AI to turn the whole project into a compelling, human narrative and a concise pitch: a story arc that leads with the patient and the insight, a short pitch deck outline, and an executive summary for clinic leadership — all honest and free of hype..

Goal: A tested concept only creates change if the story does. In this lab you use AI to turn the arc of your Meridian project — the patient, the frustration, the insight, the concept and what testing showed — into a clear, human narrative that leads with the user and the impact rather than the process. You draft a short story arc, then a concise pitch deck outline (problem, insight, concept, evidence, ask), then a one-page executive summary for clinic leadership. Throughout you keep the AI honest: it drafts and structures, but you insist on plain language, real evidence from your testing, and a clear statement of what still needs validating — a pitch that over-claims destroys the trust the whole project depends on. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

A compelling story arc of the Meridian project (patient → frustration → insight → concept → evidence), a concise pitch deck outline for clinic leadership, and a one-page executive summary that is clear, honest and free of hype.   (Tools: ChatGPT / Claude / Gemini for the narrative, pitch and summary, your saved sections from Labs 1-10, a story-arc structure, a pitch-deck outline, your Lab 2 executive-summary template.)

**Step-by-step**

1. Draft the story arc. Ask the assistant to turn your project into a human narrative. Paste the prompt below (paste your key outputs where shown).

   ```bash
   You are a design storyteller. Here is the arc of our Meridian clinic project — the patient, the frustration, the insight we found, the concept we chose, and what testing showed: <PASTE YOUR KEY OUTPUTS>. Turn it into a compelling 5-beat story that leads with a real patient and their frustration, reveals the insight, introduces the concept, and shows the evidence. Keep it human, concrete and free of jargon. End on the change it would make to a patient's visit.
   ```

2. Build the pitch outline. Ask the assistant for a concise pitch deck structure aimed at clinic leadership. Paste the prompt below.

   ```bash
   Draft a concise pitch deck outline (6-8 slides) for clinic leadership to fund a small pilot of our concept. For each slide: a headline and one line of content. Cover the problem, the patient insight, the concept, what testing showed, the cost/effort, the ask, and how we'll measure success. Front-load the problem, insight and ask so the first two minutes land.
   ```

3. Sharpen the narrative yourself. Edit the story and pitch so every claim is backed by your real research and testing, cut anything that over-claims, and make sure a busy clinic manager gets the point in the first two minutes. This is your judgement, not the AI's.
4. Write the executive summary. Using your Lab 2 executive-summary template, ask the assistant to draft a one-page summary for leadership. Paste the prompt below.

   ```bash
   Write a one-page executive summary for clinic leadership about our Meridian design project: the challenge, what we learned about patients, the problem we framed, the concept we chose, what testing showed, and our recommended next step and how we will measure it. Keep it clear, honest, and free of hype. Note plainly what still needs validation with real patients.
   ```

5. Do a truth pass. Read the story, pitch and summary together and confirm every number and claim traces back to something you actually produced in Labs 1-10. Mark anything still to be validated rather than letting it read as done.
6. Save the story arc, pitch outline and executive summary as the Story-tell section of your playbook. Note one line on the single sentence you would open the pitch with.

**Test it**

You have a compelling 5-beat story arc that leads with a real patient and the insight, a concise pitch deck outline for leadership, and a one-page executive summary — all backed by your real research and testing, honest about what still needs validating, and saved as the Story-tell section of your playbook.

> **Note:** Full commands and screenshots are in labs/lab-11-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


### Lab 12 — Run an AI-Accelerated Design Sprint, Measure Success and Assemble the Playbook

Learning outcome: Plan how to run the whole process as a fast AI-accelerated design sprint, define success metrics for AI-supported Design Thinking, plan how to embed the practice and its responsible-AI guardrails, and assemble and present the complete Meridian Design Thinking Playbook..

Goal: The final lab turns the work into a repeatable, fast practice and a finished deliverable. First you use AI to design an AI-accelerated design sprint — a time-boxed plan that compresses the five stages into a few days, naming where AI accelerates each step — so the team can rerun the whole process at speed on the next challenge. Then you define metrics that show whether AI-supported Design Thinking is working: process (time-to-insight, ideas tested), quality (how grounded the work is in real users) and outcome (the patient-experience measures you set in Lab 3). You plan how to embed the practice and its responsible-AI guardrails — a reusable prompt library and the human-in-the-loop checklist — into how Meridian works. Finally you assemble the whole playbook into one clean, presented document with your executive summary at the front. BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, the connected project you assemble across all 12 labs.

**What you'll build**

An AI-accelerated design-sprint plan (a time-boxed schedule with AI's role at each step), a set of success metrics (process, quality, outcome) matched to your Lab 3 measures, an embedding plan with a reusable prompt library and responsible-AI guardrails, and the complete, assembled and presented Meridian Design Thinking Playbook.   (Tools: ChatGPT / Claude / Gemini for the sprint plan, metrics, embedding plan and assembly, your saved sections from Labs 1-11, a design-sprint structure, a metrics framework (process / quality / outcome), your prompt library and responsible-AI checklist.)

**Step-by-step**

1. Design an AI-accelerated design sprint. Ask the assistant to compress the whole process into a fast, time-boxed sprint plan. Paste the prompt below.

   ```bash
   You are a design sprint facilitator. Design a 4-day AI-accelerated design sprint that a small clinic team could run to take a new challenge from understanding to a tested concept. For each day: the goal, the Design Thinking stages covered, the key activities, and exactly where generative AI accelerates the work (and where a human must stay in control). Keep it realistic for a team of 3-4 with limited time.
   ```

2. Define success metrics. Ask the assistant to propose metrics for AI-supported Design Thinking on this challenge. Paste the prompt below.

   ```bash
   For our AI-supported Design Thinking project to redesign the Meridian patient experience, propose a small set of success metrics across three types: PROCESS (e.g. time-to-insight, ideas generated and tested), QUALITY (e.g. how grounded the work is in real users, bias checks done), and OUTCOME (tie these to the success measures we set when framing the challenge in Lab 3). For each metric: what it measures, how to measure it simply, and a sensible target. Warn against any metric that could be gamed.
   ```

3. Choose your metrics and plan to embed the practice. Pick the handful you would actually track (the AI proposes, you decide, and the outcome metrics must match your Lab 3 measures), then ask the assistant to help make this a repeatable habit. Paste the prompt below.

   ```bash
   Help me plan how Meridian's team can embed AI-supported Design Thinking into how they work. Cover: (1) a reusable prompt library — list the 6-8 core prompts from an empathy-to-delivery project worth saving as templates, (2) the responsible-AI guardrails to keep at every stage (data protection, bias checks, validating AI outputs with real people, transparency), and (3) three practical steps to make this a habit, not a one-off. Keep it realistic for a small, busy team.
   ```

4. Build your prompt library. Collect the best prompts you actually used across Labs 1-11 into one reusable library with marked slots, building on the library you started in Lab 2, so your team can rerun the whole process on the next challenge. Save it in your playbook.
5. Assemble the playbook. Gather every saved section (toolkit and checklist, prompts, framing and opportunity map, Empathise, Define, Ideate, Prototype, Test, Story-tell, sprint plan, metrics and embedding) into one document in order, with your Lab 11 executive summary at the front. Do a final consistency pass so it reads as one connected story from challenge to tested solution, every AI output has been reviewed, and the responsible-AI guardrails are visible.
6. Save the complete, assembled and presented Meridian Design Thinking Playbook — with the sprint plan, metrics, embedding plan, prompt library and executive summary. This is the end-to-end deliverable the course set out to build. Note one line on the first challenge you will apply this playbook to next.

**Test it**

You have an AI-accelerated design-sprint plan, a small set of success metrics across process, quality and outcome (matched to your Lab 3 measures), an embedding plan with a reusable prompt library and responsible-AI guardrails, and the complete, assembled and presented Meridian Design Thinking Playbook with your executive summary at the front — the end-to-end deliverable the course set out to build.

> **Note:** Full commands and screenshots are in labs/lab-12-*.md. Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, personal information, patient records, credentials or proprietary material into a public AI assistant. Use the supplied Meridian challenge brief rather than real client material, treat every AI output — including AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and be transparent about what was AI-assisted before it informs a real design decision.

---


## Wrap-Up

You have taken one human-centred challenge — the Meridian clinic patient experience — through the entire Design Thinking process across two days, from setting up an AI toolkit to a tested concept, a compelling pitch and an embedding plan, using ChatGPT, Claude, Gemini and AI image and prototyping tools as a drafting and analysis partner while keeping real people and every decision human.

**What you built**

- An AI design-thinking toolkit — ChatGPT, Claude, Gemini and an image tool set up, a reusable design-prompt library, and a responsible, human-in-the-loop checklist.
- A framed and understood problem — a framed challenge and AI-value opportunity map, empathy research with sentiment analysis, an empathy map, personas, a point-of-view statement and How-Might-We questions.
- Ideas made tangible — a generated, scored and selected set of ideas, concept visuals of the strongest, and a storyboard, wireframe and service blueprint.
- Tested, told and delivered work — a usability test plan with A/B variations and feedback analysis, a compelling story and pitch, an AI-accelerated design-sprint plan, and success metrics for AI-supported design thinking.
- One connected Meridian Design Thinking Playbook that carries the whole challenge, stage by stage.

**What to do next**

- Rebuild the playbook for a real, non-confidential challenge of your own using the same prompts and templates.
- Introduce your saved design-prompt library to your team so everyone runs empathy, ideation and testing the same way.
- Keep your responsible-AI checklist visible at every stage — protect data, check for bias, and validate every AI insight and idea with real users.
- Always keep people and judgement in the loop: the AI drafts and analyses, but real users and the team own every insight, idea and decision.

---


## Next Steps

- First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.
- Second pass: rerun the key labs on your own real, non-confidential challenge, from toolkit and framing to testing, storytelling and metrics.
- Introduce your design-prompt library and responsible-AI checklist to your team so the practice sticks beyond the course.
- Run a short AI-accelerated design sprint on a live challenge to put the whole process into practice at speed.


## Glossary

- **Design Thinking** — A human-centred, iterative approach to solving problems by understanding people, framing the right problem, generating ideas, prototyping and testing with real users.
- **Empathise** — The first Design Thinking stage — deeply understanding the people you design for through research, observation and interviews rather than assumptions.
- **Define** — The second stage — synthesising research into a single, sharp, human-centred problem statement so you solve the right problem.
- **Ideate** — The third stage — generating a wide range of ideas before narrowing to the strongest ones to prototype.
- **Prototype** — The fourth stage — making ideas tangible cheaply (a storyboard, wireframe or mock flow) so they can be tested and learned from.
- **Test** — The fifth stage — putting prototypes in front of real users, learning what works, and iterating on the evidence.
- **Double diamond** — A model of the design process as two diamonds — exploring then framing the problem (Empathise, Define), then exploring then delivering the solution (Ideate, Prototype, Test).
- **Human-centred design** — Designing from a deep understanding of real people's needs, contexts and emotions, keeping users at the centre of every decision.
- **Empathy map** — A canvas capturing what a user says, thinks, does and feels, used to build shared understanding from research.
- **Persona** — A believable, research-based profile of a representative user group — their goals, needs, frustrations and context — used to keep design human-centred.
- **User research** — Gathering understanding of users through interviews, observation, surveys and reviews; AI helps plan it, draft questions and summarise findings.
- **Sentiment analysis** — Using AI to classify the sentiment and emotion in a large set of reviews, comments or responses, surfacing what people love and what frustrates them at scale.
- **Affinity clustering** — Grouping many raw research notes into themes and patterns so the recurring needs and pain points emerge from the noise; AI can draft the clusters.
- **Theme extraction** — Identifying and naming the recurring topics across a body of research or feedback.
- **Point-of-view (POV) statement** — A sharp, human-centred problem framing combining a user, their need and an insight, that guides ideation.
- **How-Might-We (HMW)** — Short, open questions generated from the point-of-view that reframe a problem as an opportunity and open up the solution space for ideation.
- **Brainstorming / ideation** — Generating many diverse ideas without early judgement; a generative AI assistant is a tireless partner for producing and remixing ideas in quantity.
- **Co-creation** — Generating ideas together — here, a human and an AI building on each other's suggestions and taking different perspectives.
- **Idea scoring** — Ranking ideas against criteria such as impact, effort and desirability to decide which to prototype; AI can draft the scoring, the team decides.
- **Concept visual** — A quick AI-generated image that makes an idea concrete enough for people to react to.
- **Storyboard** — A sequence of simple frames showing how a user experiences a solution step by step, used as an early prototype.
- **Wireframe** — A low-fidelity layout of a screen or interface showing structure and content without final visual design; AI and low-code tools can generate one fast.
- **Low-code / no-code prototyping** — Building a working or clickable-looking prototype with little or no programming, letting non-designers test ideas quickly.
- **Service blueprint** — A map of a service experience showing the user journey plus the behind-the-scenes steps and systems that support each moment.
- **Usability testing** — Observing real users attempting tasks with a prototype to find what works and what confuses them.
- **A/B testing** — Comparing two variations of a design with users to see which performs better against a goal.
- **Outcome prediction** — Using AI to estimate the likely result of a design change from feedback and data, as a signal to guide (not replace) real testing.
- **Design sprint** — A time-boxed process (classically five days) that runs a challenge from mapping and sketching through prototyping to testing; AI accelerates each step.
- **Storytelling / pitch** — Turning research, a framed problem and a tested solution into a clear, human narrative and a concise pitch that leads with the user and the impact.
- **Executive summary** — A short, hype-free summary for decision-makers: the challenge, the insight, the concept, the evidence and the recommended next step.
- **Generative AI assistant** — A general-purpose chat tool (ChatGPT, Claude, Gemini) that generates text drafts and analysis from a prompt.
- **AI image tool** — A tool that generates images from a text prompt (built into ChatGPT, Gemini or Copilot, or a dedicated tool like Adobe Firefly or Leonardo.Ai), used here for concept visuals and wireframes.
- **Prompt** — The instruction you give the assistant; a structured prompt with role, context, task, format and constraints produces a far better draft than a vague one.
- **Prompt library** — A saved, reusable set of prompt templates for the recurring design-thinking tasks, shared across the team.
- **Human-in-the-loop** — Keeping a person responsible for reviewing, correcting and approving every AI output, and validating it with real users, before it is used.
- **Hallucination** — A confident but false or invented statement from an AI, which is why every output must be fact-checked and validated.
- **Responsible AI use** — Using AI safely and ethically — protecting personal data, checking for bias and fairness, validating with real people, and being transparent about AI assistance.
