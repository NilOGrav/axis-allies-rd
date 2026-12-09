---
tech_id: "L.5.06"
aliases:
  - "L.5.06"
tags:
  - domain/land
  - tier/5
  - module/core
  - type/unit
domain_code: "L"
tier: 5
domain: "Land"
name: "Marines"
type: "Unit"
module: "CORE"
category: ""
path:
  - "INFANTRY"
unit_id:
  - "Marines"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.4.02"
      - "L.4.03"
---

# L.5.06 Marines

## Description

Marines on transport “arm” the transport +1 attack and +2 defense for every marine aboard add 1 hitpoint to transport. Attack is same as Infantry + 1.

## Dependencies

### Requirement group 1 — any one

- [[L.4.02 Mechanized Warfare Doctrine]]
- [[L.4.03 Advanced Artillery]]
