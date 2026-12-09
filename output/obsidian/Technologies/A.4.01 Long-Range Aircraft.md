---
tech_id: "A.4.01"
aliases:
  - "A.4.01"
tags:
  - domain/air
  - tier/4
  - module/core
  - type/upgrade
domain_code: "A"
tier: 4
domain: "Air"
name: "Long-Range Aircraft"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "SBOMBER"
  - "TBOMBER"
  - "AIRSHIP"
unit_id:
  - "Aircraft"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "A.2.01"
  - group: 2
    mode: "required"
    alternatives:
      - "A.2.03"
  - group: 3
    mode: "required"
    alternatives:
      - "A.3.01"
    via: "dependency of the whole cluster Air tier 4 (applies to every member)"
---

# A.4.01 Long-Range Aircraft

## Description

All air units gain +1 movement.

## Dependencies

### Requirement group 1 — required

- [[A.2.01 Defensive Turrets]]

### Requirement group 2 — required

- [[A.2.03 Bombing Calibration]]

### Requirement group 3 — required

*dependency of the whole cluster Air tier 4 (applies to every member)*

- [[A.3.01 Aviation Research Centre]]
