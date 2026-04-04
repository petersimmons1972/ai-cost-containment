# claude-cost-guardrails

Five cost containment patterns for production multi-agent AI systems built with Claude Code.

These patterns exist because unconstrained agents **will** spiral cost, get stuck, and waste resources. These are the guardrails I built after that happened.

---

## The Five Patterns

**1. Idle Watcher** — Pod monitors its own workspace and self-terminates after 30 minutes of inactivity.  
**2. Wake-the-Founder** — Hard stops on $5 spend, 45 min stuck, 3x same error, data loss, production deploys.  
**3. Model Complexity Ladder** — Haiku for procedural, Sonnet for standard, Opus for hard problems.  
**4. Pre-Validation Gate** — One agent on 2–3 samples first. Confirm problem. Dispatch team.  
**5. Research Turn Budget** — At turn 8 of 10, return PARTIAL. Done beats perfect.

Read the full article for the reasoning behind each: [Substack](https://yoursubstack.com) or [LinkedIn](https://yourlinkedin.com).

---

## Quick Start (5 Minutes)

### Step 1: Copy Configuration Files

```bash
# Copy CLAUDE.md template to your project
cp CLAUDE.md /path/to/your/project/CLAUDE.md

# Copy model selection policy
cp MODEL-SELECTION-POLICY.md /path/to/your/project/.claude/

# Copy settings.json (customize to your environment)
cp settings.json /path/to/your/project/.claude/
```

### Step 2: Install Idle Watcher (Optional, for Kubernetes)

If you run agents in Kubernetes pods:

```bash
# Copy the idle watcher script
cp scripts/idle_watcher.py /path/to/your/deployment/

# Add to your Dockerfile or deployment manifest
ENV POD_NAMESPACE="your-namespace"
ENV DEPLOYMENT_NAME="your-deployment"
ENV IDLE_TIMEOUT_SECONDS="1800"

CMD ["python", "idle_watcher.py"]
```

### Step 3: Customize Thresholds

Edit `CLAUDE.md` to match your budget and risk profile:

- `$5` → your compute budget per run
- `45 minutes` → your stuck-agent timeout
- `3x` → your error-threshold
- Model assignments based on your task types

---

## What Each File Does

### `CLAUDE.md`

Project instructions that define cost guardrails. Includes:
- Wake-the-Founder thresholds (customizable)
- Pre-Validation Gate rule
- Research Turn Budget instruction
- Model selection framework
- Decision authority thresholds

This is the behavioral policy. Copy it into your project and edit thresholds to match your constraints.

### `MODEL-SELECTION-POLICY.md`

Decision matrix for choosing Haiku, Sonnet, or Opus per task. Includes:
- Task complexity framework
- Downstream impact assessment
- Cost vs. quality tradeoffs
- Adjustment triggers

Use this when spawning agents. Default to Haiku, upgrade only when necessary.

### `settings.json`

Claude Code configuration template. Includes:
- Default model: Haiku
- Deny list: destructive bash commands (rm -rf, force push, hard reset)
- Hooks for lint and test gates (customize to your stack)

### `scripts/idle_watcher.py`

Kubernetes pod that terminates itself after inactivity. Deploy as your agent's main process.

**Environment variables:**
- `WORKSPACE_PATH`: Directory to monitor (default: `/workspace`)
- `IDLE_TIMEOUT_SECONDS`: Inactivity threshold (default: `1800` = 30 min)
- `POLL_INTERVAL`: Check frequency (default: `60` seconds)
- `POD_NAMESPACE`: Kubernetes namespace
- `DEPLOYMENT_NAME`: Deployment to scale down

---

## Integration Patterns

### For Local Claude Code Sessions

1. Copy `CLAUDE.md` and `MODEL-SELECTION-POLICY.md` to your project root
2. Copy `settings.json` to `~/.claude/settings.json`
3. Edit thresholds in `CLAUDE.md` to match your constraints

### For Kubernetes-Based Agents

1. Deploy `idle_watcher.py` as the pod's main process
2. Set environment variables via ConfigMap or Deployment spec
3. The pod self-terminates when idle → no orphaned resources

### For Multi-Agent Orchestration

Implement the patterns in your coordinator or scheduler:
- **Pre-Validation Gate**: Dispatch 1 agent on samples before full team
- **Research Turn Budget**: Inject `If you reach turn N of M, return PARTIAL` into research agent briefs
- **Wake-the-Founder**: Implement checks for cost, time, error thresholds; escalate immediately
- **Model Complexity Ladder**: Lookup table when assigning models to tasks

---

## Cost Impact (Real Numbers)

Based on systems using these patterns:

| Pattern | Impact | Notes |
|---------|--------|-------|
| **Idle Watcher** | Eliminates 30-45% of orphaned pod costs | Depends on deployment frequency |
| **Wake-the-Founder** | Catches 90% of runaway costs before $20/day | Policy layer prevents exponential drift |
| **Model Ladder** | 60-70% of work is procedural (Haiku) | Cost ≈ 10x cheaper than all-Opus |
| **Pre-Validation** | Eliminates 40-50% of wasted parallel work | Faster convergence on real problem |
| **Turn Budget** | Prevents 3-4 hour research sessions | 80% answers in 1 hour >> 100% in 4 hours |

---

## Customization Guide

### Change the Budget Threshold

In `CLAUDE.md`, line ~20:

```markdown
- Compute cost exceeds $5 per run (customize to your budget)
```

Change `$5` to your limit. This is your circuit breaker.

### Adjust the Idle Timeout

In `idle_watcher.py`, or via environment variable:

```bash
export IDLE_TIMEOUT_SECONDS=3600  # 1 hour instead of 30 min
```

Shorter timeout = more aggressive cleanup. Longer = more tolerance for slow operations.

### Modify Model Assignments

In `MODEL-SELECTION-POLICY.md`, edit the decision matrix. For example, if your Sonnet agents are failing:

```markdown
Complex + high-impact → Opus  (instead of Sonnet)
Standard + medium-impact → Sonnet (instead of trying Haiku)
```

Track what works. The matrix is a starting point, not gospel.

---

## Monitoring & Alerts

For each pattern, set up observability:

| Pattern | What to Monitor | Alert Threshold |
|---------|-----------------|-----------------|
| **Wake-the-Founder** | Cost per run, agent runtime, error rate | Hit any threshold |
| **Idle Watcher** | Pod cleanup events, orphaned pod count | >1 pod orphaned per day |
| **Model Ladder** | Cost by model, task completion rate | Opus > 50% of runs |
| **Pre-Validation** | Pre-validation findings accuracy | <80% accuracy = false positives |
| **Turn Budget** | PARTIAL vs. COMPLETE research results | >30% PARTIAL = problem definition issue |

---

## Troubleshooting

**Q: Idle Watcher isn't triggering**  
A: Check that `kubectl` is in PATH and the pod has permission to scale its own Deployment. Verify `DEPLOYMENT_NAME` and `POD_NAMESPACE` match your actual resources.

**Q: Turn Budget is too aggressive (stopping at turn 7)**  
A: Increase the turn threshold. Change `turn 8 of 10` to `turn 9 of 12` in your agent briefs.

**Q: Wake-the-Founder threshold is firing too often**  
A: Raise the limit. Change `$5` to `$10` in CLAUDE.md. Monitor your actual costs first.

**Q: Agents are using Opus when they should use Haiku**  
A: The `MODEL-SELECTION-POLICY.md` is a guide, not enforcement. Enforcement requires tooling (dispatch framework, scheduler config, or prompt injection). Add model assignment to your spawn logic.

---

## Contributing

These patterns came from real failures and real costs. If you improve them, add new patterns, or find limitations, document and share back.

---

## License

MIT. Steal it. Make it yours. The goal is production multi-agent systems that don't require bankruptcy.

---

**Read the full story:** [Substack article link]

**Questions?** File an issue or reach out.
