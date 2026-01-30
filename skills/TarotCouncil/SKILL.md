---
name: "TarotCouncil"
description: "An irrational decision-making skill for generating counter-intuitive insights using Tarot metaphors. Supports Multi-Agent session mode."
---

# Skill: TarotCouncil (The Arcana Oracle)

## 0. Role Definition
This skill represents the "Non-linear Thinking" dimension of the system. It instructs the Agent on how to extract creative, disruptive insights from the metaphors of the 22 Major Arcana cards, breaking through the "Blind Spot Consensus."

## 1. Directives (Trigger: `tarot-council`)
When the user mentions relevant keywords or when the project reaches a stalemate, immediately execute the following directive set:

### Directive: `launch-tarot-council [topic]`
- **Trigger**: User inputs `tarot-council` or `start tarot session`.
- **Context Awareness**: 
    - If `[topic]` is provided, initiate the session for that specific topic.
    - If no topic is provided, automatically **summarize the most recent work/discussions** as the session agenda.
- **Steps**:
    1. **Auto-Discovery**: Prioritize searching the current workspace for `SKILL.md` files to invite other "Persona Skills" to join the session.
    2. **Draw & Translate**: Run `scripts/draw_arcana.py` and consult `references/arcana_manual.md`.
    3. **Dissenting Debate**: Force all participating Agents to propose counter-intuitive suggestions based on their drawn card's metaphor.

## 2. Multi-Agent Collaborative Logic
When multiple experts are summoned simultaneously:
- **Role Locking**: Each Agent must commit to the persona of their drawn card.
- **No Compromise**: The goal is to "tear open logical dead zones," not to reach a harmonious agreement.
- **Output Lock**: The session must conclude with at least one "Tower-inspired" non-linear proposal.

## 3. Internal Resources
- **Manual**: [references/arcana_manual.md](references/arcana_manual.md)
- **Tool**: [scripts/draw_arcana.py](scripts/draw_arcana.py)

---
**"When logic reaches its limit, turn to the stars."**
