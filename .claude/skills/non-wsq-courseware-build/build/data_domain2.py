"""
Domain 2 — Empathise and Define with AI. Labs 4-6.

Lab 4 runs AI-assisted user research and sentiment analysis on the supplied
Meridian patient reviews and survey responses. Lab 5 synthesises that research
into an empathy map and personas. Lab 6 runs the Define stage — clustering the
insights into themes, then crafting a sharp point-of-view statement and
How-Might-We questions that open the solution space for ideation in Lab 7.
"""

PROJECT_NOTE = (
 "BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, "
 "the connected project you assemble across all 12 labs."
)

DOMAIN2 = [
 dict(
 num=4, topic=2,
 title="Research and Understand Users with AI — Research Plan and Sentiment Analysis",
 objective="Run the first half of the Empathise stage with AI: draft a user-research plan and an interview discussion guide, then run sentiment analysis on the supplied patient reviews and survey responses to surface what patients love and what frustrates them, grouped by stage of the visit.",
 desc="Design Thinking begins with understanding real people. In this lab you use AI to accelerate the research "
 "work on the Meridian challenge. You start by drafting a short user-research plan and an empathy-led interview "
 "discussion guide for patients — open, non-leading questions that explore each part of the visit and the "
 "feelings around it. You then run sentiment analysis on the supplied patient reviews and open-ended survey "
 "responses, asking the AI to classify the sentiment and emotion and surface what patients love and what "
 "frustrates them across booking, waiting, consult and follow-up. Crucially, you sanity-check the AI's analysis "
 "against the raw text yourself — an AI summary is a first draft, and small samples mislead. " + PROJECT_NOTE,
 build="A user-research plan and a 20-minute patient interview discussion guide (open, non-leading questions), and a sentiment analysis of the supplied reviews and survey responses — overall sentiment, main emotions, what patients love, top frustrations grouped by visit stage, and the most telling verbatim quotes — sanity-checked against the raw text.",
 services="ChatGPT / Claude / Gemini, the supplied Meridian patient reviews and survey responses (labs/reference-pack/), your Lab 2 prompt library, sentiment-analysis prompting, an interview-guide structure",
 steps=[
 ("Draft the research plan and interview guide. Ask your assistant to prepare an interview discussion guide for patients about their visit experience. Paste the prompt below.",
  "You are a UX researcher. We are redesigning the patient experience at Meridian, a neighbourhood clinic (booking, waiting, consult, follow-up). Draft a 20-minute patient interview discussion guide: a warm-up, 6-8 open, non-leading questions that explore each part of the visit and the feelings around it, and a wrap-up. Avoid leading questions and yes/no questions. Add three tips for interviewing with empathy."),
 ("Run sentiment analysis on real voice. Open the supplied reviews and survey responses (labs/reference-pack/meridian-patient-reviews.md) and paste them into the prompt below to classify sentiment and surface themes.",
  "You are analysing patient feedback. Here are patient reviews and open-ended survey responses for Meridian clinic: <PASTE THE REVIEWS AND RESPONSES>. Analyse them: (1) overall sentiment split (positive / neutral / negative) with an approximate proportion, (2) the main emotions expressed, (3) the top things patients love, (4) the top frustrations, grouped by stage of the visit (booking, waiting, consult, follow-up), and (5) three of the most telling verbatim quotes. Note where the sample is too small to be confident."),
 ("Sanity-check the analysis against the raw text yourself. Read a handful of the reviews and confirm the AI's sentiment and themes actually match what people wrote — correct anything the AI over-stated or invented. This is the human-in-the-loop step.", ""),
 ("Deepen one theme. Pick the single strongest frustration and ask the assistant to pull every supporting quote and phrase for it, so you understand it fully before you build an empathy map. Paste the prompt below.",
  "From the same feedback, focus on this frustration: <NAME THE FRUSTRATION>. List every review or response that touches it, the exact words patients used, which visit stage it sits in, and which patient groups seem most affected. Flag where the evidence is thin."),
 ("Save the research plan, interview guide and sentiment analysis as the first part of the Empathise section of your playbook. Note one line on the single strongest patient frustration and which patient group feels it most.", ""),
 ],
 test="You have an empathy-led interview guide (open, non-leading questions) and a sentiment analysis of the supplied feedback — overall sentiment, emotions, what patients love, frustrations grouped by visit stage and verbatim quotes — that you have checked against the raw text, with the strongest frustration identified, all saved in your playbook.",
 ),
 dict(
 num=5, topic=2,
 title="Synthesise Insights into an Empathy Map and Personas",
 objective="Run the second half of the Empathise stage with AI: turn your research and sentiment analysis into an empathy map (says, thinks, does, feels) and one or two research-grounded personas for the key patient groups, and plan how to validate them with real patients.",
 desc="Research only helps if it becomes shared understanding. In this lab you synthesise your Lab 4 findings "
 "into the classic empathy artefacts. You ask the AI to build an empathy map for a typical Meridian patient — "
 "what they say, think, do and feel — keeping every item grounded in the feedback and marking every inference "
 "to check. You then generate one or two personas that represent distinct patient groups (for example a busy "
 "working parent and an older patient less confident with digital tools), each with goals, frustrations, "
 "context and a memorable quote. Because an AI persona is a hypothesis and never a real user, you finish by "
 "planning exactly which details you must confirm through the real interviews from Lab 4. " + PROJECT_NOTE,
 build="An empathy map (says / thinks / does / feels) for a typical Meridian patient, one or two research-grounded personas for the key patient groups, and a clear validation plan naming which AI-generated details must be confirmed with real patients.",
 services="ChatGPT / Claude / Gemini, your Lab 4 sentiment analysis and interview guide, an empathy-map structure (says/thinks/does/feels), persona prompting",
 steps=[
 ("Build the empathy map. Ask the assistant to synthesise your research into an empathy map for a typical Meridian patient. Paste the prompt below (paste your Lab 4 analysis where shown).",
  "From this patient feedback analysis — <PASTE YOUR LAB 4 SENTIMENT ANALYSIS> — build an empathy map for a typical Meridian patient. FORMAT: four sections — SAYS (quotes and phrases), THINKS (beliefs and worries, some unspoken), DOES (actions and behaviours), FEELS (emotions, at which points). Keep every item grounded in the feedback, and mark any item that is an inference we should verify with real patients."),
 ("Generate personas for the key groups. Ask the assistant to draft one or two personas that represent distinct patient groups from the research. Paste the prompt below.",
  "Based on the feedback and empathy map, draft two distinct patient personas for Meridian — for example a busy working parent and an older patient less confident with digital tools. For each: a name and one-line summary, goals for a clinic visit, key frustrations (tied to the feedback), context (tech comfort, schedule, support), and one memorable quote. Flag which details are assumptions we must confirm with real patients."),
 ("Strip the stereotypes. Review the personas critically: remove any detail that is a stereotype rather than something the research supports, and make the two personas genuinely distinct. This is your judgement, not the AI's.", ""),
 ("Draft interview questions per persona. For each persona, ask the assistant for three interview questions tailored to them, so your Lab 4 guide can be adapted to each group. Paste the prompt below.",
  "For each of our two Meridian personas <NAME THEM>, write three interview questions tailored to that person's likely goals and frustrations, that we could add to our patient interview guide. Keep them open and non-leading."),
 ("Plan validation. Note in your playbook exactly which parts of the empathy map and personas are AI inferences you must confirm through real interviews — an AI persona is a hypothesis to test, not a finding.", ""),
 ("Save the empathy map, personas, per-persona questions and validation notes as the second part of the Empathise section of your playbook. Note one line on the persona whose problem you most want to solve.", ""),
 ],
 test="You have an empathy map grounded in the feedback with inferences marked, one or two distinct research-grounded personas with goals, frustrations, context and a quote, per-persona interview questions, and a clear note of which AI-generated details must be validated with real patients — all saved as the Empathise section of your playbook.",
 ),
 dict(
 num=6, topic=2,
 title="Define the Problem — Cluster Insights, Craft the Point-of-View and How-Might-We Questions",
 objective="Run the Define stage with AI: cluster the empathy research into themes, synthesise a single sharp human-centred point-of-view statement, and generate a set of How-Might-We questions that open the solution space for ideation.",
 desc="A well-run Empathise stage produces a lot of raw insight; Define turns it into one sharp problem worth "
 "solving. In this lab you use AI to cluster your Lab 4-5 research into themes (affinity clustering), naming the "
 "recurring needs and pain points behind the Meridian patient experience. You then synthesise a human-centred "
 "point-of-view statement — user, need and insight — that frames the right problem without smuggling in a "
 "solution. Finally you turn the point-of-view into a set of How-Might-We questions that reframe the problem as "
 "an opportunity and open up ideation in Lab 7. You keep the human judgement central: you choose which theme to "
 "focus on and you own the final problem framing. " + PROJECT_NOTE,
 build="A themed clustering of the empathy research, a single sharp human-centred point-of-view statement (user + need + insight), and a set of How-Might-We questions (with 3 selected) ready to drive ideation.",
 services="ChatGPT / Claude / Gemini, your Lab 4-5 empathy map and personas, affinity-clustering prompting, a point-of-view statement structure (user + need + insight), How-Might-We generation",
 steps=[
 ("Cluster the insights into themes. Paste your Empathise findings into the prompt below to run an affinity clustering.",
  "You are synthesising design research. Here are our empathy map, personas and feedback themes for the Meridian clinic challenge: <PASTE YOUR EMPATHISE FINDINGS>. Cluster the insights into 4-6 themes. For each theme: a short name, the pattern it captures, the user need behind it, and the evidence (which findings support it). Order the themes by how strongly the evidence supports them, and flag any theme that rests on thin evidence."),
 ("Choose your focus. From the themes, decide which one problem area you will frame and solve — the choice is yours, guided by user impact and the challenge scope, not the AI's. Note why you chose it.", ""),
 ("Craft the point-of-view. Ask the assistant to draft several human-centred point-of-view statements for your chosen theme. Paste the prompt below.",
  "For our chosen theme <NAME THE THEME>, draft three human-centred point-of-view statements in the form: [a specific user] needs [a need, as a verb] because [a surprising insight from the research]. Keep them free of any solution. After the three, explain which is sharpest and why. Base every statement on our research, not on assumptions."),
 ("Refine and pick one. Edit the wording yourself so the point-of-view names a real user, a genuine need and a true insight from the research — then commit to a single POV statement and save it.", ""),
 ("Generate How-Might-We questions. Turn your POV into opportunity questions with the prompt below.",
  "Turn this point-of-view statement into How-Might-We questions: <PASTE YOUR POV>. Generate 8-10 How-Might-We questions at different scopes — some narrow and concrete, some broad and ambitious — that open up the solution space without prescribing a solution. Then group them and recommend the 3 that best balance impact and openness for a brainstorming session."),
 ("Quality-check the framing. Confirm your POV and HMW questions still point at the user's real problem and do not hide a pre-baked solution. Trim any HMW that is really a solution in disguise.", ""),
 ("Save the themes, your chosen focus, the final point-of-view statement and the selected How-Might-We questions as the Define section of your playbook. Note one line on the How-Might-We question you will ideate against first.", ""),
 ],
 test="You have a themed clustering of the research, a single sharp human-centred point-of-view statement built from a real user, need and insight, and a set of How-Might-We questions (with 3 selected) that open the solution space without prescribing a solution — all saved as the Define section of your playbook.",
 ),
]
