---
tech_id: "A.1.03"
aliases:
  - "A.1.03"
tags:
  - domain/air
  - tier/1
  - module/core
  - type/unit
domain_code: "A"
tier: 1
domain: "Air"
name: "Zeppelin development"
type: "Unit"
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
      - "R.0.01"
    via: "dependency of the whole cluster Air tier 1 (applies to every member)"
---

# A.1.03 Zeppelin development

## Description

You can now produce Airships (counts as a bomber), which can perform Tactical Bombing and are ignored by target’s AAA.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Air tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
