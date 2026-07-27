"""
Domain 3 — Ideate and Prototype with AI. Labs 7-9.

Lab 7 runs the Ideate stage — generating ideas at scale with AI, taking
different perspectives and remixing to push past the obvious. Lab 8 selects,
refines and visualises the strongest concepts with a scoring matrix and AI
concept visuals. Lab 9 runs the Prototype stage — turning a chosen concept into
a storyboard, a low-fidelity AI/low-code wireframe and a service blueprint, and
naming the riskiest assumption to test in Lab 10.
"""

PROJECT_NOTE = (
 "BUILDING BLOCK — what you create in this lab becomes part of your Meridian Design Thinking Playbook, "
 "the connected project you assemble across all 12 labs."
)

DOMAIN3 = [
 dict(
 num=7, topic=3,
 title="Generate Ideas at Scale with AI — Brainstorm, Perspectives and Remix",
 objective="Run the first half of the Ideate stage with AI: use generative AI to brainstorm many diverse ideas against your How-Might-We question, take different perspectives to push past the obvious, and combine and remix ideas into bolder concepts.",
 desc="Ideation is about quantity and diversity before judgement, and generative AI is a natural brainstorming "
 "partner. In this lab you take the How-Might-We question from Lab 6 and use AI to generate a large, varied set "
 "of ideas, deliberately pushing past the first obvious answers by prompting for different perspectives (a "
 "rushed nurse, an anxious patient, a receptionist, a near-zero-budget lens) and by combining and remixing "
 "ideas. The point is range: a wall of options you and the team can react to. You keep quantity and novelty "
 "ahead of judgement here — scoring and selecting come next, in Lab 8. " + PROJECT_NOTE,
 build="A large, varied idea list generated from your How-Might-We question, a set of cross-perspective ideas that a single lens would miss, and a handful of bolder combined concepts that merge two or three ideas into something stronger.",
 services="ChatGPT / Claude / Gemini for idea generation, your Lab 6 How-Might-We questions, perspective and remix prompting",
 steps=[
 ("Brainstorm in quantity. Paste your selected How-Might-We question into the prompt below to generate a wide first set of ideas.",
  "You are an ideation partner. Our How-Might-We question is: <PASTE YOUR HMW>. Generate 20 diverse ideas to address it, ranging from small quick wins to ambitious rethinks. Keep each idea to one line. Do not evaluate them yet — aim for range and novelty, not safety. Avoid repeating the same idea in different words."),
 ("Push past the obvious with perspectives. Ask the AI to ideate from different viewpoints so you get ideas a single lens would miss.",
  "Now generate 10 more ideas for the same How-Might-We question, but from specific perspectives: 3 as a rushed nurse, 3 as an anxious first-time patient, 2 as a receptionist, and 2 under a 'near-zero budget' constraint. Label each idea with its perspective. These should feel different from generic ideas."),
 ("Combine and remix. Ask the AI to build a few bolder concepts by combining your most promising ideas.",
  "From all the ideas so far, propose 5 combined concepts that merge two or three individual ideas into something stronger. For each, give it a short name, one sentence on what it is, and one sentence on why it could work for our patients. Note which individual ideas each concept combines."),
 ("Stretch with an extreme constraint. Push the solution space once more by asking for ideas under a deliberately extreme framing, to break the obvious-answer rut. Paste the prompt below.",
  "Generate 5 more ideas under a deliberately extreme constraint: 'what if patients never had to wait at all?' Keep each to one line, and note for each whether any part of it could realistically apply to Meridian."),
 ("Save the full idea list — the 20, the perspective ideas, the combined concepts and the stretch ideas — as the first part of the Ideate section of your playbook. Note one line on the 6-8 ideas that feel most promising to carry into scoring.", ""),
 ],
 test="You have a large and varied idea set from your How-Might-We question, including cross-perspective ideas and a handful of remixed combined concepts, plus a few stretch ideas, and a shortlist of the 6-8 most promising to score next — all saved as the first part of the Ideate section of your playbook.",
 ),
 dict(
 num=8, topic=3,
 title="Select, Refine and Visualise Concepts with AI",
 objective="Run the second half of the Ideate stage with AI: score and rank your shortlisted ideas against clear criteria, refine and select the two or three concepts to prototype, and use an AI image tool to turn them into quick concept visuals people can react to.",
 desc="Ideation narrows as well as widens. In this lab you take the shortlist from Lab 7 and use AI to help you "
 "evaluate it against clear criteria — patient impact, effort to build, desirability — with a one-line "
 "rationale per score, so the scoring is a transparent input to your decision rather than a black box. You — "
 "not the AI — select the two or three concepts to carry into prototyping, and you refine each into a crisp "
 "one-line concept statement. You then use an AI image tool to create a quick concept visual for each, turning "
 "words into something concrete that patients and colleagues can react to, which sharpens the choice before "
 "any prototyping effort is spent. " + PROJECT_NOTE,
 build="A scored idea matrix (impact / effort / desirability with rationale), your selected two or three concepts refined into crisp concept statements, and a concept visual for each created with an AI image tool.",
 services="ChatGPT / Claude / Gemini for scoring and refining, an AI image tool for concept visuals, an idea-scoring matrix (impact / effort / desirability), concept-visual image prompting",
 steps=[
 ("Score the ideas. Ask the assistant to help you evaluate the shortlist against clear criteria. Paste the prompt below (paste your Lab 7 shortlist where shown).",
  "Help me score these shortlisted concepts: <LIST YOUR 6-8 SHORTLISTED CONCEPTS>. FORMAT: a table scoring each 1-5 on Patient impact, Effort to build, and Desirability (how much patients would want it), with a one-line rationale per score and a total. Then flag any concept that is high impact and low effort. Remind me the scores are a guide and the team decides."),
 ("Select and refine. You choose the two or three concepts to prototype — using the scores as input, not as the decision. For each, write a crisp one-line concept statement (what it is and for whom), and set the rest aside without deleting them.", ""),
 ("Visualise the strongest ideas. Use your AI image tool to create a quick concept visual for each selected concept so it becomes concrete. Use a prompt like the one below in your image tool, adapting the idea.",
  "A simple, friendly concept illustration of <DESCRIBE THE IDEA, e.g. a clear digital waiting-time display and a calm redesigned clinic waiting area>, clean flat illustration style, warm and reassuring, no text, concept art for a healthcare service design."),
 ("React and refine the visuals. Show the concept visuals to a colleague (or judge them yourself against your personas): does each make the idea clearer and more appealing? Regenerate any that are cluttered or off, keeping the image prompt simple and the style named.", ""),
 ("Save the scoring matrix, your selected and refined concepts and the concept visuals as the second part of the Ideate section of your playbook. Note one line on the single concept you are most excited to prototype.", ""),
 ],
 test="You have a scored shortlist against clear criteria with rationale, your own selected two or three concepts refined into crisp statements, and a concept visual for each that makes it concrete — all saved as the Ideate section of your playbook, with one concept chosen to prototype.",
 ),
 dict(
 num=9, topic=3,
 title="Create a Rapid Prototype — Storyboard, Wireframe and Service Blueprint",
 objective="Run the Prototype stage with AI: turn your selected concept into a storyboard of the patient experience, generate a low-fidelity wireframe of any digital touchpoint with an AI or low-code tool, and draft a service blueprint that maps the journey and the behind-the-scenes support — then name the riskiest assumption to test.",
 desc="A prototype makes an idea tangible enough to test, cheaply. In this lab you take your chosen concept from "
 "Lab 8 and prototype it three ways. First you use AI to draft a storyboard — a short sequence of frames "
 "showing how a patient experiences the new solution step by step. Then, for any digital touchpoint (say a "
 "booking or waiting-time screen), you generate a low-fidelity wireframe using an AI image tool or a low-code / "
 "no-code approach, so a non-designer can produce something to react to, and you critique it for clarity. "
 "Finally you draft a service blueprint that maps the patient journey across the visit alongside the "
 "front-stage and behind-the-scenes steps that must support it — revealing gaps before anything is built. The "
 "point is speed and learning, not polish, and you finish by naming the single riskiest assumption to test. " + PROJECT_NOTE,
 build="A storyboard of the patient experience for your chosen concept, a low-fidelity wireframe of a digital touchpoint that you critiqued and improved, a service blueprint mapping the journey plus front-stage and back-stage support, and a named riskiest assumption to test in Lab 10.",
 services="ChatGPT / Claude / Gemini for the storyboard and blueprint, an AI image tool or low-code/no-code wireframing approach, a storyboard structure, a service-blueprint structure (journey / front-stage / back-stage)",
 steps=[
 ("Draft the storyboard. Ask the assistant to turn your chosen concept into a step-by-step storyboard of the patient experience. Paste the prompt below.",
  "You are a service design prototyper. Our chosen concept is: <DESCRIBE YOUR SELECTED CONCEPT>. Create a 6-frame storyboard of how a patient experiences it end to end, from before the visit to after. For each frame: a title, one sentence describing what the patient sees and does, and one sentence on what they feel. Keep it concrete and human. This is a low-fidelity prototype to test, not a finished design."),
 ("Generate a wireframe of a digital touchpoint. If your concept has a screen (booking, check-in, waiting-time display, follow-up reminder), create a low-fidelity wireframe. Use an image-tool prompt like the one below, or describe the layout to your assistant and have it produce a text/ASCII wireframe.",
  "A clean low-fidelity wireframe (grey boxes and placeholder text, no colour, no branding) of a <DESCRIBE THE SCREEN, e.g. clinic check-in and live waiting-time screen> for a community clinic, showing the key elements a patient needs, simple and uncluttered, UX wireframe style."),
 ("Critique and improve the wireframe. List the screen's key elements and the one main action you want the patient to take, and ask the assistant to critique whether the layout makes that action obvious for less digitally-confident and older patients. Adjust the wireframe from its feedback.",
  "Here are the elements of my clinic <SCREEN NAME> wireframe: <LIST ELEMENTS>. The main action a patient should take is <MAIN ACTION>. Critique the layout for clarity and for less digitally-confident and older patients: is the main action obvious, is anything confusing or missing, and what two changes would most improve it?"),
 ("Draft the service blueprint. Ask the assistant to map the fuller experience behind the concept. Paste the prompt below.",
  "Draft a service blueprint for our concept across the patient visit (book, arrive and wait, consult, follow-up). FORMAT: a table with rows for Patient actions, Front-stage (what staff/interfaces the patient sees), Back-stage (behind-the-scenes steps and staff), and Support systems (tools, data). Fill each stage. Then flag the two moments most likely to fail or cause frustration, so we can test them."),
 ("Name the riskiest assumption. From the blueprint's flagged moments, decide the single riskiest assumption in your prototype — the thing most likely to be wrong — and write it down. This becomes the focus of testing in Lab 10.", ""),
 ("Save the storyboard, wireframe and service blueprint as the Prototype section of your playbook. Note one line on the riskiest assumption you will test next.", ""),
 ],
 test="You have a step-by-step storyboard of the patient experience, a low-fidelity wireframe of a digital touchpoint that you critiqued and improved for clarity, a service blueprint mapping the journey plus front-stage and back-stage support with the riskiest moments flagged, and a single named riskiest assumption to test — all saved as the Prototype section of your playbook.",
 ),
]
