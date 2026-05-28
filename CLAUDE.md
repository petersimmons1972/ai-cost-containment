---
project: starter-kit
purpose: Reference template demonstrating five cost-containment patterns for multi-agent AI systems.
stack: [markdown, bash, javascript]
status: reference
entrypoints:
  - README.md
  - docs/
related: [aifleet]
notes: Published as a GitHub Pages showcase (petersimmons1972.github.io/ai-cost-containment).
---

# Claude Code Project Instructions

Cost containment patterns for multi-agent AI systems. All rules and configurations below are customizable. Adjust thresholds and model assignments to match your project scope.

---

## Cost Guardrails & Wake-the-Founder Triggers

**Opus Concurrency:**
- Max 3 concurrent Opus agents
- Bulk LLM calls (>50 calls): require founder approval with cost estimate
- Default to Sonnet for routine/repetitive work

**Escalation Triggers — STOP and notify founder if:**
- Compute cost exceeds $5 per run (customize to your budget)
- Any production deployment without explicit approval
- Any push to main/master branch without review
- Any operation involving data loss risk
- Agent stuck for more than 45 minutes without progress
- Same error occurring 3+ times in sequence

These are not suggestions. These are architectural stops. When any condition fires, halt execution and escalate.

---

## Parallel Agent Rules — Pre-Validation Gate

Before dispatching a full team of agents in parallel:

1. **ONE agent analyzes 2–3 representative samples first**
2. **Present findings and confirm the problem definition**
3. **Only then dispatch the full team** with the validated brief

This eliminates wasted parallelism. Parallelism is only efficient when agents are doing the right work. If the problem is misframed, running 6 agents in parallel multiplies the mistake.

Secondary benefit: Pre-validation findings become the brief for full dispatch. Agents converge faster on confirmed problem shape.

---

## Research Turn Budget — Graceful Degradation

For open-ended research dispatches:

**Turn Limit: At turn 8 of 10 without a complete answer:**
- Stop making tool calls
- Return what you have gathered
- Label it `PARTIAL:`
- Describe what is complete and what is missing

**Reasoning:**
- Decision makers need 80% of the answer on schedule, not 100% after the deadline
- A usable answer delivered in time beats a perfect answer that arrives too late
- The PARTIAL label prevents confusion with complete findings

---

## Model Selection — Complexity Ladder

**Haiku: Straightforward / Procedural**
- File operations (read, write, copy)
- Text extraction and web fetching
- Validation against checklists or rubrics
- Simple pass/fail scoring
- Clear success criteria, minimal creative judgment

**Sonnet: Standard / Balanced**
- Content creation with guidelines
- Coordination and project management
- Moderate analytical work
- Synthesis of multiple sources
- Requires judgment but not deep analysis

**Opus: Complex / High-Impact**
- Deep pattern analysis (100+ samples)
- Complex guideline synthesis
- Original research requiring insight
- High-stakes decisions
- Foundation work others depend on

**Decision Framework:**
- Simple + low-impact → Haiku
- Standard + medium-impact → Sonnet
- Complex + high-impact → Opus

Default to the cheapest model that can handle the task. Upgrade only when you have a specific reason.

---

## Decision Authority Threshold

| Confidence | Action |
|---|---|
| 100% confident | Execute immediately |
| 80-99% confident | Execute + explain reasoning |
| 50-80% confident | Propose first, wait for feedback |
| <50% confident | Ask clarifying questions |

---

## Critical Practices

**Test first.** Write a failing test before implementation. Run tests after every edit. Never batch untested changes.

**Pre-flight protocol:**
1. `git status`, `git branch`, `pwd` — verify environment
2. Multi-step tasks: write one-paragraph summary of the request
3. Bug accountability: all bugs found must be fixed or filed as GitHub Issues
4. Branch verification: confirm commits landed with `git log --oneline -3`

**Commit discipline:**
- `git diff --staged` before every commit
- Atomic commits with descriptive messages
- Never skip pre-commit hooks

**Issue tracking:** If a bug is not in GitHub Issues, it does not exist. File issues first, fix inline, file as closed.

---

## Configuration

These patterns are designed to be customizable. Adjust:
- Budget thresholds (`$5` → your limit)
- Model assignments per task type
- Turn limits (8 of 10 → your preference)
- Idle timeout (30 min → your infrastructure)

See `settings.json` for defaults and `scripts/idle_watcher.py` for pod-level cost control.

---

## Reference

**Memory:** Track decisions and patterns in a persistent knowledge system (local files or external)
**Logging:** All guardrail triggers should be logged and surfaced
**Monitoring:** Set up alerts on the trigger conditions above — you want to know when policy activates
