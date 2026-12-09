---
tech_id: "E.2.01"
aliases:
  - "E.2.01"
tags:
  - domain/energy
  - tier/2
  - module/core
  - type/upgrade
domain_code: "E"
tier: 2
domain: "Energy"
name: "Integrated Air Defense Network"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "AAA"
unit_id:
  - "AAA"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "E.1.01"
      - "E.1.03"
---

# E.2.01 Integrated Air Defense Network

## Description

AAA may reroll first miss per battle.

## Dependencies

### Requirement group 1 — any one

- [[E.1.01 Early Radar]]
- [[E.1.03 Improved AA Procedures]]
