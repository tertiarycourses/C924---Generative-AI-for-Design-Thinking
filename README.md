# C924 — Generative AI for Design Thinking

Combine the Design Thinking methodology with generative AI to empathise, define, ideate, prototype and
test faster. This two-day, hands-on course teaches you to use general-purpose generative AI assistants —
**ChatGPT**, **Claude** and **Gemini** — together with AI image and prototyping tools across the entire
human-centred process: AI-assisted user research and sentiment analysis, empathy maps and personas,
problem framing and How-Might-We questions, ideation at scale, rapid prototyping (storyboards,
wireframes, service blueprints), usability testing and feedback analysis, then compelling storytelling,
pitches and AI-accelerated design sprints — while keeping real people and every decision firmly human.

## Course Information

- **Course Code:** C924
- **Course Title:** Generative AI for Design Thinking
- **Duration:** 2 days / 15 hours
- **Level:** Beginner
- **Mode:** Instructor-led, hands-on practical labs
- **Course Registration:** [Generative AI for Design Thinking](https://www.tertiarycourses.com.sg/generative-ai-for-design-thinking.html)

## One Connected Project

Every lab builds one **connected deliverable** — the **Meridian Design Thinking Playbook**, for a
fictional neighbourhood clinic, **Meridian Community Health**, that wants to redesign its frustrating
patient experience. You start in Lab 1 by setting up an AI design-thinking toolkit and prompt library,
and across the two days take the challenge all the way from empathy to a tested, told and delivered
concept by Lab 12: a framed challenge and AI-value opportunity map, empathy research with sentiment
analysis, an empathy map and personas, a point-of-view statement and How-Might-We questions, generated,
scored and visualised ideas, a storyboard, wireframe and service blueprint, a usability test plan with
A/B variations and feedback analysis, a compelling story and pitch, and an AI-accelerated design-sprint
and embedding plan. Wherever possible you use your **own** non-confidential challenge; a Meridian
challenge brief with sample inputs is supplied in [labs/reference-pack/](labs/reference-pack/) for
everyone to follow along.

There is **no assessment** — this is a commercial short course. Each lab proves itself with an
explicit *Test it* verification step instead.

## What You'll Learn

| Topic | Coverage |
|---|---|
| 01 — Foundations of Design Thinking and Generative AI | Introduction to Design Thinking & generative AI · popular GenAI tools (ChatGPT, Claude, image generators) · writing effective prompts for innovation · the AI-accelerated Design Thinking process |
| 02 — Empathise and Define with AI | Researching & understanding users with AI · sentiment analysis, empathy maps & personas · synthesising insights & defining problems · framing How-Might-We questions |
| 03 — Ideate and Prototype with AI | Generating ideas at scale · selecting & refining concepts · creating rapid prototypes · visualising solutions (concept visuals, wireframes, service blueprints) |
| 04 — Test, Story-tell and Deliver with AI | Testing ideas & gathering feedback · iterating with AI · crafting compelling stories & pitches · running AI-accelerated design sprints · measuring & embedding the practice |

## Labs

Twelve connected hands-on labs (3 per topic, 6 per day). See [labs/README.md](labs/README.md) for the
index, [labs/tools.md](labs/tools.md) for the accounts and tools used, and
[labs/reference-pack/](labs/reference-pack/) for the Meridian challenge brief and sample inputs.

## Courseware

Built artifacts live in [`courseware/`](courseware/):

- Trainer slide deck — `Generative AI for Design Thinking (C924)-v1.0.pptx` (+ PDF)
- Learner Guide — `LG-*.docx` (+ PDF); the Markdown mirror is at the repo root
- Lesson Plan — `LP-*.docx` (+ PDF)

## Building the Courseware

Everything is generated from a single source (`course_data.py` + `data_domainN.py`) so the deck,
Lesson Plan, Learner Guide and labs stay 100% aligned:

```bash
bash .claude/skills/non-wsq-courseware-build/build/build_courseware.sh
```

## Non-WSQ

This is a **non-WSQ** commercial short course. It carries **no** WSQ, SSG/SkillsFuture, TRAQOM,
digital-attendance, funding/subsidy or assessment content — those are deliberately excluded.

---

© 2026 Tertiary Infotech Academy Pte Ltd · UEN 201200696W
