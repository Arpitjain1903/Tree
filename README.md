# Daily Reflection Tree

A deterministic, LLM-free end-of-day reflection tool for employees.  
Built for the DeepThought Fellowship Assignment.

---

## What This Is

An end-of-day reflection agent that walks an employee through a **decision tree** covering three psychological axes:

| Axis | Spectrum | Core Psychology |
|------|----------|-----------------|
| 1. Locus | Victim ↔ Victor | Rotter (1954) — Locus of Control; Dweck (2006) — Growth Mindset |
| 2. Orientation | Entitlement ↔ Contribution | Campbell et al. (2004); Organ (1988) — OCB |
| 3. Radius | Self-centric ↔ Altrocentric | Maslow (1969) — Self-Transcendence; Batson (2011) |

**No LLM at runtime.** Same answers → same path → same reflection. Every time.

---

## Repository Structure

```
/tree/
  reflection-tree.json        ← 44-node tree (Part A)
  tree-diagram.md             ← Mermaid diagram of branching structure

/agent/
  agent.py                    ← Python CLI agent (Part B)

/transcripts/
  persona-1-victor-transcript.md    ← High-agency / contribution / altrocentric path
  persona-2-victim-transcript.md    ← Low-agency / entitlement / self-centric path

write-up.md                   ← Design rationale (Part A)
README.md                     ← This file
```

---

## Running the Agent (Part B)

**Requirements:** Python 3.10+. No external dependencies.

```bash
# Basic run
python agent/agent.py

# Specify a custom tree file
python agent/agent.py tree/reflection-tree.json

# Save a transcript of your session
python agent/agent.py --record my-session.md

# Combine both
python agent/agent.py tree/reflection-tree.json --record transcript.md
```

---

## Reading the Tree (Part A)

The tree is in `tree/reflection-tree.json` — a flat array of node objects.  
You can trace any conversation path by following node IDs without running any code.

### Node Types

| Type | Employee sees | Behavior |
|------|--------------|----------|
| `start` | Greeting text | Auto-advances |
| `question` | Question + fixed options (3–5) | Waits for selection |
| `decision` | Nothing | Evaluates `routes[]`, jumps to target — invisible to employee |
| `reflection` | Reframe/insight based on path taken | Employee reads, presses Enter |
| `bridge` | Short transition statement | Auto-advances |
| `summary` | End-of-session synthesis (built dynamically from signals) | Employee reads, presses Enter |
| `end` | Closing line | Session ends |

### Node Schema

```json
{
  "id": "A1_Q3_INTERNAL",
  "parentId": null,
  "type": "question",
  "text": "Think of the one moment today...",
  "options": ["Made a call others were avoiding", "..."],
  "routes": [],
  "target": "A1_R_STRONG",
  "signal": "axis1:internal"
}
```

- **`target`**: Explicit next node (used by reflections + bridges that jump across subtrees).  
- **`routes`**: Array of routing rules for `decision` nodes. Each route has a `condition` (node + answer_in) and a `target`.  
- **`signal`**: Written as `axis:value`. The agent tallies these; the summary reads the dominant value per axis.  
- **`{NODE_ID.answer}`** in `text`: Interpolated at runtime with the stored answer for that node.

### Tracing a Path

To trace the "Stormy + blaming others + reaction mode" path manually:

```
START → A1_Q1 → A1_D1 (answer=Stormy → A1_Q2_NEG)
→ A1_Q2_NEG → A1_D2_NEG (answer=others → A1_Q3_EXTERNAL)
→ A1_Q3_EXTERNAL → A1_D3_EXT (answer=reaction mode → A1_R_EXTERNAL)
→ A1_R_EXTERNAL → BRIDGE_1_2 → ...
```

Every branch is auditable without executing any code.

---

## Tree Statistics

| Metric | Count |
|--------|-------|
| Total nodes | 44 |
| Question nodes | 14 |
| Decision nodes | 11 |
| Reflection nodes | 9 |
| Bridge nodes | 2 |
| Summary + End | 2 |
| Axes covered | 3 (in sequence) |
| Possible paths | ~24 distinct conversation paths |
| Options per question | 4 (consistent throughout) |

---

## Design Philosophy

The tree is a **wise colleague at 7pm, not a therapist or motivational poster**.

- No option is labeled "wrong"  
- Someone on the external/entitled/self-centric path still gets a non-shaming reflection  
- The axes flow as one conversation, not three independent quizzes  
- Interpolation makes the reflection feel personal without requiring an LLM  

See `write-up.md` for the full design rationale.
