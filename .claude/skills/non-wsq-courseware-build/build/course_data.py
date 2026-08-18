"""
SINGLE SOURCE OF TRUTH — C924 Generative AI for Design Thinking (non-WSQ).

A two-day, hands-on course on fast-tracking innovation by combining Design
Thinking, Lean and Agile with generative AI. Learners work through twelve
real-world case studies — Airbnb, Netflix, GE, IDEO, Spotify, DBS Bank and
Boeing among them — using the browser-based ed-tools at
https://alfredang.github.io/ to diagnose what actually drives innovation, frame
and reframe problems, generate and prototype ideas, run dual-track agile
delivery, and scale and measure innovation across an organisation. Every
artifact (PPT, LP, LG, LG.md) and every lab is generated from this module +
data_domainN.py so they stay 100% aligned.

Content is carried over from the approved master courseware for the Fast-Track
Innovations with Agile Design Thinking and Generative AI course and re-expressed
to the Tertiary Infotech NON-WSQ house standard: the entire funding and
compliance layer is removed.

NON-WSQ RULES — the engine enforces these, do not reintroduce them here:
  * NO assessment of any kind (no WA/SAQ, no Case Study instrument, no marking).
  * NO SSG / SkillsFuture / WSQ funding or subsidy content.
  * NO TSC / Skills Framework ability (A#) or knowledge (K#) code mapping.
  * NO TRAQOM survey, NO digital attendance, NO 75% attendance rule.
  * NO TGS course reference — this course carries the plain code C924.
"""

# ------------------------------------------------------------------ metadata
TITLE        = "Generative AI for Design Thinking (C924)"
SHORT_TITLE  = "Generative AI for Design Thinking (C924)"   # used in output filenames
COURSE_CODE  = "C924"                                        # non-WSQ code — never a TGS- ref
VERSION      = "v2.0"
VERSION_DATE = "18 August 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 2
MODE         = "Instructor-led, case-study driven practical labs"

DARK_THEME = False

# ------------------------------------------------------------------ ed-tools (browser-based, no install)
EDTOOLS = [
    ("Design Thinking Studio", "https://alfredang.github.io/designthinking/",
     "A shared five-stage design thinking workspace (Empathise, Define, Ideate, Prototype, Test). The trainer "
     "creates a workspace and shares the code or QR; learners join with the code and a display name, then post "
     "into the stage sections."),
    ("Padlet Classroom Board", "https://alfredang.github.io/padlet/",
     "An online classroom board for posting, comparing and voting on group output. Learners join with the "
     "classroom code, add posts (text, image, link, YouTube or PDF) into named sections, and like and comment "
     "on each other's work."),
]

# ------------------------------------------------------------------ outcomes
LEARNING_OUTCOMES = [
    "LO1: Integrate design thinking methodologies and agile principles to drive organisational innovation using generative AI.",
    "LO2: Synthesise stakeholder inputs to uncover end-user needs for successful innovation.",
    "LO3: Lead design thinking projects using project management tools and techniques to enhance organisational performance.",
    "LO4: Develop strategies for agile design thinking to enhance product and service innovation.",
]
LO_TITLES = [
    "Integrate DT, Agile & AI",
    "Uncover user needs",
    "Lead the delivery",
    "Scale the innovation",
]

