"""
SINGLE SOURCE OF TRUTH — C924 Generative AI for Design Thinking (non-WSQ).

An intensive, two-day, hands-on course on combining the Design Thinking
methodology with general-purpose generative AI assistants (ChatGPT, Claude and
Gemini) and AI image and prototyping tools to run the full human-centred process
faster — Empathise, Define, Ideate, Prototype and Test — and then story-tell,
deliver and run AI-accelerated design sprints. Learners take one connected
challenge — redesigning the patient experience at Meridian Community Health, a
fictional neighbourhood clinic — through the entire process across two days,
assembling a Meridian Design Thinking Playbook. Every artifact (PPT, LP, LG,
LG.md) and every lab is generated from this module + data_domainN.py so they
stay 100% aligned.

NON-WSQ RULES — the engine enforces these, do not reintroduce them here:
  * NO assessment of any kind (no WA/SAQ, no PP, no case study, no marking).
  * NO SSG / SkillsFuture / WSQ funding or subsidy content.
  * NO TRAQOM survey, NO digital attendance, NO 75% attendance rule.
  * NO TGS course reference — this course carries the plain code C924.
"""

# ------------------------------------------------------------------ metadata
TITLE        = "Generative AI for Design Thinking (C924)"
SHORT_TITLE  = "Generative AI for Design Thinking (C924)"   # used in output filenames
COURSE_CODE  = "C924"                                        # non-WSQ code — never a TGS- ref
VERSION      = "v1.0"
VERSION_DATE = "27 July 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 2
MODE         = "Instructor-led, hands-on practical labs"

DARK_THEME = False

# ------------------------------------------------------------------ outcomes
LEARNING_OUTCOMES = [
    "LO1: Explain how Design Thinking works in the age of AI, set up an AI design-thinking toolkit (ChatGPT, Claude, Gemini and an image generator), and understand the popular generative AI tools used for innovation.",
    "LO2: Write effective prompts for innovation and apply responsible, human-in-the-loop AI practice to every stage of the process.",
    "LO3: Map the AI-accelerated Design Thinking process, frame a human-centred challenge, and map where generative AI adds the most value across the five stages.",
    "LO4: Run the Empathise stage with AI — conduct AI-assisted user research and sentiment analysis, and build an empathy map and personas grounded in real feedback.",
    "LO5: Run the Define stage with AI — synthesise insights into themes, and craft a sharp point-of-view statement and How-Might-We questions.",
    "LO6: Run the Ideate stage with AI — generate ideas at scale, and select, refine and visualise the strongest concepts.",
    "LO7: Run the Prototype and Test stages with AI — create rapid prototypes, plan usability testing, gather and analyse feedback, and iterate.",
    "LO8: Story-tell and deliver with AI — craft compelling stories and pitches, run an AI-accelerated design sprint, and measure and embed AI-supported Design Thinking.",
]
LO_TITLES = [
    "Toolkit & GenAI tools",
    "Prompt & responsible AI",
    "Map & frame",
    "Empathise with AI",
    "Define with AI",
    "Ideate & select",
    "Prototype & test",
    "Story-tell & deliver",
]

