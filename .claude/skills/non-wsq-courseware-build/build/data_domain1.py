"""
Domain 1 — Foundations of Design Thinking and Generative AI. Labs 1-3.

THE CONNECTED PROJECT STARTS HERE, IN LAB 1.

Every lab in this course takes one connected deliverable — the Meridian Design
Thinking Playbook, for a fictional neighbourhood clinic redesigning its patient
experience — one stage further through the Design Thinking process. Lab 1 sets up
ChatGPT, Claude, Gemini and an AI image tool as a design-thinking toolkit and
captures the challenge brief; Lab 2 builds the structured-prompting habit and a
responsible-AI checklist; Lab 3 maps the AI-accelerated process and frames the
challenge. A Meridian challenge brief with sample inputs is supplied; use your
own non-confidential challenge instead wherever you prefer.
"""

SCENARIO = (
 "Meridian Community Health is a fictional neighbourhood clinic. Patients love the caring staff but are "
 "frustrated by the visit experience: booking an appointment is confusing and slow, the waiting room is "
 "crowded and it is never clear how long the wait will be, consultations feel rushed, and many patients leave "
 "unsure of their follow-up care. Meridian's small improvement team wants to redesign the end-to-end patient "
 "experience — book, arrive and wait, consult, and follow-up — in a human-centred way, and has asked you to "
 "run the project using Design Thinking with generative AI. Across this course you take the challenge through "
 "all five stages — Empathise, Define, Ideate, Prototype and Test — and on into storytelling, an "
 "AI-accelerated design sprint and delivery, assembling a Meridian Design Thinking Playbook. A challenge brief "
 "and sample inputs (patient reviews, survey responses and usability feedback) are supplied in "
 "labs/reference-pack/. Use this scenario only if you cannot use a real, non-confidential challenge of your "
 "own; your own challenge is always welcome."
)

PROJECT_NOTE = (
 "BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, "
 "the connected project you assemble across all 12 labs."
)

