![A WWII Operations Room — Edward Ardizzone, c.1943](ardizzone-operations-room-1943.jpg)
*Edward Ardizzone, "A WWII Operations Room, possibly Italy," c. 1943. Ink and watercolor. Public domain.*

> **[→ Full illustrated showcase with period artwork and diagrams](https://petersimmons1972.github.io/ai-cost-containment/)**

---

One afternoon a validation agent hit an ambiguous case and started retrying. Not once. Not three times. It cycled through the same error for forty-five minutes, calling the API on every loop, at Opus pricing the entire time. No alarm. No stop condition. Just a quiet spiral I discovered when I opened the billing console the next morning.

That was the day I stopped thinking about this as a software problem and started thinking about it as an operations problem.

These five patterns are what I built. None of them are complicated. All of them are necessary. I'm publishing them so you don't have to discover them the same way I did.

---

## The Five Patterns

**Pattern 01 — The Idle Watcher**

*"A process that consumes without producing is an orphan. Orphans cost money."*

A lightweight Python script runs inside your Kubernetes pod as the main process. It watches the workspace for file activity. After thirty minutes of silence, it scales the deployment to zero and exits. No external watchdog. No cron job. No operator watching a dashboard at 2am. The pod knows when it is done and handles its own cleanup.

```
IDLE_TIMEOUT_SECONDS=1800
POD_NAMESPACE=your-namespace
DEPLOYMENT_NAME=your-deployment
```

---

**Pattern 02 — Wake-the-Founder**

*"The admiral writes his Night Orders before he sleeps — a precise list of conditions that warrant waking the commanding officer."*

Five dollars. Forty-five minutes. Three identical errors in a row. A pending production deploy. A push to main. Any one of these fires the stop condition. The agent halts and escalates. This is not distrust of the system. It is architectural honesty about where autonomous judgment ends and human judgment must begin. You define the boundary before you need it, not after you discover it was missing.

```
STOP if: > $5 compute · > 45 min stuck · same error 3x
         data loss risk · production deploy · push to main
```

---

**Pattern 03 — The Model Complexity Ladder**

*"Force economy: you do not deploy the carrier group to scout a harbor."*

About sixty percent of what a multi-agent system does is procedural — file reads, text extraction, checklist validation, structured formatting. Haiku handles all of it. Another thirty percent is standard analytical work: content creation, synthesis, judgment calls with clear criteria. Sonnet handles that. The remaining ten percent is genuinely complex: deep pattern analysis, high-stakes architectural decisions, original research. That is Opus country. Running everything on Opus because Opus is impressive is not engineering. It is waste, dressed up as quality.

```
Simple + low-impact   → Haiku   (60% of work)
Standard + mid-impact → Sonnet  (30% of work)
Complex + high-impact → Opus    (10% of work)
```

---

**Pattern 04 — The Pre-Validation Gate**

*"Reconnaissance before assault. Confirm the objective exists before committing the regiment."*

Before you dispatch six agents in parallel, dispatch one. Give it two or three representative samples and ask it to characterize the problem. Review those findings. Confirm the problem definition is correct. Then dispatch the team with a validated brief. Parallelism is a force multiplier — which means it multiplies mistakes just as efficiently as it multiplies correct work. The gate costs you ten minutes. It saves you from six agents running for an hour on the wrong problem.

```
1. One agent · 2-3 samples · get findings
2. Confirm problem definition
3. Deploy full team with validated brief
```

---

**Pattern 05 — The Research Turn Budget**

*"The commander does not wait for complete intelligence. He waits for sufficient intelligence."*

Every research agent gets a turn budget. At turn eight of ten, if there is no complete answer, the agent stops making tool calls and returns what it has. It labels the result `PARTIAL:` and describes what is complete and what is missing. This is not failure. This is professional honesty about the state of knowledge at a given moment. Decision makers need eighty percent of the answer on schedule. They do not need one hundred percent of the answer after the deadline has passed.

```
Turn 8 of 10: STOP. Return what you have. Label it PARTIAL.
Document gaps. Let the decision-maker decide.
```

---

## Get Started in 5 Minutes

```bash
git clone https://github.com/petersimmons1972/ai-cost-containment.git
cd ai-cost-containment
./setup.sh
```

The setup script asks two questions: your monthly compute budget per run, and your project name. It patches `AGENTS.md`, the instruction file, automatically. Copy `AGENTS.md` to your project root; the kit ships no `CLAUDE.md`. Everything else works as-is.

For Kubernetes deployments, add the Idle Watcher:

```bash
cp scripts/idle_watcher.py /your/deployment/
# Set env vars: POD_NAMESPACE, DEPLOYMENT_NAME, IDLE_TIMEOUT_SECONDS
```

Full documentation: [petersimmons1972.github.io/ai-cost-containment](https://petersimmons1972.github.io/ai-cost-containment/)

---

## About

These patterns came from production. A multi-agent AI system I've been building for automated analytical work required real cost discipline — not as an afterthought, but as architecture.

Peter Simmons is an AI systems engineer. [LinkedIn](https://www.linkedin.com/in/peter-simmons/) · [GitHub](https://github.com/petersimmons1972)

---

*Released to the public domain. Take what is useful. Return what you improve.*