# ------------------------------------------------------------------ topics
# `concepts` are plain strings ("Title — explanation.") so they render cleanly
# as both slide tiles and Learner-Guide bullets. `weighting` = share of course time.
TOPICS = [
    dict(num=1, code="01",
         title="Foundations of Design Thinking and Generative AI",
         subtitle="Introduction to Design Thinking and Generative AI · Popular GenAI tools (ChatGPT, Claude, image generators) · Writing effective prompts for innovation · The AI-accelerated Design Thinking process",
         weighting="25%",
         concepts=[
            "Design Thinking in one view — Design Thinking is a human-centred, iterative way to solve problems by deeply understanding people, framing the right problem, generating many ideas, prototyping quickly and testing with real users; its five stages are Empathise, Define, Ideate, Prototype and Test, often drawn as a double diamond.",
            "Design Thinking in the age of AI — generative AI does not replace the human-centred mindset; it accelerates the work at every stage, turning hours of research, writing and drafting into minutes so the team spends more time with users, on judgement, and on decisions.",
            "Traits of a design thinker — empathy, curiosity, comfort with ambiguity, a bias to action and optimism; AI augments these by widening the options you can explore, surfacing patterns you might miss, and giving you a fast first draft to react to.",
            "How AI augments creativity — a generative AI assistant is a tireless brainstorming, drafting and analysis partner: it proposes more ideas, reframes problems, drafts personas and prototypes, and analyses feedback, so a small team can explore a far larger solution space.",
            "Popular GenAI tools for innovation — ChatGPT, Claude and Gemini are general-purpose chat assistants that turn a prompt into a draft; paired with an AI image generator (built into ChatGPT or Gemini, Microsoft Copilot/Designer, Adobe Firefly or Leonardo.Ai) they cover research, ideation and prototyping. The prompting and review skills transfer across all of them.",
            "Prompting is the core skill — a good design prompt gives the AI a role, the context (the challenge, the user, the stage), the exact task, the output format you want and any constraints; a vague ask gives a vague draft, a structured ask gives a usable one.",
            "The AI-accelerated Design Thinking process — you map the five stages and, for each, decide where AI's speed and breadth help most and where a human must stay in control; AI is layered onto the process, not swapped in for it.",
            "Human-AI collaboration — the best results pair human empathy and judgement with AI's speed and breadth; the human owns the challenge, the users and the decisions, while the AI drafts, suggests and analyses under review.",
            "Responsible, human-in-the-loop use — every AI output is a first draft to be checked for accuracy, fairness, bias and invented detail; you protect participants' personal data, never treat an AI persona as a real user, and validate every insight and idea with real people.",
         ]),
    dict(num=2, code="02",
         title="Empathise and Define with AI",
         subtitle="Researching and understanding users with AI · Sentiment analysis, empathy maps and personas · Synthesising insights and defining problems · Framing How-Might-We questions",
         weighting="30%",
         concepts=[
            "Empathise — the goal is to deeply understand the people you are designing for: their needs, frustrations, context and emotions, gathered through research, observation and interviews rather than assumptions.",
            "AI-assisted user research — AI drafts research plans and discussion guides, generates open, non-leading interview questions, and quickly summarises notes, transcripts and open-ended survey responses so you spend more time listening and less time writing up.",
            "Sentiment analysis — AI reads a large set of reviews, comments or survey responses and classifies the sentiment and emotion behind them, surfacing what people love, what frustrates them, and the strength of feeling, far faster than reading each by hand.",
            "Empathy maps — from the research, AI drafts an empathy map (what users say, think, do and feel) that builds shared understanding, with every inference marked to check against real users.",
            "Personas — AI drafts one or more research-grounded personas that represent real user groups — their goals, needs, frustrations and context — which you then correct and validate; an AI persona is a hypothesis, never a real user.",
            "Define — the goal is to synthesise what you learned into a single, sharp problem statement: framing the right problem is what makes the rest of the process worthwhile.",
            "Synthesising insights (affinity clustering) — AI groups a mass of raw research notes into themes and patterns, naming the recurring needs and pain points so the signal rises out of the noise.",
            "Point-of-view statements — AI helps craft a human-centred point-of-view (a specific user + a real need + a surprising insight) that frames the problem without smuggling in a solution.",
            "Framing How-Might-We questions — AI turns the point-of-view into How-Might-We questions that reframe the problem as an opportunity and open up the solution space for ideation without prescribing the answer.",
         ]),
    dict(num=3, code="03",
         title="Ideate and Prototype with AI",
         subtitle="Generating ideas at scale with AI · Selecting and refining concepts · Creating rapid prototypes with AI · Visualising solutions (concept visuals, wireframes, service blueprints)",
         weighting="25%",
         concepts=[
            "Ideate — the goal is to generate a wide range of ideas before narrowing; generative AI is a natural brainstorming partner, producing many diverse concepts from your How-Might-We questions for the team to build on.",
            "Generating ideas at scale — you prompt the assistant to generate ideas in quantity, take different perspectives (a nurse, a patient, a budget-holder), and combine and remix ideas, pushing past the obvious first answers into novel territory.",
            "Selecting and refining concepts — AI helps score and rank ideas against criteria (impact, effort, desirability) and refine the shortlist, but you — not the AI — decide which concepts to carry forward.",
            "Visualising solutions with concept visuals — AI image tools turn the strongest ideas into quick concept visuals so people can react to something concrete rather than argue over words.",
            "Prototype — the goal is to make ideas tangible cheaply, so you can learn from them; a prototype is anything that makes an idea real enough to test — a storyboard, a wireframe, a mock service flow.",
            "Creating rapid prototypes with AI — low-code platforms, AI-driven wireframing and image generation let a non-designer turn a chosen concept into a storyboard or clickable-looking prototype in minutes, without design or coding skills.",
            "Storyboards and wireframes — a storyboard shows how a user experiences a solution step by step; a low-fidelity wireframe shows a screen's structure without final visual design, keeping testers focused on the experience, not the styling.",
            "Service blueprints — for service experiences, AI helps draft a service blueprint (the user journey plus the front-stage and behind-the-scenes steps that support it) and reveal the gaps and risky moments before you build.",
            "Speed and learning over polish — every prototype exists to be tested and thrown away or improved; the value is the learning, so keep fidelity low and iterate fast.",
         ]),
    dict(num=4, code="04",
         title="Test, Story-tell and Deliver with AI",
         subtitle="Testing ideas and gathering feedback · Iterating with AI · Crafting compelling stories and pitches · Running AI-accelerated design sprints · Measuring and embedding the practice",
         weighting="20%",
         concepts=[
            "Test — the goal is to put the prototype in front of real users, learn what works and what does not, and iterate; testing is where assumptions meet reality.",
            "AI-enhanced usability testing — AI drafts a usability test plan and tasks focused on your riskiest assumption, generates A/B variations of a design to compare, and analyses open-ended feedback to surface patterns, severity and what to fix.",
            "Outcome prediction as a signal — AI can predict which variation or change is likely to work best, but the prediction is a signal to validate with real users, never a conclusion in itself.",
            "Iterating with AI — Design Thinking is iterative, not linear; from the test findings AI helps you prioritise changes and decide which stage to loop back to (often Empathise or Ideate) before the next round.",
            "Crafting compelling stories — a design decision only lands if the story does; AI helps turn the research, the problem and the tested solution into a clear, human narrative that leads with the user and the impact.",
            "Pitches and presentations — AI drafts a concise pitch and an executive summary for decision-makers, stating the problem, the insight, the concept and the evidence in the first two minutes, with the detail kept in reserve.",
            "Running an AI-accelerated design sprint — the five stages can be compressed into a fast, time-boxed sprint; AI accelerates each day's work (map and research, sketch and decide, prototype, test) so a small team reaches a tested concept in days, not weeks.",
            "Measuring success — you define metrics for AI-supported Design Thinking across process (time-to-insight, ideas tested), quality (how grounded the work is in real users) and outcome (the user-experience measures you set when framing).",
            "Embedding AI-supported Design Thinking — you turn a one-off project into a repeatable practice with a reusable prompt library and visible responsible-AI guardrails, so the whole team runs empathy, ideation and testing the same way.",
         ]),
]

