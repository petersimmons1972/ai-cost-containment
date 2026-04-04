# Model Selection Policy

**Purpose:** Optimize cost and quality by matching model capability to task complexity.  
**Effective:** 2026-02-09

---

## Selection Matrix

### Haiku (Fast, Cost-Effective)

**Use for straightforward, procedural tasks:**
- Web fetching and text extraction
- File operations (read, write, copy)
- Validation against checklists/rubrics
- Simple scoring (pass/fail, numeric rubrics)
- Routine quality gates with clear criteria

**Characteristics:**
- Clear success criteria
- Repeatable process
- Minimal creative judgment
- Straightforward execution

---

### Sonnet (Balanced, Standard)

**Use for standard complexity work:**
- Content creation with guidelines
- Coordination and project management
- Moderate analytical work
- Synthesis of multiple sources
- Standard writing tasks

**Characteristics:**
- Requires judgment but not deep analysis
- Creative work with clear constraints
- Multi-step reasoning
- Synthesis without intensive analysis

---

### Opus (Maximum Capability)

**Use for complex analytical or creative work:**
- Deep pattern analysis (measuring 100+ samples)
- Complex guideline synthesis
- Original research requiring insight
- High-stakes creative work requiring authenticity
- Multi-layer systematic analysis

**Characteristics:**
- Deep analytical thinking required
- Original insights needed
- Multi-layer complexity
- High precision requirements
- Foundation work others depend on

---

## Decision Process

When assigning models to agents, assess two dimensions:

**1. Task Complexity**
- How many steps/layers?
- Is creativity/insight required?
- How much judgment is needed?

**2. Downstream Impact**
- Do others depend on this output?
- Is this foundation work or execution?
- What is the cost of errors?

**3. Model Assignment**
- Simple + low-impact → Haiku
- Standard + medium-impact → Sonnet
- Complex + high-impact → Opus

---

## Cost vs. Quality Tradeoffs

| Model | Pros | Cons | Use When |
|---|---|---|---|
| **Haiku** | Fast, cheap, sufficient for procedural work | May miss nuance in complex tasks | Speed and cost matter, task is straightforward |
| **Sonnet** | Balanced capability, handles most work well | More expensive than Haiku, less capable than Opus | Default choice for standard work |
| **Opus** | Maximum capability, best for complex analysis | Expensive, slower | Foundation work, high-stakes decisions, complex analysis |

---

## Adjustment Triggers

- **Haiku agents failing complex tasks** → Upgrade to Sonnet
- **Opus agents doing straightforward work** → Downgrade to Sonnet/Haiku
- **Cost exceeds value delivered** → Re-evaluate assignments

---

## Policy Review

**Review frequency:** After each major project
**Success metrics:**
- Task completion quality maintained
- Cost reduction vs. all-Sonnet baseline
- No quality degradation from model mismatches

---

**Last Updated:** 2026-02-09
