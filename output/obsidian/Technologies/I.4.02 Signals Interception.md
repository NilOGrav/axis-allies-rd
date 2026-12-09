---
tech_id: "I.4.02"
aliases:
  - "I.4.02"
tags:
  - domain/intelligence
  - tier/4
  - module/core
  - type/bonus
domain_code: "I"
tier: 4
domain: "Intelligence"
name: "Signals Interception"
type: "Bonus"
module: "CORE"
category: ""
path:
  - "INTEL"
unit_id: []
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "I.2.01"
      - "I.2.02"
  - group: 2
    mode: "any one"
    alternatives:
      - "E.2.01"
      - "E.2.03"
  - group: 3
    mode: "required"
    alternatives:
      - "I.3.01"
    via: "dependency of the whole cluster Intelligence tier 4 (applies to every member)"
---

# I.4.02 Signals Interception

## Description

During Strategic Bombing Raids targeted at one of you own facilities for every Bomber you may throw a d6: on a 1 the Strategic Bombing Raid proceeds as normal (AAA, landing in firendly territory) but the Strategic Bomber does not drop the payload and therefore does not roll for damage.

## Dependencies

### Requirement group 1 — any one

- [[I.2.01 UK - Alan Turing]]
- [[I.2.02 Cryptographic Systems]]

### Requirement group 2 — any one

- [[E.2.01 Integrated Air Defense Network]]
- [[E.2.03 Radar Wave Theory]]

### Requirement group 3 — required

*dependency of the whole cluster Intelligence tier 4 (applies to every member)*

- [[I.3.01 Intelligence Directorate]]
