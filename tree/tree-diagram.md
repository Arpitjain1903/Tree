# Tree Diagram — Daily Reflection Tree

```mermaid
flowchart TD
    START([START\nGreeting]) --> A1_Q1

    subgraph AXIS1["AXIS 1 — Locus: Victim ↔ Victor"]
        A1_Q1[Q: Weather report for today?] --> A1_D1{Route}
        A1_D1 -->|Sunny / Variable| A1_Q2_POS[Q: When something worked,\nwhat made it work?]
        A1_D1 -->|Overcast / Stormy| A1_Q2_NEG[Q: When things got hard,\nwhere did attention go?]

        A1_Q2_POS --> A1_D2_POS{Route}
        A1_D2_POS -->|Prepared / Adapted| A1_Q3_INTERNAL
        A1_D2_POS -->|Team / Lucky| A1_Q3_SOFT

        A1_Q2_NEG --> A1_D2_NEG{Route}
        A1_D2_NEG -->|Still acted / Survived| A1_Q3_INTERNAL
        A1_D2_NEG -->|Others / Unfair| A1_Q3_EXTERNAL

        A1_Q3_INTERNAL[Q: The one moment where\nyou had most influence?] -->|signal: axis1:internal| A1_R_STRONG
        A1_Q3_SOFT[Q: Strip away team/luck —\nwhat did YOU bring?] --> A1_D3_SOFT{Route}
        A1_D3_SOFT --> A1_R_MILD
        A1_Q3_EXTERNAL[Q: Even on a bad day —\ncan you find your moment of choice?] --> A1_D3_EXT{Route}
        A1_D3_EXT -->|Found it / Maybe| A1_R_MILD
        A1_D3_EXT -->|Mostly reacting| A1_R_EXTERNAL

        A1_R_STRONG([R: You stayed at the helm...\nsignal: axis1:internal])
        A1_R_MILD([R: You saw your hand in things...\nsignal: axis1:mixed])
        A1_R_EXTERNAL([R: Some days the current is strong...\nsignal: axis1:external])
    end

    A1_R_STRONG --> BRIDGE_1_2
    A1_R_MILD --> BRIDGE_1_2
    A1_R_EXTERNAL --> BRIDGE_1_2
    BRIDGE_1_2[/" · · · Now: what did you give? "/]

    subgraph AXIS2["AXIS 2 — Orientation: Entitlement ↔ Contribution"]
        A2_Q1[Q: One person today —\nwhat did you bring to that exchange?] --> A2_D1{Route}
        A2_D1 -->|Helped / Traded| A2_Q2_CONTRIB
        A2_D1 -->|Looking for something / Motions| A2_Q2_ENTITLE

        A2_Q2_CONTRIB[Q: Did you want\nrecognition for what you gave?] --> A2_D2_CONTRIB{Route}
        A2_D2_CONTRIB -->|Didn't need it / Don't track| A2_Q3_CONTRIB
        A2_D2_CONTRIB -->|Hoped / Felt stung| A2_Q3_BLEND

        A2_Q2_ENTITLE[Q: Recognition received vs\nwhat you expected?] --> A2_D2_ENTITLE{Route}
        A2_D2_ENTITLE -->|About right / Didn't track| A2_Q3_BLEND
        A2_D2_ENTITLE -->|Less than deserved / More| A2_Q3_ENTITLE

        A2_Q3_CONTRIB[Q: What actually drove\nyou to help without expecting?] -->|signal: axis2:contribution| A2_R_CONTRIB
        A2_Q3_BLEND[Q: More energy on giving\nor getting today?] --> A2_D3_BLEND{Route}
        A2_D3_BLEND -->|Giving| A2_R_CONTRIB
        A2_D3_BLEND -->|Getting / Equal / Survival| A2_R_BLEND
        A2_Q3_ENTITLE[Q: What did you do with\nthe recognition gap?] --> A2_D3_ENTITLE{Route}
        A2_D3_ENTITLE -->|Processed / Influenced| A2_R_BLEND
        A2_D3_ENTITLE -->|Worked harder / Let it sit| A2_R_ENTITLE

        A2_R_CONTRIB([R: You leaned toward giving...\nsignal: axis2:contribution])
        A2_R_BLEND([R: Today was a mix...\nsignal: axis2:blend])
        A2_R_ENTITLE([R: Honest to track the gap...\nsignal: axis2:entitlement])
    end

    BRIDGE_1_2 --> A2_Q1
    A2_R_CONTRIB --> BRIDGE_2_3
    A2_R_BLEND --> BRIDGE_2_3
    A2_R_ENTITLE --> BRIDGE_2_3
    BRIDGE_2_3[/" · · · Last lens: how far did your concern reach? "/]

    subgraph AXIS3["AXIS 3 — Radius: Self-Centric ↔ Altrocentric"]
        A3_Q1[Q: In today's hardest moment —\nwho were you most aware of?] --> A3_D1{Route}
        A3_D1 -->|Just myself| A3_Q2_NARROW
        A3_D1 -->|Team / Colleague / Bigger picture| A3_Q2_WIDE

        A3_Q2_NARROW[Q: Was there anyone else\nyou actually noticed, even briefly?] --> A3_D2_NARROW{Route}
        A3_D2_NARROW -->|Noticed / Sort of| A3_R_EMERGING
        A3_D2_NARROW -->|Too stretched / No bandwidth| A3_R_SELF

        A3_Q2_WIDE[Q: When you noticed them —\nwhat did you do with that awareness?] --> A3_D2_WIDE{Route}
        A3_D2_WIDE -->|Acted| A3_R_ALTRO
        A3_D2_WIDE -->|Held it / Note / Nothing| A3_R_EMERGING

        A3_R_ALTRO([R: You saw someone and moved...\nsignal: axis3:altrocentric])
        A3_R_EMERGING([R: You noticed — that's the first step...\nsignal: axis3:emerging])
        A3_R_SELF([R: Today was self-focused — maybe it needed to be...\nsignal: axis3:selfcentric])
    end

    BRIDGE_2_3 --> A3_Q1
    A3_R_ALTRO --> SUMMARY
    A3_R_EMERGING --> SUMMARY
    A3_R_SELF --> SUMMARY

    SUMMARY[["SUMMARY\nDynamic synthesis built from\naxis1/2/3 dominant signals"]]
    SUMMARY --> END([END\nSee you tomorrow.])
```

## Path Count

The tree has approximately **24 distinct conversation paths** — each producing a unique combination of reflections and a unique summary text. Below are the most divergent paths:

| Axis 1 | Axis 2 | Axis 3 | Reflection Combination |
|--------|--------|--------|----------------------|
| R_STRONG | R_CONTRIB | R_ALTRO | Victor / Contributor / Altrocentric (Persona 1) |
| R_EXTERNAL | R_ENTITLE | R_SELF | Victim / Entitled / Self-centric (Persona 2) |
| R_MILD | R_BLEND | R_EMERGING | Mixed throughout — the most common real-world path |
| R_STRONG | R_ENTITLE | R_ALTRO | High agency + entitlement + wide concern (interesting tension) |
