---
tech_id: "N.4.03"
aliases:
  - "N.4.03"
tags:
  - domain/naval
  - tier/4
  - module/core
  - type/tech
domain_code: "N"
tier: 4
domain: "Naval"
name: "Sonar"
type: "Tech"
module: "CORE"
category: ""
path:
  - "BUNKER"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "N.3.01"
    via: "dependency of the whole cluster Naval tier 4 (applies to every member)"
---

# N.4.03 Sonar

## Description

In sea zones w/ enemy naval bases, submarines loose special abilities like there is a destroyer present.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Naval tier 4 (applies to every member)*

- [[N.3.01 Naval Research Laboratory]]