# ------------------------------------------------------------------ day themes
DAY_THEMES = {
    1: "Foundations, framing, Empathise and Define — set up an AI design-thinking toolkit (ChatGPT, Claude, Gemini and an image generator), learn to write effective design prompts and use AI responsibly, map the AI-accelerated Design Thinking process and frame the Meridian clinic challenge, then run Empathise (AI research, sentiment analysis, empathy map, personas) and Define (cluster insights, point-of-view, How-Might-We)",
    2: "Ideate, Prototype, then Test, Story-tell and Deliver — generate ideas at scale, select, refine and visualise concepts, build rapid prototypes (storyboard, wireframe, service blueprint), then test with usability testing, A/B and feedback analysis, iterate, craft a compelling story and pitch, run an AI-accelerated design sprint and assemble the Meridian Design Thinking Playbook",
}

# ------------------------------------------------------------------ schedule
# NON-WSQ: no assessment blocks. Each day totals exactly 480 scheduled training
# minutes (excluding the 1-hour lunch); the 30 minutes of tea breaks sit inside
# that, so the instructional total is 7.5 hours per day, 15 hours across the two.
def SCHEDULE(lab_titles):
    return {
     1: (DAY_THEMES[1], [
        ("9:30","9:50",20,"admin","Welcome, course introduction and ground rules, and setup: signing in to ChatGPT, Claude and Gemini and an AI image tool, and confirming each is ready for the labs"),
        ("9:50","10:20",30,"topic","TOPIC 01 — Foundations of Design Thinking and Generative AI: Design Thinking and the five stages in the age of AI; traits of a design thinker and how AI augments creativity; popular GenAI tools (ChatGPT, Claude, Gemini and image generators); writing effective prompts for innovation; the AI-accelerated Design Thinking process and responsible, human-in-the-loop use (concepts + live demo)"),
        ("10:20","11:20",60,"lab","Hands-on: "+lab_titles([1])),
        ("11:20","11:35",15,"break","Tea break"),
        ("11:35","12:35",60,"lab","Hands-on: "+lab_titles([2])),
        ("12:35","13:30",55,"lab","Hands-on: "+lab_titles([3])),
        ("13:30","14:30",60,"lunch","Lunch break"),
        ("14:30","15:00",30,"topic","TOPIC 02 — Empathise and Define with AI: researching and understanding users with AI; sentiment analysis of reviews and survey responses; empathy maps and personas; synthesising insights with affinity clustering; defining the problem with a point-of-view statement; framing How-Might-We questions (concepts + live demo)"),
        ("15:00","16:00",60,"lab","Hands-on: "+lab_titles([4])),
        ("16:00","17:00",60,"lab","Hands-on: "+lab_titles([5])),
        ("17:00","17:15",15,"break","Tea break"),
        ("17:15","18:15",60,"lab","Hands-on: "+lab_titles([6])),
        ("18:15","18:30",15,"recap","Day 1 recap and Q&A — the framed challenge, the Empathise and Define outputs, and a look ahead to Ideate, Prototype and Test on Day 2"),
     ]),
     2: (DAY_THEMES[2], [
        ("9:30","9:45",15,"recap","Day 1 recap and project check-in — revisit the framed challenge, empathy research, point-of-view and How-Might-We questions before ideating"),
        ("9:45","10:15",30,"topic","TOPIC 03 — Ideate and Prototype with AI: generating ideas at scale with AI; taking different perspectives, combining and remixing ideas; selecting and refining concepts with a scoring matrix; visualising solutions with concept visuals; creating rapid prototypes — storyboards, wireframes and service blueprints (concepts + live demo)"),
        ("10:15","11:15",60,"lab","Hands-on: "+lab_titles([7])),
        ("11:15","11:30",15,"break","Tea break"),
        ("11:30","12:30",60,"lab","Hands-on: "+lab_titles([8])),
        ("12:30","13:25",55,"lab","Hands-on: "+lab_titles([9])),
        ("13:25","14:25",60,"lunch","Lunch break"),
        ("14:25","14:55",30,"topic","TOPIC 04 — Test, Story-tell and Deliver with AI: usability test plans, A/B variations and AI feedback analysis; iterating with AI; crafting compelling stories and pitches; running an AI-accelerated design sprint; measuring success and embedding AI-supported Design Thinking (concepts + live demo)"),
        ("14:55","15:55",60,"lab","Hands-on: "+lab_titles([10])),
        ("15:55","16:55",60,"lab","Hands-on: "+lab_titles([11])),
        ("16:55","17:10",15,"break","Tea break"),
        ("17:10","18:15",65,"lab","Hands-on: "+lab_titles([12])),
        ("18:15","18:30",15,"recap","Course wrap-up: the complete Meridian Design Thinking Playbook, running AI-accelerated design sprints, measuring and embedding AI-supported design thinking responsibly, and next steps"),
     ]),
    }

