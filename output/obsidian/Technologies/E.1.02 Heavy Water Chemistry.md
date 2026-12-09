---
tech_id: "E.1.02"
aliases:
  - "E.1.02"
tags:
  - domain/energy
  - tier/1
  - module/nuclear
  - type/facility
domain_code: "E"
tier: 1
domain: "Energy"
name: "Heavy Water Chemistry"
type: "Facility"
module: "NUCLEAR"
category: ""
path:
  - "NUCLEAR"
unit_id:
  - "Heavy Water Facility"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Energy tier 1 (applies to every member)"
---

# E.1.02 Heavy Water Chemistry

## Description

You are now able to build Heavy Water Facilities, which produces 1 Heavy Water Resource per turn.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Energy tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