# ------------------------------------------------------------------ topics
# `concepts` are plain strings so they render cleanly as both slide tiles and
# Learner-Guide bullets. `weighting` = share of course time.
TOPICS = [
    dict(num=1, code="01",
         title="Foundations of Design Thinking, Agile, and Generative AI for Problem-Solving",
         subtitle="Design Thinking · Lean · Agile · Generative AI · The innovation operating system",
         weighting="25%",
         concepts=[
            "Design Thinking explores the problem space with empathy; Lean validates that a solution is viable; Agile builds it right, incrementally.",
            "Design Thinking asks 'are we building the right thing?'; Agile asks 'are we building the thing right?' — they are completing, not competing.",
            "The Double Diamond (Discover, Define, Develop, Deliver) alternates divergent and convergent thinking across two linked diamonds.",
            "Design Thinking's five stages — Empathise, Define, Ideate, Prototype, Test — are iterative and non-linear, not a waterfall.",
            "Generative AI compresses the expensive parts of the loop: synthesising research, generating idea volume, and drafting prototypes in minutes.",
            "AI accelerates the loop but never replaces the human judgement, empathy and validation that make innovation trustworthy.",
         ]),
    dict(num=2, code="02",
         title="Problem Framing and Ideation: Leveraging Design Thinking and Generative AI",
         subtitle="Framing · Personas · Empathy maps · How Might We · Ideation · Rapid prototyping",
         weighting="25%",
         concepts=[
            "A design challenge is framed as a single memorable sentence, then converted into a 'How Might We' question that is neither too broad nor too narrow.",
            "A Point of View statement — [User] needs [need] because [insight] — turns raw research into a designable problem.",
            "Personas represent target users through goals, pain points, behaviours and demographics; build three to five detailed personas to start.",
            "An Empathy Map captures what the user Says, Thinks, Does and Feels, plus Pains and Gains, to expose contradictions.",
            "Ideation separates idea generation from idea evaluation — go for volume first, judge later; use Brainstorm, Brainwrite, Crazy 8s, Worst Possible Idea and SCAMPER.",
            "Prototypes are built to think: low-resolution, quick and cheap artefacts that make an idea experienceable and testable.",
            "GenAI is a research synthesiser and an idea multiplier — but every AI-generated persona or insight must be validated against real user evidence.",
         ]),
    dict(num=3, code="03",
         title="Agile Development and AI for Rapid Solution Delivery",
         subtitle="Agile mindset · Scrum · Backlogs · User stories · Estimation · Sprints with AI",
         weighting="25%",
         concepts=[
            "Being Agile is a mindset of responding to change; doing Agile is running the ceremonies — organisations need both.",
            "Scrum delivers the highest value in the shortest time through an empirical process of transparency, inspection and adaptation.",
            "The Scrum Team: the Product Owner owns the 'what' and the backlog; the Scrum Master enables the process; the Developers own the 'how'.",
            "Ideas decompose into Epics, Features, User Stories and Tasks; a user story is the three C's — Card, Conversation, Confirmation.",
            "Story points estimate relative size and complexity, not duration; velocity is measured only on fully 'done, done' stories.",
            "Dual-track agile runs a continuous discovery track (Design Thinking) beside a delivery track (Scrum sprints), feeding a validated backlog.",
            "GenAI drafts user stories and acceptance criteria, generates test data and summarises retrospectives — the team still owns the decision.",
         ]),
    dict(num=4, code="04",
         title="Scaling and Sustaining Innovations with Agile Design Thinking and Generative AI",
         subtitle="Scaling · Stakeholders · Sensemaking · Systems thinking · Resources · Metrics",
         weighting="25%",
         concepts=[
            "Scaling design thinking means changing the operating system — purpose and autonomy, measuring what matters, and deciding from learning.",
            "Hypothesis-Driven Development frames a change as a belief plus the metric that would prove or disprove it.",
            "Stakeholder buy-in for AI-driven innovation is earned with evidence and small wins, not with slideware.",
            "Sensemaking turns ambiguous, conflicting signals into a shared narrative the organisation can act on.",
            "Systems thinking sees interconnectedness, synthesis, emergence, feedback loops and causality — the whole, not the parts.",
            "Innovation metrics must span customer value, business value and societal value, and must drive an actual decision.",
            "Resource management with AI tools frees expert time for judgement work; governance keeps AI use responsible and auditable.",
         ]),
]

# ------------------------------------------------------------------ day themes
# Kept short — a long theme overflows the two-column schedule slide.
DAY_THEMES = {
    1: "Foundations of Design Thinking, Lean and Agile with generative AI, then problem framing, ideation and rapid prototyping",
    2: "Agile delivery with AI, then scaling, sustaining and measuring innovation across the organisation",
}

