---
tech_id: "P.7.UK"
aliases:
  - "P.7.UK"
tags:
  - domain/programs
  - tier/7
  - module/core
  - type/unit
domain_code: "P"
tier: 7
domain: "Programs"
name: "UK: Global Intelligence Network"
type: "Unit"
module: "CORE"
category: ""
path:
  - "INTEL"
unit_id:
  - "Spy"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "I.6.01"
      - "I.6.02"
      - "I.6.03"
      - "I.6.04"
  - group: 2
    mode: "required"
    alternatives:
      - "M.5.04"
---

# P.7.UK UK - Global Intelligence Network

## Description

Spy spawns in capital (A0/D0/M2/C8) and is able to sabotage facilities, steal or cancel tech (while in enemy capital) or cancel one battle this round from the power it is currently residing (play as interrupt in enemy’s combat phase, while not having performed one of your earlier options this round.

## Dependencies

### Requirement group 1 — any one

- [[I.6.01 Counter sabotage]]
- [[I.6.02 Espionage]]
- [[I.6.03 Sabotage]]
- [[I.6.04 Reduced Bombing effect]]

### Requirement group 2 — required

- [[M.5.04 Mobile factories]]
