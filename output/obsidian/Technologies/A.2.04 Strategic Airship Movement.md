---
tech_id: "A.2.04"
aliases:
  - "A.2.04"
tags:
  - domain/air
  - tier/2
  - module/core
  - type/upgrade
domain_code: "A"
tier: 2
domain: "Air"
name: "Strategic Airship Movement"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "AIRSHIP"
unit_id:
  - "Airship"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "A.1.03"
  - group: 2
    mode: "any one"
    alternatives:
      - "A.1.01"
      - "A.1.02"
      - "A.1.03"
      - "A.1.04"
    via: "any member of Air tier 1; dependency of the whole cluster Air tier 2 (applies to every member)"
---

# A.2.04 Strategic Airship Movement

## Description

Airships can now perform Strategic Bombing and are be ignored by target’s AAA.

## Dependencies

### Requirement group 1 — required

- [[A.1.03 Zeppelin development]]

### Requirement group 2 — any one

*any member of Air tier 1; dependency of the whole cluster Air tier 2 (applies to every member)*

- [[A.1.01 Improved Airframes]]
- [[A.1.02 Air Transport Doctrine]]
- [[A.1.03 Zeppelin development]]
- [[A.1.04 Improved scramble (ATC) – Kill Zone]]