# ------------------------------------------------------------------ schedule
# NON-WSQ: no assessment blocks. Each day totals exactly 480 scheduled training
# minutes (excluding the 1-hour lunch); the 30 minutes of tea breaks sit inside
# that, so the instructional total is 7.5 hours per day, 15 hours across the two.
def SCHEDULE(lab_titles):
    return {
     1: (DAY_THEMES[1], [
        ("9:30","9:50",20,"admin","Welcome, course introduction and ground rules, and setup: opening the Design Thinking Studio and Padlet Classroom Board at alfredang.github.io, joining the classroom and confirming each is ready for the labs"),
        ("9:50","10:20",30,"topic","TOPIC 01 — Foundations of Design Thinking, Agile, and Generative AI for Problem-Solving: how Design Thinking, Lean and Agile fit together; the Double Diamond; the five stages as an iterative loop; where generative AI compresses the loop and where human judgement stays (concepts + live demo)"),
        ("10:20","11:20",60,"lab","Hands-on: "+lab_titles([1])),
        ("11:20","11:35",15,"break","Tea break"),
        ("11:35","12:35",60,"lab","Hands-on: "+lab_titles([2])),
        ("12:35","13:30",55,"lab","Hands-on: "+lab_titles([3])),
        ("13:30","14:30",60,"lunch","Lunch break"),
        ("14:30","15:00",30,"topic","TOPIC 02 — Problem Framing and Ideation: Leveraging Design Thinking and Generative AI: framing a design challenge and converting it into How-Might-We questions; point-of-view statements, personas and empathy maps; ideation techniques (Brainstorm, Brainwrite, Crazy 8s, Worst Possible Idea, SCAMPER); prototyping to think (concepts + live demo)"),
        ("15:00","16:00",60,"lab","Hands-on: "+lab_titles([4])),
        ("16:00","17:00",60,"lab","Hands-on: "+lab_titles([5])),
        ("17:00","17:15",15,"break","Tea break"),
        ("17:15","18:15",60,"lab","Hands-on: "+lab_titles([6])),
        ("18:15","18:30",15,"recap","Day 1 recap and Q&A — what the case studies showed about finding the right problem, and a look ahead to agile delivery and scaling on Day 2"),
     ]),
     2: (DAY_THEMES[2], [
        ("9:30","9:45",15,"recap","Day 1 recap and check-in — revisit the framing, ideation and prototyping work before moving into agile delivery"),
        ("9:45","10:15",30,"topic","TOPIC 03 — Agile Development and AI for Rapid Solution Delivery: being Agile versus doing Agile; Scrum roles and the empirical process; decomposing ideas into epics, features, user stories and tasks; story points and velocity; dual-track agile; where GenAI drafts and where the team decides (concepts + live demo)"),
        ("10:15","11:15",60,"lab","Hands-on: "+lab_titles([7])),
        ("11:15","11:30",15,"break","Tea break"),
        ("11:30","12:30",60,"lab","Hands-on: "+lab_titles([8])),
        ("12:30","13:25",55,"lab","Hands-on: "+lab_titles([9])),
        ("13:25","14:25",60,"lunch","Lunch break"),
        ("14:25","14:55",30,"topic","TOPIC 04 — Scaling and Sustaining Innovations with Agile Design Thinking and Generative AI: changing the operating system rather than running more workshops; hypothesis-driven development; earning stakeholder buy-in with evidence; sensemaking and systems thinking; resource management and governance; innovation metrics that change a decision (concepts + live demo)"),
        ("14:55","15:55",60,"lab","Hands-on: "+lab_titles([10])),
        ("15:55","16:55",60,"lab","Hands-on: "+lab_titles([11])),
        ("16:55","17:10",15,"break","Tea break"),
        ("17:10","18:15",65,"lab","Hands-on: "+lab_titles([12])),
        ("18:15","18:30",15,"recap","Course wrap-up: the innovation operating system you have assembled across twelve case studies, how to run dual-track agile with AI at home, and next steps"),
     ]),
    }

