"""
Domain 4 — Test, Story-tell and Deliver with AI. Labs 10-12.

Lab 10 runs the Test stage — a usability test plan, A/B variations and AI
feedback analysis — and decides what to iterate. Lab 11 crafts a compelling
story, pitch and executive summary from the whole project. Lab 12 runs an
AI-accelerated design sprint plan, defines success metrics, plans how to embed
AI-supported Design Thinking, and assembles and presents the Meridian Design
Thinking Playbook — the end-to-end deliverable the course set out to build.
"""

PROJECT_NOTE = (
 "BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, "
 "the connected project you assemble across all 12 labs."
)

DOMAIN4 = [
 dict(
 num=10, topic=4,
 title="Test Ideas, Gather Feedback and Iterate with AI",
 objective="Run the Test stage with AI: draft a usability test plan and tasks for your prototype, generate A/B variations to compare, use AI to analyse feedback and predict likely outcomes as a signal, and decide what to iterate and which stage to loop back to.",
 desc="Testing is where assumptions meet reality. In this lab you use AI to plan and learn from testing your "
 "Meridian prototype. You first draft a usability test plan focused on your riskiest assumption from Lab 9: what "
 "you want to learn, the tasks you will ask patients to attempt, and what to observe. You then generate two A/B "
 "variations of your key touchpoint so you have a real comparison. Next you use AI to analyse feedback — either "
 "the supplied sample usability feedback or notes from a quick peer test in the room — surfacing patterns, "
 "severity and what to fix, and asking the AI to predict likely outcomes as a signal, never a substitute for "
 "real testing. Finally you decide what to iterate, closing the loop back toward Empathise or Ideate — Design "
 "Thinking is iterative, not a straight line. " + PROJECT_NOTE,
 build="A usability test plan (learning goal, tasks, what to observe) for your prototype, two A/B variations of a key touchpoint, an AI analysis of usability feedback (patterns, severity, ranked fixes) with a clearly-labelled prediction signal, and a prioritised iteration list naming the stage to loop back to.",
 services="ChatGPT / Claude / Gemini for the test plan and analysis, an image or text tool for A/B variations, the supplied sample usability feedback (labs/reference-pack/), a usability-test structure, a feedback-analysis prompt",
 steps=[
 ("Draft the usability test plan. Focus it on the riskiest assumption from Lab 9. Paste the prompt below.",
  "You are a usability researcher. We are testing this prototype: <DESCRIBE YOUR PROTOTYPE>. Our riskiest assumption is: <PASTE YOUR RISKIEST ASSUMPTION>. Draft a lightweight usability test plan: the single learning goal, 3-4 realistic tasks to ask patients to attempt, what to observe for each (success, hesitation, errors, quotes), and 3 short post-task questions. Keep it runnable with 5 patients in a clinic waiting room."),
 ("Create A/B variations to compare. Generate two versions of your key touchpoint so the test has a real choice. Paste the prompt below (or produce two wireframe images).",
  "Create two variations, A and B, of our clinic <TOUCHPOINT, e.g. waiting-time display>, differing in one clear way (for example: A shows an exact estimated minutes figure; B shows a simple position-in-queue and a calm status message). For each, describe the layout and the single hypothesis it tests. Then say what result would make us prefer A over B, or B over A."),
 ("Analyse feedback with AI. Use the supplied sample usability feedback (labs/reference-pack/meridian-usability-feedback.md), or run a 5-minute peer test in the room and use those notes. Paste it into the prompt below.",
  "Analyse this usability test feedback for our clinic prototype: <PASTE THE FEEDBACK OR YOUR PEER-TEST NOTES>. Give me: (1) the main patterns across participants, (2) each usability issue with a severity (blocker / major / minor) and the evidence, (3) what worked well, and (4) the top 3 changes to make next, ranked. Be honest where the sample is too small to conclude."),
 ("Ask for an outcome-prediction signal — and treat it as a signal only. Prompt the AI to predict which variation and which fix would most improve patient experience, and note explicitly that this must be confirmed with real testing.",
  "Based on the feedback and our two variations, predict which variation is likely to work better for our patients and which single change would most improve the experience, with your reasoning and confidence. Remind me clearly that this is a prediction to validate with real patients, not a conclusion."),
 ("Sanity-check against real people, then decide what to iterate. Confirm the AI's severity ratings and prediction match what a real patient would feel, then write the prioritised changes you would make and note which stage you would loop back to (often Empathise or Ideate).", ""),
 ("Save the test plan, A/B variations, feedback analysis, prediction signal and iteration list as the Test section of your playbook. Note one line on what you would change first and why.", ""),
 ],
 test="You have a focused usability test plan, two A/B variations of a key touchpoint with a clear hypothesis each, an AI analysis of feedback (patterns, severity, ranked fixes) with a clearly-labelled prediction signal you sanity-checked, and a prioritised iteration list naming the stage to loop back to — all saved as the Test section of your playbook.",
 ),
 dict(
 num=11, topic=4,
 title="Craft a Compelling Story and Pitch with AI",
 objective="Use AI to turn the whole project into a compelling, human narrative and a concise pitch: a story arc that leads with the patient and the insight, a short pitch deck outline, and an executive summary for clinic leadership — all honest and free of hype.",
 desc="A tested concept only creates change if the story does. In this lab you use AI to turn the arc of your "
 "Meridian project — the patient, the frustration, the insight, the concept and what testing showed — into a "
 "clear, human narrative that leads with the user and the impact rather than the process. You draft a short "
 "story arc, then a concise pitch deck outline (problem, insight, concept, evidence, ask), then a one-page "
 "executive summary for clinic leadership. Throughout you keep the AI honest: it drafts and structures, but you "
 "insist on plain language, real evidence from your testing, and a clear statement of what still needs "
 "validating — a pitch that over-claims destroys the trust the whole project depends on. " + PROJECT_NOTE,
 build="A compelling story arc of the Meridian project (patient → frustration → insight → concept → evidence), a concise pitch deck outline for clinic leadership, and a one-page executive summary that is clear, honest and free of hype.",
 services="ChatGPT / Claude / Gemini for the narrative, pitch and summary, your saved sections from Labs 1-10, a story-arc structure, a pitch-deck outline, your Lab 2 executive-summary template",
 steps=[
 ("Draft the story arc. Ask the assistant to turn your project into a human narrative. Paste the prompt below (paste your key outputs where shown).",
  "You are a design storyteller. Here is the arc of our Meridian clinic project — the patient, the frustration, the insight we found, the concept we chose, and what testing showed: <PASTE YOUR KEY OUTPUTS>. Turn it into a compelling 5-beat story that leads with a real patient and their frustration, reveals the insight, introduces the concept, and shows the evidence. Keep it human, concrete and free of jargon. End on the change it would make to a patient's visit."),
 ("Build the pitch outline. Ask the assistant for a concise pitch deck structure aimed at clinic leadership. Paste the prompt below.",
  "Draft a concise pitch deck outline (6-8 slides) for clinic leadership to fund a small pilot of our concept. For each slide: a headline and one line of content. Cover the problem, the patient insight, the concept, what testing showed, the cost/effort, the ask, and how we'll measure success. Front-load the problem, insight and ask so the first two minutes land."),
 ("Sharpen the narrative yourself. Edit the story and pitch so every claim is backed by your real research and testing, cut anything that over-claims, and make sure a busy clinic manager gets the point in the first two minutes. This is your judgement, not the AI's.", ""),
 ("Write the executive summary. Using your Lab 2 executive-summary template, ask the assistant to draft a one-page summary for leadership. Paste the prompt below.",
  "Write a one-page executive summary for clinic leadership about our Meridian design project: the challenge, what we learned about patients, the problem we framed, the concept we chose, what testing showed, and our recommended next step and how we will measure it. Keep it clear, honest, and free of hype. Note plainly what still needs validation with real patients."),
 ("Do a truth pass. Read the story, pitch and summary together and confirm every number and claim traces back to something you actually produced in Labs 1-10. Mark anything still to be validated rather than letting it read as done.", ""),
 ("Save the story arc, pitch outline and executive summary as the Story-tell section of your playbook. Note one line on the single sentence you would open the pitch with.", ""),
 ],
 test="You have a compelling 5-beat story arc that leads with a real patient and the insight, a concise pitch deck outline for leadership, and a one-page executive summary — all backed by your real research and testing, honest about what still needs validating, and saved as the Story-tell section of your playbook.",
 ),
 dict(
 num=12, topic=4,
 title="Run an AI-Accelerated Design Sprint, Measure Success and Assemble the Playbook",
 objective="Plan how to run the whole process as a fast AI-accelerated design sprint, define success metrics for AI-supported Design Thinking, plan how to embed the practice and its responsible-AI guardrails, and assemble and present the complete Meridian Design Thinking Playbook.",
 desc="The final lab turns the work into a repeatable, fast practice and a finished deliverable. First you use AI "
 "to design an AI-accelerated design sprint — a time-boxed plan that compresses the five stages into a few days, "
 "naming where AI accelerates each step — so the team can rerun the whole process at speed on the next "
 "challenge. Then you define metrics that show whether AI-supported Design Thinking is working: process "
 "(time-to-insight, ideas tested), quality (how grounded the work is in real users) and outcome (the "
 "patient-experience measures you set in Lab 3). You plan how to embed the practice and its responsible-AI "
 "guardrails — a reusable prompt library and the human-in-the-loop checklist — into how Meridian works. "
 "Finally you assemble the whole playbook into one clean, presented document with your executive summary at the "
 "front. " + PROJECT_NOTE,
 build="An AI-accelerated design-sprint plan (a time-boxed schedule with AI's role at each step), a set of success metrics (process, quality, outcome) matched to your Lab 3 measures, an embedding plan with a reusable prompt library and responsible-AI guardrails, and the complete, assembled and presented Meridian Design Thinking Playbook.",
 services="ChatGPT / Claude / Gemini for the sprint plan, metrics, embedding plan and assembly, your saved sections from Labs 1-11, a design-sprint structure, a metrics framework (process / quality / outcome), your prompt library and responsible-AI checklist",
 steps=[
 ("Design an AI-accelerated design sprint. Ask the assistant to compress the whole process into a fast, time-boxed sprint plan. Paste the prompt below.",
  "You are a design sprint facilitator. Design a 4-day AI-accelerated design sprint that a small clinic team could run to take a new challenge from understanding to a tested concept. For each day: the goal, the Design Thinking stages covered, the key activities, and exactly where generative AI accelerates the work (and where a human must stay in control). Keep it realistic for a team of 3-4 with limited time."),
 ("Define success metrics. Ask the assistant to propose metrics for AI-supported Design Thinking on this challenge. Paste the prompt below.",
  "For our AI-supported Design Thinking project to redesign the Meridian patient experience, propose a small set of success metrics across three types: PROCESS (e.g. time-to-insight, ideas generated and tested), QUALITY (e.g. how grounded the work is in real users, bias checks done), and OUTCOME (tie these to the success measures we set when framing the challenge in Lab 3). For each metric: what it measures, how to measure it simply, and a sensible target. Warn against any metric that could be gamed."),
 ("Choose your metrics and plan to embed the practice. Pick the handful you would actually track (the AI proposes, you decide, and the outcome metrics must match your Lab 3 measures), then ask the assistant to help make this a repeatable habit. Paste the prompt below.",
  "Help me plan how Meridian's team can embed AI-supported Design Thinking into how they work. Cover: (1) a reusable prompt library — list the 6-8 core prompts from an empathy-to-delivery project worth saving as templates, (2) the responsible-AI guardrails to keep at every stage (data protection, bias checks, validating AI outputs with real people, transparency), and (3) three practical steps to make this a habit, not a one-off. Keep it realistic for a small, busy team."),
 ("Build your prompt library. Collect the best prompts you actually used across Labs 1-11 into one reusable library with marked slots, building on the library you started in Lab 2, so your team can rerun the whole process on the next challenge. Save it in your playbook.", ""),
 ("Assemble the playbook. Gather every saved section (toolkit and checklist, prompts, framing and opportunity map, Empathise, Define, Ideate, Prototype, Test, Story-tell, sprint plan, metrics and embedding) into one document in order, with your Lab 11 executive summary at the front. Do a final consistency pass so it reads as one connected story from challenge to tested solution, every AI output has been reviewed, and the responsible-AI guardrails are visible.", ""),
 ("Save the complete, assembled and presented Meridian Design Thinking Playbook — with the sprint plan, metrics, embedding plan, prompt library and executive summary. This is the end-to-end deliverable the course set out to build. Note one line on the first challenge you will apply this playbook to next.", ""),
 ],
 test="You have an AI-accelerated design-sprint plan, a small set of success metrics across process, quality and outcome (matched to your Lab 3 measures), an embedding plan with a reusable prompt library and responsible-AI guardrails, and the complete, assembled and presented Meridian Design Thinking Playbook with your executive summary at the front — the end-to-end deliverable the course set out to build.",
 ),
]
