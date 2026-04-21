# Write-Up: Design Rationale for the Daily Reflection Tree

## Why These Questions

Every question in this tree had to clear one bar: **would a tired person at 7pm actually pause on it?** Generic reflection prompts ("Did you give your best today?") slide off the mind without leaving a mark. The goal was specificity sharp enough to create friction — not discomfort, but the brief resistance that signals you've touched something real.

**The weather opener** (A1_Q1) works because it's low-stakes and imaginistic. It doesn't ask "how do you feel?" — a question that invites performance. It asks for a metaphor, which recruits a different kind of honesty. People will pick "Overcast" when they'd never say "bad."

**The "strip away the team/luck" follow-up** (A1_Q3_SOFT) was designed specifically for people who deflect upward — who attribute successes to others as a form of false modesty. Dweck's research on fixed vs. growth mindset shows this is often a protective move, not genuine humility. The question names the deflection without calling it out.

**The credit question in Axis 2** (A2_Q2_CONTRIB) is the most psychologically loaded question in the tree. Campbell et al.'s work on psychological entitlement shows that entitlement is largely invisible to the person holding it — it presents as fairness, not greed. Asking "did you *want* recognition for what you gave?" makes the need visible without attaching shame to it. The word "want" is doing heavy lifting there: it acknowledges desire is natural before asking you to look at it.

**The radius opener** (A3_Q1) deliberately offers "Mostly just myself" as a valid, first option — not hidden, not last. The assignment warned against moralizing, and this was the most moralizing axis in the source material. Maslow's self-transcendence can easily become a guilt-delivery mechanism. By putting the "narrow" option first and making the question about *awareness* rather than *virtue*, the tree lets people be honest without feeling they've failed.

---

## Branching Design — Trade-offs

The tree has three layers of branching within each axis: a **mood-setter question** that routes to a positive or negative second question, a **diagnostic second question** that routes to either an internal or external third question, and then a **depth question** that determines which of two or three possible reflections the person receives.

This creates **6–8 possible paths through each axis**, with the axes sharing certain third-question nodes (e.g., `A1_Q3_INTERNAL` is reachable from both the positive and negative second questions). This was a deliberate compression: the tree needed to be large enough to feel personal, but not so branchy that I couldn't audit every path.

**The main trade-off** I made was collapsing some branches into a single shared reflection when the distinction was small. For example, A1_Q3_SOFT (the "what did you bring?" question for credit-deflectors) routes to `A1_R_MILD` regardless of the answer. The reflection is gentle enough to fit either "I made a good call" or "I'm not sure I stood out." The alternative — writing a separate reflection for each answer to each question — produces 16+ reflection nodes per axis and becomes unreadable as data and as a conversation.

**Decision nodes are invisible to the employee by design.** The routing logic is in the data, not the conversation. The employee sees a continuous dialogue. This is structurally honest about how the tree works while maintaining the feeling of a natural conversation.

---

## Psychological Sources and How They Shaped the Design

**Rotter (1954) on Locus of Control:** The internal/external distinction is the scaffolding for Axis 1, but I resisted making it a clean binary. Real people don't have a stable locus — it shifts by context and by day. The questions probe for *today's* locus, not a permanent trait. This means the signals tally each session independently and don't carry forward.

**Dweck (2006) on Growth Mindset:** Influenced the language of the Axis 1 questions more than the structure. "Changed my approach when the first one wasn't working" is a growth-mindset behavior. The questions offer both fixed and growth options without labeling them, because labeled options kill honest self-report.

**Campbell et al. (2004) on Psychological Entitlement:** The key insight was that entitlement correlates with *tracking* — keeping mental score of what you deserve vs. what you receive. The Axis 2 questions are designed to surface this tracking behavior, not the entitlement directly. Once you can see yourself keeping score, the question becomes whether to keep playing that game.

**Organ (1988) on Organizational Citizenship Behavior:** Informed what "contribution" looks like concretely — not grandiose sacrifice, but discretionary effort. The options in A2_Q1 ("helped them with something, asked for nothing back") mirror OCB's definition without using the academic language.

**Maslow (1969) on Self-Transcendence:** The most philosophically rich axis, and the hardest to operationalize. Maslow's insight was that self-transcendence is the *natural next step* after self-actualization — not a moral injunction but a developmental stage. The tree doesn't tell people to transcend; it helps them notice whether they already did, even slightly.

---

## What I'd Improve With More Time

1. **Cross-axis interpolation.** The tree currently interpolates answers from within the same axis session. A richer version would carry signals forward: if Axis 1 surfaced strong external locus, Axis 2's questions could reference that ("You mentioned feeling like the day was happening *to* you — in your interactions, did that pull carry over?"). This makes the three axes feel like one conversation, not three adjacent ones.

2. **Streaks and history.** A daily reflection tool becomes powerful when it can compare today to yesterday. The current tree is stateless across sessions. Adding a lightweight log (even a flat JSON file per user) would enable: "You've said 'Stormy' three days in a row — what's different about this week?" That's still deterministic — just pattern-matching against prior records, not generating text.

3. **A fourth question per axis.** The current tree uses three questions per axis path. A fourth question specifically probing *behavior* (not just awareness) would tighten the signal quality. The third question currently often ends on self-report ("was it a real choice?"). A fourth could ask: "What did you do next?" — behavior is harder to retroactively revise than feeling.

4. **Calibration testing.** The options per question need A/B testing against real employees. I tested them against LLM personas (as suggested in the brief) and one set of actual humans, but the real validity check is whether the options feel exhaustive and mutually exclusive to a diverse sample. The "Variable — good patches, rough patches" weather option may be too much of a safe-middle-ground escape hatch.
