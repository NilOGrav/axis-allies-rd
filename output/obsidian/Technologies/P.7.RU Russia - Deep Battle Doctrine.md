---
tech_id: "P.7.RU"
aliases:
  - "P.7.RU"
tags:
  - domain/programs
  - tier/7
  - module/core
  - type/upgrade
domain_code: "P"
tier: 7
domain: "Programs"
name: "Russia: Deep Battle Doctrine"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "INFANTRY"
unit_id:
  - "Mechanized Infantry"
  - "Infantry"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "I.5.04"
  - group: 2
    mode: "any one"
    alternatives:
      - "L.6.06"
      - "L.6.04"
---

# P.7.RU Russia - Deep Battle Doctrine

## Description

(Mechanized) Infantry may move +1 and may move after combat if territory captured.

## Dependencies

### Requirement group 1 — required

- [[I.5.04 Mustering locals]]

### Requirement group 2 — any one

- [[L.6.06 Commandos]]
- [[L.6.04 Mobile Mechanized infantry]]
