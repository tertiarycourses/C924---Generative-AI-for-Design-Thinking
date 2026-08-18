#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generate the labs/ markdown from the SAME single source as the deck/LP/LG
(course_data.py + data_domainN.py), so labs stay 100% aligned with the other
artifacts. Emits labs/lab-NN-*.md and labs/README.md. tools.md and the
reference-pack are hand-authored. Enrichment sections (Prerequisites,
Troubleshooting, Challenge, Reflection, Deliverable) live in the ENRICH table
below, keyed by lab number. Day and approx-minutes for each lab are derived from
course_data.SCHEDULE so the labs match the Lesson Plan exactly.

Run:  python gen_labs.py
"""
import os, re, sys, glob, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import course_data as C


def find_repo(start):
    env = os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env):
        return env
    d = start
    for _ in range(8):
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "courseware")) and os.path.isdir(os.path.join(d, "labs")):
            return d
    return os.path.dirname(os.path.dirname(start))


REPO = find_repo(HERE)
LABS = os.path.join(REPO, "labs")

# ------------------------------------------------------------------ load labs
DOMS = []
for f in sorted(glob.glob(os.path.join(HERE, "data_domain[0-9]*.py"))):
    mod = importlib.import_module(os.path.splitext(os.path.basename(f))[0])
    key = [k for k in dir(mod) if k.startswith("DOMAIN")][0]
    DOMS.append((getattr(mod, key), getattr(mod, "SCENARIO", None)))

LABSLIST = []
SCENARIO = None
for dom, scen in DOMS:
    if scen and not SCENARIO:
        SCENARIO = scen
    LABSLIST.extend(dom)

TOPIC_TITLE = {t["num"]: t["title"] for t in C.TOPICS}

# ------------------------------------------------------------------ per-lab day + minutes
# Derived from the schedule lab blocks so the labs match the Lesson Plan.
def _sched():
    return C.SCHEDULE(lambda nums: "\x00".join(str(n) for n in nums)) \
        if callable(getattr(C, "SCHEDULE", None)) else getattr(C, "SCHEDULE", {})


def approx_minutes():
    mins = {}
    for _day, (_theme, rows) in _sched().items():
        for row in rows:
            if row[3] == "lab":
                nums = [int(x) for x in row[4].split("Hands-on: ")[-1].split("\x00")]
                per = round(row[2] / len(nums))
                for n in nums:
                    mins[n] = per
    return mins


def lab_days():
    days = {}
    for day, (_theme, rows) in _sched().items():
        for row in rows:
            if row[3] == "lab":
                nums = [int(x) for x in row[4].split("Hands-on: ")[-1].split("\x00")]
                for n in nums:
                    days[n] = day
    return days


MINS = approx_minutes()
DAYS = lab_days()

# ------------------------------------------------------------------ per-lab enrichment
ENRICH = {
 1: dict(
    prereqs=[
        "A group of three to five people — every lab is diagnosed and debriefed as a group.",
        "The Padlet Classroom Board open at https://alfredang.github.io/padlet/, joined with the trainer's classroom code.",
        "One generative AI assistant signed in (ChatGPT, Claude, Gemini or Copilot) to stress-test your position.",
    ],
    trouble=[
        "**The group jumps straight to solutions.** That is the exact trap the case is about. Force the question 'what evidence do we have that this is the real problem?' before any solution is posted.",
        "**Everyone posts the same answer.** Split the three disciplines across group members first, then compare — the disagreement is where the learning is.",
        "**The AI agrees with everything you paste.** Ask it explicitly to argue the opposite case and name the weakest part of your reasoning; a compliant answer is a wasted prompt.",
    ],
    challenge="Take a flatlining product in your own organisation and write the 'fly to New York' equivalent — the deliberately unscalable discovery action you could run this month.",
    lo=1,
    deliverable="Keep the Padlet board split across Right Problem / Right Solution / Build It Right, and your group's one-sentence recommendation naming a discovery action before a build action.",
 ),
 2: dict(
    prereqs=[
        "Completed Lab 1 (you can separate Design Thinking, Lean and Agile on a real case).",
        "Your group's Padlet board from Lab 1 to build on.",
        "An AI assistant to summarise and compare the two companies' strategic choices.",
    ],
    trouble=[
        "**The story collapses into 'Blockbuster was stupid'.** They were rationally protecting a profitable business. Name the incentive that made the wrong choice look right — that is the transferable insight.",
        "**'Operating system' stays abstract.** Force it concrete: what did Netflix measure, who decided, and how quickly could they reverse a decision?",
        "**The group can't find the parallel at home.** Ask which of your revenue lines you are protecting, and what you would do differently if a competitor had none of that revenue to lose.",
    ],
    challenge="Name the profitable thing your own organisation is protecting, and describe what a competitor unencumbered by it would build against you.",
    lo=1,
    deliverable="Keep the comparison board showing what each company optimised for, and your statement of the incentive that made Blockbuster's decision look rational at the time.",
 ),
 3: dict(
    prereqs=[
        "Completed Labs 1-2 (you understand the loop the AI is being positioned inside).",
        "An AI assistant open, and a willingness to fact-check what it produces.",
        "The Design Thinking Studio at https://alfredang.github.io/designthinking/ for mapping AI onto the five stages.",
    ],
    trouble=[
        "**The AI output looks authoritative and is wrong.** That is the lesson — verify one specific claim it makes and record what it invented. Confident tone is not evidence.",
        "**The group concludes 'AI is useless here'.** Equally wrong. Map where it genuinely compressed work (synthesis, volume, drafting) as carefully as where it failed.",
        "**Nobody can tell whether a persona is invented.** Test it against a real signal — a review, a support ticket, a colleague who does the job. If nothing grounds it, mark it unvalidated.",
    ],
    challenge="Write the one-line rule your team will apply before any AI-generated insight is allowed into a real decision, and name who enforces it.",
    lo=1,
    deliverable="Keep your map of the five stages showing where AI helps, where it must be checked, and where it should not be used at all, plus one documented example of an AI-invented detail.",
 ),
 4: dict(
    prereqs=[
        "Completed Labs 1-3 (Day 1 foundations).",
        "The Design Thinking Studio open and your group joined to the workspace.",
        "A real process from your own organisation that people complain about, to reframe at the end.",
    ],
    trouble=[
        "**The reframe is still about the machine.** GE's insight was about how a child experiences the room, not the scanner's specification. Rewrite until the sentence names a person and a feeling.",
        "**The How-Might-We is a solution in disguise.** 'How might we add cartoons' names the answer. Broaden to the outcome you want the user to have.",
        "**The empathy map has no contradictions.** You have recorded the polite version — look for a positive quote sitting beside a negative feeling.",
    ],
    challenge="Reframe your own organisation's most-complained-about process as a human experience, and write the How-Might-We question that opens it up without prescribing the fix.",
    lo=2,
    deliverable="Keep the reframed challenge sentence, the point-of-view statement, the empathy map with at least one named contradiction, and three How-Might-We questions.",
 ),
 5: dict(
    prereqs=[
        "Completed Lab 4 (you have a How-Might-We question worth ideating against).",
        "The Design Thinking Studio Ideate section open, plus a timer.",
        "An AI assistant to multiply and remix ideas once human volume runs out.",
    ],
    trouble=[
        "**The group critiques ideas as they arrive.** Restate the rule: generation and evaluation are separate phases. Judge only in the convergence step.",
        "**Ideation stalls around ten ideas.** Switch technique — Crazy 8s, Worst Possible Idea or SCAMPER — rather than pushing harder on the same one.",
        "**The AI produces fifty bland variations.** Give it a perspective ('as a night-shift nurse', 'as the budget holder') and a constraint; unconstrained volume is noise.",
        "**Convergence picks the safest idea.** Score against impact and desirability, not comfort, and keep one deliberately uncomfortable idea in the shortlist.",
    ],
    challenge="Run one more divergence round using only the Worst Possible Idea technique, then invert the worst idea into something genuinely promising.",
    lo=2,
    deliverable="Keep the full idea list with its volume visible, the technique used at each round, and the shortlist with the reason each idea was selected.",
 ),
 6: dict(
    prereqs=[
        "Completed Lab 5 (you have a selected concept to make tangible).",
        "An AI assistant with image generation available, or a separate AI image tool.",
        "Paper and pen — a low-resolution sketch is a legitimate and often better prototype.",
    ],
    trouble=[
        "**The group polishes instead of testing.** Low resolution is correct. Stop at the time-box and put it in front of someone; a rough artefact tests the assumption just as well.",
        "**The AI wireframe looks plausible but means nothing.** Ask what specific assumption the prototype tests. If it tests nothing, it is decoration.",
        "**No one can say what would falsify the concept.** Write the riskiest assumption first, then build only enough to challenge it.",
    ],
    challenge="Build a deliberately contrasting second prototype of the same concept, so you test two directions instead of falling in love with one.",
    lo=2,
    deliverable="Keep the prototype (sketch, storyboard or AI-generated wireframe), the riskiest assumption it tests, and the feedback from the first person who tried it.",
 ),
 7: dict(
    prereqs=[
        "Day 1 completed — you have a framed, ideated and prototyped concept.",
        "The Padlet Classroom Board open for the group diagnosis.",
        "An AI assistant to summarise the published accounts of the Spotify model.",
    ],
    trouble=[
        "**The group treats the model as a blueprint.** Spotify themselves said it was a snapshot, not a framework. The lab is about reading it honestly, including what did not work.",
        "**'Squads and tribes' becomes a renaming exercise.** Ask what decision rights actually changed. If none did, it is an org chart with new labels.",
        "**Nobody names the trade-off.** High autonomy costs alignment. Force the group to state what Spotify gave up to get what it got.",
    ],
    challenge="Describe the one structural change from the model you could genuinely make in your organisation next quarter, and the alignment cost it would create.",
    lo=3,
    deliverable="Keep your honest reading of the model — what worked, what was overstated, and the trade-off it makes — plus the one change you would actually adopt.",
 ),
 8: dict(
    prereqs=[
        "Completed Lab 7 (you understand what the delivery track is for).",
        "Your Day 1 concept and its How-Might-We question to decompose.",
        "An AI assistant to draft user stories and acceptance criteria for you to correct.",
    ],
    trouble=[
        "**The hill is a feature, not an outcome.** A hill names who, what difference, and how it is measured. 'Build a booking form' is a task, not a hill.",
        "**AI-generated stories are all the same shape.** They usually are — correct them, split the ones hiding two behaviours, and delete the ones with no user value.",
        "**Acceptance criteria restate the story.** They must be falsifiable: a tester should be able to say yes or no without asking the author.",
        "**Estimation turns into hours.** Story points are relative size, not duration. Compare stories against each other, not against a calendar.",
    ],
    challenge="Take the largest story you wrote and split it three different ways — by workflow step, by data variation, and by user type — then argue which split delivers value soonest.",
    lo=3,
    deliverable="Keep the hill statement, the decomposition into epics, features and user stories with acceptance criteria, and your notes on what you had to correct in the AI drafts.",
 ),
 9: dict(
    prereqs=[
        "Completed Lab 8 (you have a backlog to pull from).",
        "A timer — the sprint simulation is deliberately time-boxed.",
        "An AI assistant to draft test data and summarise the retrospective.",
    ],
    trouble=[
        "**Discovery and delivery collapse into one track.** That is the failure mode the lab exists to show. Keep them visibly separate, with discovery running one step ahead.",
        "**The team pulls unvalidated items.** Only validated backlog items enter the delivery track — that is what makes it dual-track rather than just busy.",
        "**The retrospective becomes a status update.** Ask what you would change about how you worked, not what you finished.",
        "**AI writes the retro and nobody disagrees with it.** Use it as a first draft, then have each person add the thing the summary missed.",
    ],
    challenge="Run a second, compressed sprint where discovery finds something that invalidates a delivery item, and practise killing that item without argument.",
    lo=3,
    deliverable="Keep the two-track board, the validated items that entered delivery, the sprint outcome, and the retrospective with the human additions marked.",
 ),
 10: dict(
    prereqs=[
        "Completed Labs 7-9 (you can run the delivery cadence).",
        "The Padlet Classroom Board for the scaling diagnosis.",
        "Your own organisation's size and structure in mind for the transfer question.",
    ],
    trouble=[
        "**Scaling is read as 'more workshops'.** DBS changed how decisions were made and measured. Name the operating-system change, not the training volume.",
        "**The group can't separate theatre from substance.** Ask what would still be true if the innovation programme's branding disappeared tomorrow.",
        "**Leadership commitment is treated as a given.** It was earned with evidence. Identify the small validated win that would buy you the next mandate.",
    ],
    challenge="Design the first 90 days of a scaling plan for your own organisation, built around one measurable win rather than a launch event.",
    lo=4,
    deliverable="Keep your analysis of what DBS actually changed, and a 90-day scaling plan naming the first validated win, its owner and the decision it would unlock.",
 ),
 11: dict(
    prereqs=[
        "Completed Lab 10 (you are thinking at organisational scale).",
        "The Design Thinking Studio or Padlet board for mapping the system.",
        "A willingness to sit with an uncomfortable case — this one involves real harm.",
    ],
    trouble=[
        "**The group blames individuals.** Systems thinking looks for the structure that made those decisions rational. Name the incentive and the feedback loop that was missing.",
        "**The causal map becomes a timeline.** A timeline is sequence; a system map shows loops. Draw at least one loop that reinforces itself.",
        "**'Local optimisation' stays abstract.** Point at a specific team optimising a specific metric, and trace what that did to the whole.",
    ],
    challenge="Map one local optimisation in your own organisation — a team hitting its target in a way that costs another team more — and design the feedback loop that would surface it.",
    lo=4,
    deliverable="Keep the system map with its reinforcing loop, the local optimisation identified, and the missing feedback loop you would install to catch it earlier.",
 ),
 12: dict(
    prereqs=[
        "Completed Labs 10-11 (you can see the system the metrics sit inside).",
        "Your Day 1 concept and your 90-day scaling plan, to attach metrics to.",
        "An AI assistant to generate candidate KPIs for you to cut down.",
    ],
    trouble=[
        "**Every metric is an activity count.** Workshops run and ideas generated measure effort. Pair each with a customer-value and a business-value measure.",
        "**No metric would ever change a decision.** Apply the test explicitly: if this number went the wrong way, what would we stop doing? If nothing, cut the metric.",
        "**The AI produces thirty KPIs.** That is the easy part. The work is cutting to the three you would actually govern by, and stating the threshold for each.",
        "**Thresholds are set after the fact.** Agree the number that would stop the work before you start, or the metric becomes a justification.",
    ],
    challenge="Write the kill criterion for your own innovation initiative — the specific result that would make you stop — and check whether anyone senior would actually honour it.",
    lo=4,
    deliverable="Keep your final set of three to five innovation metrics spanning customer, business and societal value, each with a threshold and the decision it would drive. This is the capstone deliverable of the course.",
 ),
}


def slug(title):
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if len(s) > 60:
        s = s[:60].rstrip("-")
    return s


def steps_md(steps):
    out = []
    for i, (instr, cmd) in enumerate(steps, 1):
        out.append(f"### Step {i}\n\n{instr}")
        if cmd:
            out.append("Prompt to use (paste into ChatGPT, Claude or Gemini — or your image tool where the step says so — and adapt the bracketed parts):\n\n```text\n" + cmd + "\n```")
    return "\n\n".join(out)


def lab_filename(lab):
    return f"lab-{lab['num']:02d}-{slug(lab['title'])}.md"


def build_lab(lab):
    e = ENRICH[lab["num"]]
    topic = lab["topic"]
    mins = MINS.get(lab["num"], 45)
    day = DAYS.get(lab["num"], 1)
    parts = []
    parts.append(f"# Lab {lab['num']} — {lab['title']}\n")
    parts.append(
        f"**Topic 0{topic}:** {TOPIC_TITLE[topic]}  |  **Day {day}**  |  "
        f"**Approx. {mins} min**  |  **Course:** {C.TITLE}\n"
    )
    # This course is case-study driven: each lab carries the real case and a
    # scenario placing the learner in a comparable organisation. Both come from
    # the same single source as everything else.
    if lab.get("case"):
        parts.append("## The Case\n\n" + lab["case"] + "\n")
    if lab.get("scenario"):
        parts.append("## Your Scenario\n\n" + lab["scenario"] + "\n")
    elif SCENARIO:
        parts.append("## Scenario\n\n" + SCENARIO + "\n")
    parts.append("## Goal\n\n" + lab["objective"] + "\n")
    parts.append("## What you'll build\n\n" + lab["build"] + "\n")
    parts.append("**Tools and techniques:** " + lab["services"] + "\n")
    parts.append("## Prerequisites\n\n" + "\n".join("- " + p for p in e["prereqs"]) + "\n")
    parts.append("## Steps\n\n" + steps_md(lab["steps"]) + "\n")
    parts.append("## Test it\n\n" + lab["test"] + "\n")
    if lab.get("debrief"):
        parts.append("## Debrief — what this case should surface\n\n" + lab["debrief"] + "\n")
    parts.append("## Troubleshooting\n\n" + "\n".join("- " + t for t in e["trouble"]) + "\n")
    parts.append("## Challenge\n\n" + e["challenge"] + "\n")
    lo = C.LEARNING_OUTCOMES[e["lo"] - 1]
    lo_text = lo.split(":", 1)[1].strip().rstrip(".")
    parts.append(f"## Reflection\n\nLO{e['lo']} — In your own words: {lo_text}?\n")
    parts.append("## Deliverable\n\n" + e["deliverable"] + "\n")
    parts.append("---\n")
    parts.append(
        f"*{C.TITLE} · {C.COURSE_CODE} · Version {C.VERSION} · © 2026 {C.ORG}*"
    )
    return "\n".join(parts) + "\n"


def build_readme(files):
    rows = []
    for lab in LABSLIST:
        fn = files[lab["num"]]
        day = DAYS.get(lab["num"], 1)
        rows.append(
            f"| {day} | 0{lab['topic']} | {lab['num']:02d} | [{lab['title']}]({fn}) |"
        )
    md = []
    md.append(f"# Labs — {C.TITLE}\n")
    md.append(f"**Course Code:** {C.COURSE_CODE}  |  **Version {C.VERSION} · {C.VERSION_DATE}**\n")
    md.append(
        "The 12 labs are case-study driven: across two days you diagnose twelve real organisations and rebuild "
        "the method for your own. Day 1 sets the foundations — Airbnb on why a method alone does not save a "
        "business, Netflix vs Blockbuster on innovation as an operating system, and an honest look at where "
        "generative AI helps and where it invents — then moves into framing and ideation with GE, IDEO and a "
        "rapid AI prototyping sprint. Day 2 turns to delivery and scale: Spotify's model read honestly, "
        "converting ideas into an agile backlog with GenAI, a dual-track sprint simulation, then DBS Bank on "
        "scaling to 25,000 people, Boeing's 737 MAX on systems thinking, and designing innovation metrics that "
        "change a decision. Every lab runs in the browser on the Design Thinking Studio and Padlet Classroom "
        "Board at alfredang.github.io — there is nothing to install. There is **no assessment** — each lab "
        "verifies itself with a 'Test it' step.\n"
    )
    md.append("| Day | Topic | Lab | Title |")
    md.append("|---:|---|---:|---|")
    md.extend(rows)
    md.append("")
    md.append("## Tools\n")
    md.append("See [tools.md](tools.md) for the browser-based ed-tools and materials used across the labs.")
    return "\n".join(md) + "\n"


def main():
    os.makedirs(LABS, exist_ok=True)
    # remove stale lab-*.md so renamed labs don't linger
    for old in glob.glob(os.path.join(LABS, "lab-*.md")):
        os.remove(old)
    files = {}
    for lab in LABSLIST:
        fn = lab_filename(lab)
        files[lab["num"]] = fn
        with open(os.path.join(LABS, fn), "w", encoding="utf-8") as fh:
            fh.write(build_lab(lab))
        print("wrote labs/" + fn)
    with open(os.path.join(LABS, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(build_readme(files))
    print("wrote labs/README.md")


if __name__ == "__main__":
    main()
