---
tech_id: "N.4.01"
aliases:
  - "N.4.01"
tags:
  - domain/naval
  - tier/4
  - module/core
  - type/upgrade
domain_code: "N"
tier: 4
domain: "Naval"
name: "Submarine Fleet Coordination"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "SUBS"
unit_id:
  - "Submarines"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "N.2.01"
  - group: 2
    mode: "required"
    alternatives:
      - "N.3.01"
    via: "dependency of the whole cluster Naval tier 4 (applies to every member)"
---

# N.4.01 Submarine Fleet Coordination

## Description

Submarines may submerge if there is only one destroyer present.

## Dependencies

### Requirement group 1 — required

- [[N.2.01 Advanced Submarine Hulls]]

### Requirement group 2 — required

*dependency of the whole cluster Naval tier 4 (applies to every member)*

- [[N.3.01 Naval Research Laboratory]]
