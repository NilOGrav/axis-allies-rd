---
tech_id: "N.6.04"
aliases:
  - "N.6.04"
tags:
  - domain/naval
  - tier/6
  - module/core
  - type/upgrade
domain_code: "N"
tier: 6
domain: "Naval"
name: "Floating Airfields"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "CARRIER"
unit_id:
  - "Aircraft carriers"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "M.5.02"
      - "M.5.05"
  - group: 2
    mode: "any one"
    alternatives:
      - "N.5.04"
      - "N.5.06"
---

# N.6.04 Floating Airfields

## Description

Aircraft Carriers can attack +1.

## Dependencies

### Requirement group 1 — any one

- [[M.5.02 Industrial Mobilization]]
- [[M.5.05 Industrial Expansion]]

### Requirement group 2 — any one

- [[N.5.04 Offensive Fleet Screening Doctrine]]
- [[N.5.06 Defensive Fleet Screening Doctrine]]