# ------------------------------------------------------------------ deck content
COURSE_OVERVIEW = dict(
    section_title="Course Fundamentals",
    concepts_title="What Generative AI for Design Thinking Really Is",
    concepts=[
        "A human-centred process, accelerated — Design Thinking stays about real people and their needs; generative AI just makes each stage faster, so you spend more time with users and on decisions.",
        "A drafting and analysis partner — you describe a design task in words and the assistant returns a usable first draft (a research plan, an empathy map, ideas, a prototype, a test plan, a pitch) in seconds, which you then refine.",
        "Across all five stages — the same skill applies to Empathise, Define, Ideate, Prototype and Test, and on into story-telling and delivery; AI helps at every stage, not just one.",
        "Prompt, review, own — the workflow is always the same: give a structured prompt, review and correct the draft, validate it with real people, and take ownership. The AI never decides.",
    ],
    framework_title="The AI-Accelerated Design Thinking Loop",
    framework=[
        ("Empathise", "Understand the people you design for — AI drafts research plans and interview guides and runs sentiment analysis, so you learn faster from real users."),
        ("Define", "Frame the right problem — AI clusters insights into themes and helps craft a sharp point-of-view and How-Might-We questions."),
        ("Ideate", "Generate many ideas — AI is a tireless brainstorming partner, produces concept visuals, and helps score and select ideas."),
        ("Prototype", "Make ideas tangible — AI turns a concept into a storyboard, wireframe or service blueprint in minutes, without design skills."),
        ("Test", "Learn from real users — AI plans usability tests, generates A/B variations, and analyses feedback so you iterate on evidence, then story-tell and deliver."),
    ],
    statement=dict(
        headline="Generative AI gives a design team a fast first draft of almost every research, ideation, prototyping, testing and storytelling task — the craft is prompting well, reviewing with judgement, and keeping real people and every decision human.",
        body="This course is hands-on across two days: you take one human-centred challenge — redesigning the patient experience at Meridian Community Health, a fictional neighbourhood clinic — through the entire Design Thinking process and beyond, building a connected 'Meridian Design Thinking Playbook' from toolkit and challenge brief, through empathy research, problem framing, ideation, prototyping and testing, to a compelling pitch, an AI-accelerated design sprint plan and an embedding plan, using ChatGPT, Claude, Gemini and AI image and prototyping tools.",
        kicker="THE DESIGN-THINKING RULE",
    ),
    pillars_title="What You'll Build",
    pillars=[
        ("An AI design-thinking toolkit", ["ChatGPT, Claude, Gemini and an image tool set up", "A reusable design-prompt library", "A responsible, human-in-the-loop checklist"]),
        ("A framed, understood problem", ["A framed challenge and AI-value opportunity map", "Empathy research, sentiment analysis and an empathy map", "Personas, a point-of-view and How-Might-We questions"]),
        ("Ideas made tangible", ["A generated, scored and selected set of ideas", "Concept visuals of the strongest ideas", "A storyboard, wireframe and service blueprint"]),
        ("Tested, told and delivered", ["A usability test plan, A/B variations and feedback analysis", "A compelling story, pitch and executive summary", "An AI-accelerated design-sprint plan, success metrics and an assembled playbook"]),
    ],
    arc_title="How Every Lab Works",
    arc=[
        "The trainer demonstrates the AI technique on the shared Meridian clinic example.",
        "You run it yourself in ChatGPT, Claude, Gemini or your image tool using the supplied Meridian challenge brief and inputs.",
        "You verify the result against the lab's explicit 'Test it' check.",
        "You review and refine — correct the draft, fix any invented detail, and validate against real people — until it meets the standard.",
        "You save the reviewed output and the prompt — each becomes the next section of your Meridian Design Thinking Playbook.",
    ],
)

