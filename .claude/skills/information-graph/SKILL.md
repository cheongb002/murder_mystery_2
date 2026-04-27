---
name: information-graph
description: Use when visualizing or auditing the relationships between characters, clues, plot threads, revelation paths, or threshold dependencies in the murder mystery game. Triggers on tasks like "graph the clue web", "show how the family secret gets revealed", "diagram the threshold dependencies", "map who knows what", or any request for a visual or structured representation of the information architecture.
---

# Information Graphs

Generate visual or structured representations of the game's information architecture. Pick the form that fits what's being mapped. Default to **Mermaid diagrams** — they render directly in markdown viewers and stay diff-friendly in git.

## Pick the right diagram type

### Revelation path (flowchart)

For mapping how a conclusion is reached. Nodes are clues, evidence, or character disclosures; edges are "X enables Y."

```mermaid
flowchart TD
    UV[UV residue surfaces] --> Thief[Thief threshold triggers]
    UV --> Chemist[Chemist self-preservation]
    Thief --> Inst[Instigator commission revealed]
    Chemist --> PrevMurder[Previous murder surfaces]
    Inst --> Office[Office break-in revealed]
    PrevMurder --> Protector[Protector identified]
```

Use when the question is "how do players get from A to B?"

### Knowledge matrix (markdown table)

For mapping who holds what. One row per fact, columns for the independent paths.

| Fact | Path 1 | Path 2 | Path 3 | Redundancy |
|---|---|---|---|---|
| Falsified death record | Researcher's paper | Reporter's whistleblower file | Partner's threshold disclosure | Strong |
| Ashford photograph match | Claimant's family photo | East corridor frame | Reporter's archive | Strong |
| Centrepiece is replica | Fraudster's authentication | Thief's threshold | Staff incident log | Adequate |

Use when auditing three-clue rule compliance.

### Threshold dependency graph

For showing which thresholds depend on which surfacing events. Useful for confirming every threshold is reachable.

```mermaid
graph LR
    UV([UV evidence surfaces]) --> ThiefT[Thief threshold]
    UV --> ChemT[Chemist threshold]
    ThiefT --> InstT[Instigator threshold]
    ChemT --> ProtConfront[Protector confrontation]
    FraudCrack([Fraudster threshold]) --> ProtConfront
    HeirFrag([Heir fragment resolution]) --> PartnerT[Partner threshold]
```

Rounded nodes = surfacing events; rectangles = character thresholds.

### Thread interaction map

For checking that every character touches at least one of the four threads meaningfully — and for spotting characters who carry too much load on a single thread.

```mermaid
graph TB
    subgraph Family
        Claimant
        Heir
        Partner
        Latecomer
    end
    subgraph Killer
        Protector
        Chemist
    end
    subgraph Institutional
        Fraudster
        Researcher
    end
    subgraph Board
        Instigator
        Steward
        Witness
        Thief
        Anchor
    end
    Researcher -.-> Family
    Protector -.-> Family
    Chemist -.-> Killer
    Witness -.-> Family
```

Solid grouping = primary thread; dotted edges = secondary thread bridges.

## Verification uses (when asked to "audit" rather than "draw")

Apply these systematically:

1. **Three-clue verification** — for each load-bearing conclusion, list the three independent paths. If fewer than three, flag with severity.
2. **Threshold reachability** — trace each character's threshold backward. What surfacing event triggers it? If the chain doesn't terminate at something a player can do (investigate a location, draw a card, observe a behavior), flag.
3. **Bottleneck check** — identify any single card or character whose absence breaks more than one revelation. Fragile load-bearing pieces.
4. **Thread balance** — count each character's contributions across the four threads. Characters carrying only one thread are fine; characters carrying zero are a redesign signal.
5. **Cycle check** — if A's threshold needs B's disclosure and B's threshold needs A's disclosure, the chain may deadlock. Flag.

## Output style

- Lead with the diagram or table. The artifact is the point.
- Follow with 2–4 sentences of explanation — what's load-bearing, what surprised you, what to flag.
- Don't pad with context the user already has.
- If a graph exceeds ~15 nodes, split into focused subgraphs (one per thread, one per major conclusion). Bigger isn't clearer.
- Use consistent shape conventions across diagrams in the same response: rectangles for evidence/cards, rounded rectangles for character disclosures, diamonds for thresholds, hexagons for surfacing events.

## When Mermaid isn't enough

For genuinely large or non-hierarchical graphs (e.g., the full 16-character interaction web), a Mermaid render gets dense. In those cases, prefer a markdown table or a structured outline over a visual that's hard to read. The goal is comprehension, not impressive-looking diagrams.