# ------------------------------------------------------------------ deck content
COURSE_OVERVIEW = dict(
    section_title="Course Fundamentals",
    concepts_title="What Fast-Track Innovation Really Means",
    concepts=[
        "Three disciplines, one loop — Design Thinking finds the right problem, Lean validates the solution is worth building, and Agile builds it right. Most teams reach for Agile first and optimise the wrong thing faster.",
        "Cases over theory — you diagnose twelve real organisations, from Airbnb's rescue to Boeing's 737 MAX, and extract the pattern that transfers to your own work.",
        "AI as an accelerator, not an oracle — generative AI compresses research synthesis, idea volume and prototype drafting from weeks to minutes; empathy, judgement and validation stay human.",
        "Evidence over slideware — buy-in for innovation is earned with a small validated win and a metric that changes a decision, not with a deck.",
    ],
    framework_title="The Innovation Operating System",
    framework=[
        ("Design Thinking", "Explore the problem space with empathy — understand the people, reframe the brief, and find the problem worth solving."),
        ("Lean", "Validate cheaply before you build — turn a belief into a hypothesis and a test that could disprove it."),
        ("Agile", "Build it right, incrementally — decompose into stories, deliver in sprints, and inspect and adapt every iteration."),
        ("Generative AI", "Compress the expensive parts — synthesise research, multiply ideas, draft prototypes, stories and test plans in minutes."),
        ("Scaling", "Change the operating system — autonomy, sensemaking, systems thinking and metrics that drive real decisions."),
    ],
    statement=dict(
        headline="Teams reach for Agile because it feels productive — and end up building the wrong thing right. The discipline that saves a business is finding the right problem first, then proving it cheaply.",
        body="This course is case-study driven: across two days you work through twelve real organisations — Airbnb, Netflix, GE, IDEO, Spotify, DBS Bank, Boeing and more — diagnosing what actually drove the innovation, then rebuilding the method for your own organisation using the Design Thinking Studio and Padlet Classroom Board, with generative AI as a research synthesiser, idea multiplier and drafting partner.",
        kicker="THE INNOVATION RULE",
    ),
    pillars_title="What You'll Build",
    pillars=[
        ("A diagnosis you can defend", ["The three disciplines separated on a real case", "A position statement backed by evidence", "The trap named: building the wrong thing right"]),
        ("A framed, ideated problem", ["A reframed challenge and How-Might-We questions", "Personas and an empathy map from real signals", "Idea volume, then judgement — and a prototype"]),
        ("A delivery plan", ["Ideas decomposed into epics, features and stories", "A validated backlog from a dual-track sprint", "AI-drafted stories the team still owns"]),
        ("A scaling strategy", ["A hypothesis with the metric that would disprove it", "A systems view of second-order consequences", "Innovation KPIs that change an actual decision"]),
    ],
    arc_title="How Every Lab Works",
    arc=[
        "Read the real case — what the organisation faced, and what it actually did.",
        "Diagnose it with your group on the Padlet Classroom Board or in the Design Thinking Studio.",
        "Use generative AI to stress-test your position — ask it to argue the opposite case.",
        "Discuss the framed questions as a class, then post your group's one-sentence recommendation.",
        "Verify against the lab's 'Test it' check, then read the debrief to see what the case should have surfaced.",
    ],
)

