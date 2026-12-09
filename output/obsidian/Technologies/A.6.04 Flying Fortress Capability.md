---
tech_id: "A.6.04"
aliases:
  - "A.6.04"
tags:
  - domain/air
  - tier/6
  - module/nuclear
  - type/upgrade
domain_code: "A"
tier: 6
domain: "Air"
name: "Flying Fortress Capability"
type: "Upgrade"
module: "NUCLEAR"
category: ""
path:
  - "NUCLEAR"
unit_id:
  - "Flying Fortress"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "E.4.05"
  - group: 2
    mode: "required"
    alternatives:
      - "A.5.03"
  - group: 3
    mode: "required"
    alternatives:
      - "E.5.03"
---

# A.6.04 Flying Fortress Capability

## Description

Flying Fortress can now has Atomic Delivery.

## Dependencies

### Requirement group 1 — required

- [[E.4.05 Heavy Armor Production]]

### Requirement group 2 — required

- [[A.5.03 Heavy Bomber Design]]

### Requirement group 3 — required

- [[E.5.03 Strategic Payload Integration]]
