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
_PRE_RESP = "Your responsible-AI checklist and prompt library from Lab 2 open beside you."
_PRE_PLAYBOOK = "Your Meridian-Design-Thinking-Playbook folder and the supplied Meridian challenge brief (labs/reference-pack/) open."

ENRICH = {
 1: dict(
    prereqs=[
        "A laptop with a modern browser and a reliable internet connection — every generative feature runs in the cloud.",
        "Access to at least one AI assistant (ChatGPT, Claude or Gemini), signed in, plus an AI image tool available (image generation in ChatGPT/Gemini/Copilot, or Firefly/Leonardo.Ai).",
        "The supplied Meridian challenge brief open (labs/reference-pack/), and a documents or notes folder for your playbook.",
    ],
    trouble=[
        "**An assistant asks you to sign in or hits a usage limit.** Sign in with a free account; if one tool is rate-limited, switch to another of the three — the labs work with any of them.",
        "**The image tool is not obvious.** Image generation is built into ChatGPT and Gemini and into Microsoft Copilot/Designer — any of these is enough; a dedicated tool is optional.",
        "**The three tools give quite different answers.** That is expected and is the point of the comparison — the prompt and your review matter more than which tool you use.",
    ],
    challenge="Give all three assistants a slightly harder design task (for example 'suggest three ways AI could help a rushed 10-minute consultation') and note which gave the most useful, specific answer — and why.",
    lo=1,
    deliverable="Keep your tool-comparison note and your captured Meridian design brief — they open your playbook and set the prompt-review-own habit for every later lab.",
 ),
 2: dict(
    prereqs=[
        "Completed Lab 1 (your AI toolkit is set up and you have captured the challenge brief).",
        _PRE_PLAYBOOK,
    ],
    trouble=[
        "**The structured prompt still gives a generic answer.** Make the context slot more specific to Meridian and tighten the constraints; vague context is the usual cause.",
        "**The template has no clear slots.** Ask the assistant to mark every variable part with [SQUARE BRACKETS] so anyone can reuse it without rewriting it.",
        "**Unsure what counts as sensitive data.** Treat anything that identifies a real person, a patient, a credential or proprietary material as off-limits for a public assistant — when in doubt, leave it out.",
    ],
    challenge="Rewrite the structured prompt for a completely different challenge of your own (not a clinic) using the same five slots, proving the template travels beyond Meridian.",
    lo=2,
    deliverable="Keep your prompt library and one-page responsible-AI checklist open beside you for every remaining lab — they are the craft and the discipline the whole course relies on.",
 ),
 3: dict(
    prereqs=[
        "Completed Labs 1-2 (toolkit, challenge brief, prompt library and responsible-AI checklist ready).",
        "Your Lab 1 design brief to hand to paste into the framing prompt.",
    ],
    trouble=[
        "**The use-case scan feels generic.** Ask for one concrete named example per sector and force three patterns that transfer to a clinic — specificity beats breadth.",
        "**The framing is too broad.** Narrow to one primary user and one part of the visit; a sharp small scope beats a vague big one.",
        "**The opportunity map over-claims for AI.** Prompt it to be honest about where AI helps little and where human contact is essential.",
    ],
    challenge="Reframe the same challenge for a different primary user (an older, less digitally-confident patient) and see how the opportunity map changes — proving framing drives everything downstream.",
    lo=3,
    deliverable="Keep the sector scan, your framed challenge and the opportunity map with safeguards — the plan that guides which stages you lean on AI for.",
 ),
 4: dict(
    prereqs=[
        "Completed Lab 3 (you have a framed challenge and an opportunity map).",
        "The supplied Meridian patient reviews and survey responses open (labs/reference-pack/), and " + _PRE_RESP,
    ],
    trouble=[
        "**The sentiment analysis over-states a trend.** Sample sizes here are small — tell the AI to flag low-confidence findings, and read a few raw reviews yourself to confirm.",
        "**The AI invents a quote or a fact.** It may only use the supplied text — re-prompt with 'use only what the feedback says' and correct anything not supported by a real review.",
        "**The themes are too generic.** Force the AI to group frustrations by visit stage (booking, waiting, consult, follow-up) and to attach the evidence for each.",
    ],
    challenge="Take one visit stage and predict what a real 20-minute patient interview would add beyond what the reviews already tell you — the gap is why you still talk to real people.",
    lo=4,
    deliverable="Keep the interview guide and the sentiment analysis (with the strongest frustration identified) as the first part of the Empathise section of your playbook.",
 ),
 5: dict(
    prereqs=[
        "Completed Lab 4 (you have a sentiment analysis and the strongest frustration).",
        "Your Lab 4 findings ready to paste into the empathy-map prompt, and " + _PRE_RESP,
    ],
    trouble=[
        "**The empathy map mixes fact and guess.** Ask it to mark every inference separately from quoted evidence, so you know what to check with real patients.",
        "**The personas feel like stereotypes.** Prompt for distinct, research-grounded groups and strip any assumption not supported by the feedback; mark inferences to validate.",
        "**Only one real persona emerges.** Force two genuinely distinct groups from the feedback (for example a busy working parent and an older patient) rather than two versions of the same person.",
    ],
    challenge="Take one persona and predict how their answers to your interview questions might differ from the other persona's — testing your empathy for each group.",
    lo=4,
    deliverable="Keep the empathy map, personas, per-persona questions and validation notes as the Empathise section of your playbook.",
 ),
 6: dict(
    prereqs=[
        "Completed Lab 5 (you have an empathy map and personas).",
        "Your Lab 4-5 findings ready to paste into the clustering prompt, and " + _PRE_RESP,
    ],
    trouble=[
        "**The clusters overlap or are vague.** Ask for 4-6 distinct themes each with its evidence, and merge or split until each names a real, separate need.",
        "**The point-of-view hides a solution.** A POV should name a user, a need and an insight — no solution; rewrite any POV that already implies the fix.",
        "**The How-Might-We questions are really solutions.** Trim any HMW that prescribes an answer; a good HMW opens the space rather than closing it.",
    ],
    challenge="Write a second point-of-view statement for a different theme and generate its How-Might-We questions, so you can compare which problem is more worth solving.",
    lo=5,
    deliverable="Keep the themes, your chosen focus, the final point-of-view statement and the selected How-Might-We questions as the Define section of your playbook.",
 ),
 7: dict(
    prereqs=[
        "Completed Lab 6 (you have a point-of-view and How-Might-We questions).",
        "Your selected How-Might-We question to hand, and " + _PRE_RESP,
    ],
    trouble=[
        "**The ideas are safe and repetitive.** Push for range and novelty, and use the perspective and remix prompts — different lenses break the obvious-answer rut.",
        "**The AI repeats the same idea in different words.** Tell it explicitly to avoid duplicates and to make each idea genuinely distinct.",
        "**The perspective ideas still feel generic.** Insist each sounds like it came from that person (a rushed nurse, an anxious patient) — the voice should change with the lens.",
    ],
    challenge="Generate 5 more ideas under a different extreme constraint ('what if the clinic came to the patient?') to stretch the solution space, then see if any reshape your shortlist.",
    lo=6,
    deliverable="Keep the full idea list — the 20, the perspective ideas, the combined concepts and the stretch ideas — and your 6-8 shortlist, as the first part of the Ideate section.",
 ),
 8: dict(
    prereqs=[
        "Completed Lab 7 (you have a shortlist of ideas to score).",
        "Your AI image tool ready for the concept visuals, and " + _PRE_RESP,
    ],
    trouble=[
        "**Scoring feels arbitrary.** Define the criteria clearly (impact, effort, desirability), demand a one-line rationale per score, and remember the score guides — you decide.",
        "**Concept visuals come out cluttered or off.** Keep the image prompt simple, name the style ('clean flat illustration, no text'), and regenerate; the visual only needs to be reactable, not polished.",
        "**You are over-attached to one idea.** Set the runners-up aside without deleting them, so a later test can bring one back if the favourite fails.",
    ],
    challenge="Generate a concept visual for one idea you rejected, and see whether making it concrete changes your mind — sometimes a picture rescues a good idea a bullet point buried.",
    lo=6,
    deliverable="Keep the scoring matrix, your selected and refined concepts and the concept visuals as the Ideate section of your playbook.",
 ),
 9: dict(
    prereqs=[
        "Completed Lab 8 (you have a selected concept and a concept visual).",
        "An AI image tool or a low-code/no-code approach for the wireframe, and " + _PRE_RESP,
    ],
    trouble=[
        "**The storyboard is abstract.** Force one concrete sentence per frame on what the patient sees, does and feels; a storyboard should read like a scene, not a summary.",
        "**The wireframe looks too finished.** Keep it low-fidelity — grey boxes, placeholder text, no colour — so testers react to structure, not styling.",
        "**The service blueprint is thin behind the scenes.** Prompt specifically for back-stage steps and support systems; the value is exposing the hidden work that must happen.",
    ],
    challenge="Prototype a second, contrasting concept as a quick storyboard so you can test two directions instead of falling in love with one.",
    lo=7,
    deliverable="Keep the storyboard, wireframe and service blueprint — with the riskiest assumption flagged — as the Prototype section of your playbook.",
 ),
 10: dict(
    prereqs=[
        "Completed Lab 9 (you have a prototype and a riskiest assumption).",
        "The supplied sample usability feedback (labs/reference-pack/), or peers in the room to run a quick test with, and " + _PRE_RESP,
    ],
    trouble=[
        "**The test plan tests everything.** Focus on the single riskiest assumption; 3-4 tasks and 5 users teach more than a sprawling script.",
        "**The A/B variations differ in too many ways.** Change one thing between A and B so you can attribute any difference; state the one hypothesis each tests.",
        "**The AI treats predictions as conclusions.** Insist the outcome prediction is a signal to validate with real patients, and sanity-check severity against how a real patient would feel.",
    ],
    challenge="Design how you would run this test with 5 real patients in a waiting room in under 30 minutes, including how you would stay unbiased and protect their privacy.",
    lo=7,
    deliverable="Keep the test plan, A/B variations, feedback analysis, prediction signal and iteration list as the Test section of your playbook.",
 ),
 11: dict(
    prereqs=[
        "Completed Labs 1-10 (you have the whole project arc — patient, insight, concept and test findings — to tell).",
        "Your Test findings and your Lab 2 executive-summary template to hand, and " + _PRE_RESP,
    ],
    trouble=[
        "**The story leads with the process, not the patient.** Open on a real patient and their frustration; the method is not the story, the human is.",
        "**The pitch over-claims.** Back every claim with your real research and testing, cut the hype, and mark clearly what still needs validating.",
        "**The executive summary is too long.** Force it to one page with a three-line lead — challenge, insight, ask — and keep the detail in reserve.",
    ],
    challenge="Deliver the first two minutes of the pitch to a partner as if to clinic leadership, then have them ask the single hardest question — and note how you would answer with evidence.",
    lo=8,
    deliverable="Keep the story arc, the pitch outline and the executive summary as the Story-tell section of your playbook.",
 ),
 12: dict(
    prereqs=[
        "Completed Labs 1-11 (you have every stage's output and a pitch saved).",
        "Your Lab 3 success measures and your Lab 11 executive summary to hand, and " + _PRE_RESP,
    ],
    trouble=[
        "**The design-sprint plan is unrealistic.** Give the AI the real team size and time and tell it to keep each day doable; a plausible-looking full sprint is usually over-full.",
        "**Metrics drift into vanity numbers.** Keep a small set across process, quality and outcome, tie outcomes to the Lab 3 measures, and cut anything easily gamed.",
        "**The playbook reads as disconnected sections.** Do a consistency pass so it flows as one story from challenge to tested solution, and lead with the executive summary.",
    ],
    challenge="Present the executive summary and sprint plan to a partner as if to clinic leadership in two minutes, then have them ask the one hardest question — and note how you would answer with evidence.",
    lo=8,
    deliverable="Keep the complete, assembled Meridian Design Thinking Playbook — toolkit, prompts, framing, empathy, define, ideate, prototype, test, story, sprint plan, metrics, embedding plan and executive summary. This is the end-to-end deliverable the course set out to build.",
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
    if SCENARIO:
        parts.append("## Scenario\n\n" + SCENARIO + "\n")
    parts.append("## Goal\n\n" + lab["objective"] + "\n")
    parts.append("## What you'll build\n\n" + lab["build"] + "\n")
    parts.append("**Tools and techniques:** " + lab["services"] + "\n")
    parts.append("## Prerequisites\n\n" + "\n".join("- " + p for p in e["prereqs"]) + "\n")
    parts.append("## Steps\n\n" + steps_md(lab["steps"]) + "\n")
    parts.append("## Test it\n\n" + lab["test"] + "\n")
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
        "All 12 labs build one connected **Meridian Design Thinking Playbook**, which you begin in Lab 1 and "
        "finish in Lab 12 — taking a fictional community clinic's patient-experience challenge through the full "
        "Design Thinking process and beyond with ChatGPT, Claude, Gemini and AI image and prototyping tools: "
        "setting up the toolkit, writing effective design prompts and a responsible-AI checklist, mapping the "
        "AI-accelerated process and framing the challenge, then Empathise (research, sentiment analysis, empathy "
        "map, personas), Define (clustering, point-of-view, How-Might-We), Ideate (generate at scale, score, "
        "select, visualise), Prototype (storyboard, wireframe, service blueprint) and Test (usability plan, A/B, "
        "feedback analysis, iterate), closing with a compelling story and pitch, an AI-accelerated design sprint, "
        "success metrics, an embedding plan and an assembled, presented playbook. A Meridian challenge brief with "
        "sample inputs is supplied in `reference-pack/`; use your own non-confidential challenge wherever you "
        "prefer. There is **no assessment** — each lab verifies itself with a 'Test it' step.\n"
    )
    md.append("| Day | Topic | Lab | Title |")
    md.append("|---:|---|---:|---|")
    md.extend(rows)
    md.append("")
    md.append("## Tools\n")
    md.append("See [tools.md](tools.md) for the accounts and tools used across the labs, and "
              "[reference-pack/](reference-pack/) for the Meridian challenge brief and sample inputs.")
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