DOMAIN1 = [
 dict(
 num=1, topic=1,
 title="Set Up Your AI Design-Thinking Toolkit and Explore the Popular GenAI Tools",
 objective="Sign in to ChatGPT, Claude, Gemini and an AI image tool, explore how the popular generative AI tools differ on a design task, capture the Meridian challenge brief in your own words, and set up the playbook folder you use in every later lab.",
 desc="This lab gets your toolkit ready and gives you a feel for the popular generative AI tools before any "
 "design work begins. You sign in to your chosen generative AI assistants (ChatGPT, Claude and Gemini) and "
 "confirm an AI image tool is ready, then give the same simple design task to each so you can see how they "
 "differ in tone, structure and usefulness for design work. You read the supplied Meridian challenge brief and "
 "capture it in your own words as a short design brief, and you note the strengths of each tool for the stages "
 "ahead. By the end you have a working toolkit, a first feel for ChatGPT, Claude, Gemini and image generation, "
 "a captured challenge brief, and a playbook folder to hold everything. " + PROJECT_NOTE,
 build="A ready toolkit (assistants and an image tool signed in and tested), a short written comparison of how ChatGPT, Claude and Gemini handled the same design task, a captured Meridian challenge brief in your own words, and a Meridian-Design-Thinking-Playbook folder — all saved together.",
 services="ChatGPT (chat.openai.com), Claude (claude.ai), Gemini (gemini.google.com), an AI image tool (image generation in ChatGPT, Gemini, Copilot or a dedicated tool), the supplied Meridian challenge brief, a documents or notes folder",
 steps=[
 ("Create a project folder on your machine called 'Meridian-Design-Thinking-Playbook' so every output you make across the course stays together. Sign in to your chosen assistants (chat.openai.com, claude.ai, gemini.google.com) in separate tabs and confirm your AI image tool is available (image generation in ChatGPT or Gemini, Microsoft Copilot/Designer, or a dedicated tool such as Adobe Firefly or Leonardo.Ai).", ""),
 ("Test the toolkit so you know it responds. Send the simple prompt below to at least one assistant, then generate one test image in your image tool so you know it works.",
  "Hello — I'm about to run a design thinking project to redesign a community health clinic's patient experience. In one short paragraph, remind me what the five stages of Design Thinking are and what each is for."),
 ("Explore the popular GenAI tools by giving the SAME design task to each you have access to (ChatGPT, Claude, Gemini). Paste the prompt below into each, then compare the answers.",
  "You are a service design coach. In under 150 words, explain to a small clinic team how generative AI can help at each of the five Design Thinking stages when redesigning a patient experience. Use plain language and one concrete example per stage."),
 ("Compare and note the differences. In two or three lines in your playbook, note how the tools differed — length, tone, structure, how concrete each was — and which felt most useful for design work. This is your first evidence that the prompt and your review matter more than which tool you pick.", ""),
 ("Open the supplied Meridian challenge brief (labs/reference-pack/meridian-challenge-brief.md). Read it, then ask an assistant to help you restate the challenge in your own words as a short design brief. Paste the prompt below (paste the brief where shown).",
  "You are a design thinking coach. Here is a challenge brief for a clinic redesign: <PASTE THE MERIDIAN BRIEF>. Restate it as a crisp one-paragraph design brief in plain language: who we are designing for, what the problem is, and what a good outcome looks like. Keep it human-centred and free of solutions."),
 ("Note the strengths of each tool for the work ahead — for example which you would reach for to analyse long feedback, which to brainstorm, which to generate images — so you can choose deliberately in later labs. Save the tool notes and your captured design brief as the opening pages of your playbook.", ""),
 ],
 test="You can send a prompt and get a reply in at least one assistant and generate a test image, you have compared how ChatGPT, Claude and Gemini handled the same design task, and you have captured the Meridian challenge in your own words as a short design brief — all saved in your Meridian-Design-Thinking-Playbook folder.",
 ),
 dict(
 num=2, topic=1,
 title="Write Effective Design Prompts and Apply Responsible, Human-in-the-Loop AI",
 objective="Learn the structured design-prompt pattern (role, context, task, format, constraints), turn a weak prompt into a strong one, build a small reusable prompt library, and write a responsible, human-in-the-loop AI checklist you apply to every output for the rest of the course.",
 desc="Prompting is the core skill of the course, and responsible use is the discipline that keeps it safe. In "
 "this lab you learn the structured design-prompt pattern — role, context, task, format, constraints — by "
 "improving a deliberately weak prompt and seeing how much more usable the structured draft is. You then save a "
 "reusable prompt template with clearly marked slots and build a small prompt library for the recurring "
 "design-thinking tasks, so you can reuse it in every later lab. Finally you write a short responsible, "
 "human-in-the-loop AI checklist — protect data, check for bias, validate with real people, be transparent — "
 "and apply it to every AI output for the rest of the course. " + PROJECT_NOTE,
 build="A weak-vs-structured prompt example that shows the difference, a reusable structured design-prompt template with marked slots, a small prompt library for recurring design tasks, and a one-page responsible, human-in-the-loop AI checklist — all saved in your playbook.",
 services="ChatGPT / Claude / Gemini, the structured prompt pattern (role, context, task, format, constraints), a reusable prompt template, a responsible-AI checklist",
 steps=[
 ("Feel the difference structure makes. First send the vague version ('How can AI help with design thinking for a clinic?') to an assistant, then send the structured version below, and compare how much more usable the second draft is.",
  "You are an experienced service designer. CONTEXT: we are redesigning the patient experience at Meridian, a neighbourhood clinic; patients find booking confusing, waits unclear, consults rushed and follow-up forgotten. TASK: list the five Design Thinking stages and, for each, name one specific way a generative AI tool could help us on this clinic challenge. FORMAT: a table with columns Stage, How AI helps, What a human must still own. CONSTRAINTS: be concrete to this clinic; do not invent facts about Meridian beyond the brief."),
 ("Save a reusable prompt template with clearly marked slots so you can reuse it in every later lab: [ROLE], [CONTEXT], [TASK], [FORMAT], [CONSTRAINTS]. Ask the assistant to give you a clean blank template, then save it in your folder.", ""),
 ("Build a small prompt library. Ask the assistant to help you draft reusable templates for the recurring design-thinking tasks you will meet in this course. Paste the prompt below, then save the library.",
  "Using the pattern ROLE / CONTEXT / TASK / FORMAT / CONSTRAINTS with [square-bracket] slots, draft 5 reusable prompt templates for these recurring design-thinking tasks: (1) sentiment analysis of user feedback, (2) building an empathy map, (3) brainstorming ideas from a How-Might-We question, (4) drafting a usability test plan, and (5) writing an executive summary. Keep each template short and clearly slotted."),
 ("Compare across tools if you can. Run your structured Step 1 prompt in a second assistant and note which gave the more useful, more grounded draft and any differences in tone or format. If you only have one, note its strengths for design work.", ""),
 ("Write a short responsible, human-in-the-loop AI checklist to apply to every output for the rest of the course: protect personal and patient data (never paste real records), check every AI insight and persona against real people, watch for bias and invented detail, and be transparent about AI assistance. Save it as a page of your playbook.", ""),
 ("Save the weak-vs-structured example, your prompt template, your prompt library and your responsible-AI checklist together. Keep the checklist open beside you for every later lab.", ""),
 ],
 test="You have a weak-vs-structured prompt example that clearly shows the difference, a reusable structured design-prompt template with marked slots, a small prompt library of 4-5 templates for the recurring tasks, and a one-page responsible, human-in-the-loop AI checklist — all saved in your playbook.",
 ),
 dict(
 num=3, topic=1,
 title="Map the AI-Accelerated Design Thinking Process and Frame Your Challenge",
 objective="Explore real-world use cases across sectors, sharpen the Meridian challenge into a clear scope with a target user and success measures, and build an opportunity map that shows where generative AI adds the most value across the five stages of the AI-accelerated Design Thinking process.",
 desc="Before running the process you need a well-framed challenge and a plan for where AI helps. In this lab "
 "you first use your assistant to explore how AI-powered Design Thinking is applied across product, education, "
 "healthcare and F&B, and pull out the patterns that apply to a clinic. You then sharpen the Meridian "
 "challenge: who exactly you are designing for, the scope (which parts of the visit), what is out of scope, and "
 "what a good outcome would look like. Finally you build an opportunity map across the five stages — Empathise, "
 "Define, Ideate, Prototype, Test — naming for each stage where generative AI's speed and breadth add value on "
 "this challenge and where a human must stay in control. This map is your plan for the AI-accelerated process "
 "and guides the rest of the course. " + PROJECT_NOTE,
 build="A short scan of AI-powered Design Thinking use cases across sectors, a sharpened Meridian challenge statement (target user, scope, out-of-scope, success measures), and an opportunity map showing where generative AI adds value across the five Design Thinking stages, with responsible-AI safeguards.",
 services="ChatGPT / Claude / Gemini, your Lab 1 challenge brief and Lab 2 prompt library, a challenge-framing structure (user, scope, success), an opportunity-map table across the five stages",
 steps=[
 ("Explore use cases to learn what is possible. Ask your assistant for real-world patterns of AI-powered Design Thinking across sectors and what transfers to a clinic. Paste the prompt below.",
  "You are an innovation consultant. Give me a short scan of how AI-powered Design Thinking is used across four sectors — product design, education, healthcare and F&B. For each, give one concrete example of AI helping a design team, then finish with three patterns from these examples that would transfer to redesigning a community clinic's patient experience. Keep it concrete and realistic."),
 ("Sharpen the challenge. Ask the assistant to help you turn the Meridian brief into a tightly framed challenge with a target user, scope, out-of-scope and success measures. Paste the prompt below (paste your Lab 1 design brief where shown).",
  "You are a service designer. Here is our clinic design brief: <PASTE YOUR LAB 1 BRIEF>. Help me frame it sharply. Propose: (1) the primary user we should focus on and why, (2) the scope — which parts of the patient visit we will redesign, (3) what is explicitly out of scope for this project, and (4) three measurable outcomes that would tell us the redesign worked. Give options where it helps and explain your reasoning."),
 ("Review and decide. From the AI's options, choose the primary user, the scope, the out-of-scope boundary and the success measures yourself — these are your calls, not the AI's. Write your final framed challenge in one short paragraph in your playbook.", ""),
 ("Build the opportunity map. Ask the assistant to map where AI adds value across the five stages for this specific challenge. Paste the prompt below.",
  "For our framed Meridian clinic challenge, build an opportunity map across the five Design Thinking stages. FORMAT: a table with columns Stage (Empathise, Define, Ideate, Prototype, Test), Where generative AI adds most value here, The specific AI tool or technique, and What a human must own at this stage. Be specific to a clinic patient-experience redesign and honest about where AI helps little."),
 ("Pressure-test the map with a responsible-AI lens. Ask the assistant where using AI on this challenge could introduce bias, miss vulnerable patients, or over-rely on invented data — and how to guard against each. Add the safeguards to your map.",
  "Review our opportunity map critically. For a clinic patient-experience redesign, where could relying on AI introduce bias, overlook vulnerable or less digitally-confident patients, or substitute invented data for real user contact? List the top risks and a practical safeguard for each, so we keep the process human-centred and fair."),
 ("Finalise: keep the sector scan, your framed challenge and the opportunity map (with safeguards) as one section of your playbook. Note one line on which two stages you expect AI to help most on this challenge, and why.", ""),
 ],
 test="You have a short cross-sector use-case scan, a sharply framed Meridian challenge (target user, scope, out-of-scope and measurable success), and an opportunity map across the five stages showing where generative AI adds value and where humans stay in control, with responsible-AI safeguards noted — saved in your playbook.",
 ),
]