# ------------------------------------------------------------------ LG content
LG_INTRO = (
    "This Learner Guide accompanies the Generative AI for Design Thinking (C924) course, conducted by "
    "Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 12 hands-on labs, in the order you "
    "will run them across the two days, together with the case studies and concepts each lab depends on."
)
LG_INTRO2 = (
    "The course is built on twelve real case studies rather than abstract theory. Day 1 establishes the "
    "foundations — how Design Thinking, Lean and Agile fit together, and where generative AI genuinely helps — "
    "through Airbnb, Netflix and a hard look at what AI can and cannot do, then moves into problem framing and "
    "ideation with GE, IDEO and a rapid AI prototyping sprint. Day 2 turns to delivery and scale: Spotify's "
    "much-copied model read honestly, converting ideas into an agile backlog with GenAI, a dual-track sprint "
    "simulation, then DBS Bank on scaling to 25,000 people, Boeing's 737 MAX on systems thinking, and finally "
    "designing innovation metrics that actually change a decision. Every lab runs in the browser using the "
    "Design Thinking Studio and Padlet Classroom Board at alfredang.github.io — there is nothing to install."
)
LG_SETUP = dict(
    needs=[
        "A laptop (Windows or Mac) with a modern web browser (Chrome, Edge, Safari or Firefox) and a reliable internet connection — every ed-tool runs in the browser.",
        "Access to the course ed-tools at https://alfredang.github.io/ — the Design Thinking Studio and the Padlet Classroom Board. No account or installation is required; you join with the classroom or workspace code the trainer shares.",
        "Access to at least one generative AI assistant — ChatGPT (chat.openai.com), Claude (claude.ai), Google Gemini (gemini.google.com) or Microsoft Copilot. A free account is enough for every lab.",
        "A group of three to five people. Every lab is run and debriefed as a group, and the discussion questions are the point, not a side activity.",
        "A real, non-confidential innovation challenge from your own organisation to test the transfer questions against at the end of each lab.",
        "Somewhere to keep your work — the ed-tool boards persist, but export or screenshot each board so your outputs survive the course.",
    ],
    verify_text="Before Lab 1, confirm you can open the Design Thinking Studio and the Padlet Classroom Board in your browser, join with the code the trainer shares, and send one prompt to your AI assistant. If anything is blocked by your corporate network, tell the trainer.",
    verify_code="Open https://alfredang.github.io/designthinking/  ->  Join Workspace  ->  enter the code and your display name  ->  open https://alfredang.github.io/padlet/  ->  join the classroom  ->  post a test note  ->  send \"hello\" to your AI assistant and confirm a reply",
    conventions=[
        "Each lab opens with the real Case and a Scenario placing you inside a comparable organisation — read both before you start posting.",
        "Steps marked 'DISCUSS' are group discussion questions. They carry as much of the learning as the hands-on steps; do not skip them for time.",
        "Placeholders such as <USER>, <NEED> and <INSIGHT> are replaced with your own values before you use a template.",
        "Every lab ends with a 'Test it' step — an explicit check that your output meets the standard before you move on — followed by a Debrief showing what the case should have surfaced.",
        "Export or screenshot each completed board, so the outputs of the later labs can build on the earlier ones.",
    ],
)
LAB_NOTE = (
    "Use only examples, data and notes you are authorised to use. The case studies are drawn from published "
    "accounts; when you transfer them to your own organisation, keep the example non-confidential — do not post "
    "customer data, personal information or commercially sensitive material onto a shared classroom board. "
    "Treat every AI output as a first draft: a generated persona, insight or user story is a starting point to "
    "be checked against real user evidence and owned by the team, never a decision in itself."
)
LG_WRAPUP = dict(
    title="Wrap-Up",
    intro="Across two days and twelve real case studies you have assembled an innovation operating system — Design Thinking to find the right problem, Lean to validate it cheaply, Agile to build it right, and generative AI to compress the expensive parts of the loop without displacing human judgement.",
    sections=[
        dict(title="What you built", bullets=[
            "A defensible diagnosis — the three disciplines separated on real cases, and the trap of building the wrong thing right named out loud.",
            "A framed and ideated problem — a reframed challenge, How-Might-We questions, personas and an empathy map, idea volume converged to a testable concept, and a rapid prototype.",
            "A delivery plan — ideas decomposed into epics, features and user stories, a validated backlog from a dual-track sprint, and AI-drafted artefacts the team still owns.",
            "A scaling strategy — a hypothesis with the metric that would disprove it, a systems view of second-order consequences, and innovation KPIs that change an actual decision.",
            "A transferable pattern from each of the twelve organisations, tested against a real challenge of your own.",
        ]),
        dict(title="What to do next", bullets=[
            "Run one discovery action on your real challenge before the next build decision — the Airbnb lesson is that the insight is rarely on the screen.",
            "Start a dual-track cadence: a continuous discovery track feeding a validated backlog, rather than discovery as a one-off workshop.",
            "Replace one vanity metric with a measure that would actually change a decision, and agree in advance what result would stop the work.",
            "Introduce the AI prompts you used here to your team as a shared library, with the rule that every AI output is validated against real user evidence.",
            "Take the systems view before scaling anything: name the second-order consequence you are least comfortable with, and design the feedback loop that would catch it.",
        ]),
    ],
)
LG_NEXT_STEPS = [
    "First pass: complete every lab with your group, including the DISCUSS questions and the debrief.",
    "Second pass: rerun the framing, ideation and metrics labs against a real, non-confidential challenge from your own organisation.",
    "Introduce the Design Thinking Studio and the classroom board to your team so discovery is run the same way across projects.",
    "Review each lab's case and debrief in this guide, and re-create the boards for your own innovation challenge.",
]
LG_GLOSSARY = [
    ("Design Thinking", "A human-centred, iterative approach to innovation that explores the problem space with empathy before committing to a solution."),
    ("Lean", "An approach that validates whether a solution is worth building through cheap, fast experiments before significant investment."),
    ("Agile", "An iterative delivery approach focused on responding to change and shipping working increments — building the thing right."),
    ("Double Diamond", "A model of the design process as two linked diamonds — Discover and Define (the problem), then Develop and Deliver (the solution) — alternating divergent and convergent thinking."),
    ("Empathise", "The first stage — understanding the people you design for through observation, engagement and immersion rather than assumptions."),
    ("Define", "The second stage — synthesising research into a single, sharp, actionable problem statement."),
    ("Ideate", "The third stage — generating a wide variety and quantity of ideas before narrowing to the strongest."),
    ("Prototype", "The fourth stage — building to think: low-resolution, quick and cheap artefacts that make an idea experienceable and testable."),
    ("Test", "The fifth stage — putting prototypes in front of real users and iterating on the evidence."),
    ("Point of View (POV) statement", "A problem framing in the form [User] needs [need] because [insight], turning raw research into a designable problem."),
    ("How Might We (HMW)", "An open question generated from the POV that reframes a problem as an opportunity — neither too broad nor too narrow."),
    ("Persona", "A research-based profile of a target user — goals, pain points, behaviours and context — used to keep innovation human-centred."),
    ("Empathy Map", "A canvas capturing what a user Says, Thinks, Does and Feels, plus Pains and Gains, used to expose contradictions."),
    ("Crazy 8s", "A timed ideation technique — eight ideas sketched in eight minutes — used to force volume past the obvious first answers."),
    ("Brainwrite", "Silent, written idea generation where participants build on each other's written ideas, avoiding the loudest-voice effect."),
    ("Worst Possible Idea", "An ideation technique that deliberately generates bad ideas to lower the stakes and surface the assumptions behind good ones."),
    ("SCAMPER", "An idea-prompting checklist — Substitute, Combine, Adapt, Modify, Put to another use, Eliminate, Reverse."),
    ("Minimum Viable Product (MVP)", "The smallest version of a solution that delivers value and produces validated learning."),
    ("Being Agile vs doing Agile", "Being Agile is the mindset of responding to change; doing Agile is running the ceremonies. Organisations need both."),
    ("Scrum", "An empirical agile framework built on transparency, inspection and adaptation, delivering value in short sprints."),
    ("Product Owner", "The Scrum role that owns the 'what' — the product backlog, its ordering and the value delivered."),
    ("Scrum Master", "The Scrum role that enables the process, removes impediments and coaches the team."),
    ("Epic / Feature / User Story / Task", "The decomposition of an idea into progressively smaller units of deliverable work."),
    ("User story", "A unit of work expressed from the user's perspective — the three C's: Card, Conversation, Confirmation."),
    ("Acceptance criteria", "The conditions a user story must satisfy to be considered complete."),
    ("Story points", "A relative estimate of size and complexity — not duration — used to forecast delivery."),
    ("Velocity", "The rate of story points completed per sprint, measured only on fully 'done, done' stories."),
    ("Product backlog", "The ordered list of everything that might be needed in the product, continuously refined."),
    ("Dual-track agile", "Running a continuous discovery track (Design Thinking) beside a delivery track (Scrum sprints), feeding a validated backlog."),
    ("Hills", "A statement of intended user outcome — who, what and the measurable difference — used to align a team before backlog decomposition."),
    ("Hypothesis-Driven Development", "Framing a change as a belief plus the metric that would prove or disprove it, so a result can stop the work."),
    ("Sensemaking", "Turning ambiguous, conflicting signals into a shared narrative the organisation can act on."),
    ("Systems thinking", "Seeing interconnectedness, synthesis, emergence, feedback loops and causality — the whole rather than the parts."),
    ("Second-order consequence", "The downstream effect of a change that the immediate metric does not capture."),
    ("Innovation metrics", "Measures spanning customer, business and societal value that must drive an actual decision, not merely report activity."),
    ("Generative AI", "AI that produces new content — text, images, code — from a prompt; here a research synthesiser, idea multiplier and drafting partner."),
    ("Prompt", "The instruction given to an AI assistant; a structured prompt with role, context, task, format and constraints produces a far better draft."),
    ("Human-in-the-loop", "Keeping a person responsible for reviewing, correcting and approving every AI output before it is used."),
    ("Hallucination", "A confident but false or invented statement from an AI, which is why every output must be fact-checked and validated."),
]

# ------------------------------------------------------------------ version history
VERSION_HISTORY = [
    ("1.0", "27 July 2026", "Initial release — C924 Generative AI for Design Thinking courseware.", TRAINER),
    ("2.0", VERSION_DATE,
     "Course content rebuilt from the approved Fast-Track Innovations with Agile Design Thinking and Generative "
     "AI master courseware and re-expressed to the Tertiary Infotech commercial short-course standard: four "
     "topics (foundations of Design Thinking, Lean and Agile with generative AI; problem framing and ideation; "
     "agile development and AI for rapid delivery; scaling and sustaining innovation), twelve case-study driven "
     "labs on the browser-based ed-tools, and four learning outcomes.", TRAINER),
]