# ------------------------------------------------------------------ LG content
LG_INTRO = (
    "This Learner Guide accompanies the Generative AI for Design Thinking (C924) course, conducted by "
    "Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 12 hands-on labs, in the order you "
    "will run them across the two days, together with the concepts each lab depends on."
)
LG_INTRO2 = (
    "The labs build a single, connected deliverable — the Meridian Design Thinking Playbook, for a fictional "
    "neighbourhood clinic called Meridian Community Health that wants to redesign its frustrating patient "
    "experience. You start in Lab 1 by setting up ChatGPT, Claude, Gemini and an AI image tool as a "
    "design-thinking toolkit, then in every lab you take the challenge one stage further: writing effective "
    "design prompts and a responsible-AI checklist, mapping the AI-accelerated process and framing the "
    "challenge, running Empathise (AI research, sentiment analysis, an empathy map and personas) and Define "
    "(clustering, a point-of-view and How-Might-We questions), Ideate (generate at scale, score, select and "
    "visualise), Prototype (storyboard, wireframe, service blueprint) and Test (usability plan, A/B, feedback "
    "analysis and iteration), and finally crafting a compelling story and pitch, running an AI-accelerated "
    "design sprint and assembling and presenting the playbook. A Meridian challenge brief with sample inputs "
    "(patient reviews, survey responses and usability feedback) is supplied in labs/reference-pack/; you may "
    "substitute your own non-confidential challenge wherever you prefer."
)
LG_SETUP = dict(
    needs=[
        "A laptop (Windows or Mac) with a modern web browser (Chrome, Edge, Safari or Firefox) and a reliable internet connection — every generative feature runs in the cloud.",
        "Access to at least one, ideally all three, generative AI assistants: ChatGPT (chat.openai.com), Claude (claude.ai) and Gemini (gemini.google.com). A free account for each is enough to follow the labs; the trainer will confirm what is available.",
        "Access to an AI image tool for the concept visuals and wireframes in the Ideate and Prototype labs — the image generation built into ChatGPT, Gemini or Microsoft Copilot / Designer is enough; a dedicated tool (Adobe Firefly, Leonardo.Ai) also works.",
        "A signed-in account for each tool you will use, tested before Lab 1 with a simple 'hello' prompt so you know it responds.",
        "A place to keep your work — a documents folder or note-taking app — to save each reviewed AI output and prompt as a section of your Meridian Design Thinking Playbook.",
        "The supplied Meridian challenge brief and sample inputs (patient reviews, survey responses and usability feedback) in labs/reference-pack/ — or a few notes and sample inputs from your own non-confidential challenge to use instead.",
    ],
    verify_text="Before Lab 1, confirm you can open and sign in to at least one assistant and one image tool, send a simple prompt and get a reply, and that you have the Meridian challenge brief to hand. If anything is missing, tell the trainer.",
    verify_code="Open chat.openai.com (ChatGPT) · claude.ai (Claude) · gemini.google.com (Gemini)  ·  sign in  ·  send \"Hello, are you ready to help me with a design thinking project?\"  ·  confirm a reply  ·  run one test image in your image tool",
    conventions=[
        "Placeholders such as <YOUR CHALLENGE>, <PASTE REVIEWS> or <USER GROUP> are replaced with your own values before you send a prompt.",
        "Prompts to paste into ChatGPT, Claude or Gemini are shown in the 'Prompt to use' blocks — adapt the bracketed parts to your own challenge.",
        "Where a lab says 'any assistant', use whichever of the three you prefer; a few labs ask you to compare the same prompt across two tools or to use an image tool.",
        "Every lab ends with a 'Test it' step — an explicit check that the reviewed output meets the standard before you move on.",
        "Keep every reviewed output and prompt in one project folder (Meridian-Design-Thinking-Playbook) so your playbook stays together and consistent.",
    ],
)
LAB_NOTE = (
    "Use only challenges, data and notes you are authorised to use. Do not paste confidential customer data, "
    "personal information, patient records, credentials or proprietary material into a public AI assistant. Use "
    "the supplied Meridian challenge brief rather than real client material, treat every AI output — including "
    "AI-generated personas and insights — as a first draft to be reviewed and validated with real people, and "
    "be transparent about what was AI-assisted before it informs a real design decision."
)
LG_WRAPUP = dict(
    title="Wrap-Up",
    intro="You have taken one human-centred challenge — the Meridian clinic patient experience — through the entire Design Thinking process across two days, from setting up an AI toolkit to a tested concept, a compelling pitch and an embedding plan, using ChatGPT, Claude, Gemini and AI image and prototyping tools as a drafting and analysis partner while keeping real people and every decision human.",
    sections=[
        dict(title="What you built", bullets=[
            "An AI design-thinking toolkit — ChatGPT, Claude, Gemini and an image tool set up, a reusable design-prompt library, and a responsible, human-in-the-loop checklist.",
            "A framed and understood problem — a framed challenge and AI-value opportunity map, empathy research with sentiment analysis, an empathy map, personas, a point-of-view statement and How-Might-We questions.",
            "Ideas made tangible — a generated, scored and selected set of ideas, concept visuals of the strongest, and a storyboard, wireframe and service blueprint.",
            "Tested, told and delivered work — a usability test plan with A/B variations and feedback analysis, a compelling story and pitch, an AI-accelerated design-sprint plan, and success metrics for AI-supported design thinking.",
            "One connected Meridian Design Thinking Playbook that carries the whole challenge, stage by stage.",
        ]),
        dict(title="What to do next", bullets=[
            "Rebuild the playbook for a real, non-confidential challenge of your own using the same prompts and templates.",
            "Introduce your saved design-prompt library to your team so everyone runs empathy, ideation and testing the same way.",
            "Keep your responsible-AI checklist visible at every stage — protect data, check for bias, and validate every AI insight and idea with real users.",
            "Always keep people and judgement in the loop: the AI drafts and analyses, but real users and the team own every insight, idea and decision.",
        ]),
    ],
)
LG_NEXT_STEPS = [
    "First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.",
    "Second pass: rerun the key labs on your own real, non-confidential challenge, from toolkit and framing to testing, storytelling and metrics.",
    "Introduce your design-prompt library and responsible-AI checklist to your team so the practice sticks beyond the course.",
    "Run a short AI-accelerated design sprint on a live challenge to put the whole process into practice at speed.",
]
LG_GLOSSARY = [
    ("Design Thinking", "A human-centred, iterative approach to solving problems by understanding people, framing the right problem, generating ideas, prototyping and testing with real users."),
    ("Empathise", "The first Design Thinking stage — deeply understanding the people you design for through research, observation and interviews rather than assumptions."),
    ("Define", "The second stage — synthesising research into a single, sharp, human-centred problem statement so you solve the right problem."),
    ("Ideate", "The third stage — generating a wide range of ideas before narrowing to the strongest ones to prototype."),
    ("Prototype", "The fourth stage — making ideas tangible cheaply (a storyboard, wireframe or mock flow) so they can be tested and learned from."),
    ("Test", "The fifth stage — putting prototypes in front of real users, learning what works, and iterating on the evidence."),
    ("Double diamond", "A model of the design process as two diamonds — exploring then framing the problem (Empathise, Define), then exploring then delivering the solution (Ideate, Prototype, Test)."),
    ("Human-centred design", "Designing from a deep understanding of real people's needs, contexts and emotions, keeping users at the centre of every decision."),
    ("Empathy map", "A canvas capturing what a user says, thinks, does and feels, used to build shared understanding from research."),
    ("Persona", "A believable, research-based profile of a representative user group — their goals, needs, frustrations and context — used to keep design human-centred."),
    ("User research", "Gathering understanding of users through interviews, observation, surveys and reviews; AI helps plan it, draft questions and summarise findings."),
    ("Sentiment analysis", "Using AI to classify the sentiment and emotion in a large set of reviews, comments or responses, surfacing what people love and what frustrates them at scale."),
    ("Affinity clustering", "Grouping many raw research notes into themes and patterns so the recurring needs and pain points emerge from the noise; AI can draft the clusters."),
    ("Theme extraction", "Identifying and naming the recurring topics across a body of research or feedback."),
    ("Point-of-view (POV) statement", "A sharp, human-centred problem framing combining a user, their need and an insight, that guides ideation."),
    ("How-Might-We (HMW)", "Short, open questions generated from the point-of-view that reframe a problem as an opportunity and open up the solution space for ideation."),
    ("Brainstorming / ideation", "Generating many diverse ideas without early judgement; a generative AI assistant is a tireless partner for producing and remixing ideas in quantity."),
    ("Co-creation", "Generating ideas together — here, a human and an AI building on each other's suggestions and taking different perspectives."),
    ("Idea scoring", "Ranking ideas against criteria such as impact, effort and desirability to decide which to prototype; AI can draft the scoring, the team decides."),
    ("Concept visual", "A quick AI-generated image that makes an idea concrete enough for people to react to."),
    ("Storyboard", "A sequence of simple frames showing how a user experiences a solution step by step, used as an early prototype."),
    ("Wireframe", "A low-fidelity layout of a screen or interface showing structure and content without final visual design; AI and low-code tools can generate one fast."),
    ("Low-code / no-code prototyping", "Building a working or clickable-looking prototype with little or no programming, letting non-designers test ideas quickly."),
    ("Service blueprint", "A map of a service experience showing the user journey plus the behind-the-scenes steps and systems that support each moment."),
    ("Usability testing", "Observing real users attempting tasks with a prototype to find what works and what confuses them."),
    ("A/B testing", "Comparing two variations of a design with users to see which performs better against a goal."),
    ("Outcome prediction", "Using AI to estimate the likely result of a design change from feedback and data, as a signal to guide (not replace) real testing."),
    ("Design sprint", "A time-boxed process (classically five days) that runs a challenge from mapping and sketching through prototyping to testing; AI accelerates each step."),
    ("Storytelling / pitch", "Turning research, a framed problem and a tested solution into a clear, human narrative and a concise pitch that leads with the user and the impact."),
    ("Executive summary", "A short, hype-free summary for decision-makers: the challenge, the insight, the concept, the evidence and the recommended next step."),
    ("Generative AI assistant", "A general-purpose chat tool (ChatGPT, Claude, Gemini) that generates text drafts and analysis from a prompt."),
    ("AI image tool", "A tool that generates images from a text prompt (built into ChatGPT, Gemini or Copilot, or a dedicated tool like Adobe Firefly or Leonardo.Ai), used here for concept visuals and wireframes."),
    ("Prompt", "The instruction you give the assistant; a structured prompt with role, context, task, format and constraints produces a far better draft than a vague one."),
    ("Prompt library", "A saved, reusable set of prompt templates for the recurring design-thinking tasks, shared across the team."),
    ("Human-in-the-loop", "Keeping a person responsible for reviewing, correcting and approving every AI output, and validating it with real users, before it is used."),
    ("Hallucination", "A confident but false or invented statement from an AI, which is why every output must be fact-checked and validated."),
    ("Responsible AI use", "Using AI safely and ethically — protecting personal data, checking for bias and fairness, validating with real people, and being transparent about AI assistance."),
]

# ------------------------------------------------------------------ version history
VERSION_HISTORY = [
    ("1.0", VERSION_DATE, "Initial release — C924 Generative AI for Design Thinking courseware.", TRAINER),
]
