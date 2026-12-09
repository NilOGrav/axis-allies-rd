---
tech_id: "I.1.04"
aliases:
  - "I.1.04"
tags:
  - domain/intelligence
  - tier/1
  - module/core
  - type/bonus
domain_code: "I"
tier: 1
domain: "Intelligence"
name: "Propaganda Campaign"
type: "Bonus"
module: "CORE"
category: ""
path:
  - "INTEL"
  - "INFANTRY"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Intelligence tier 1 (applies to every member)"
---

# I.1.04 Propaganda Campaign

## Description

At the beginning of the turn place influence marker in neutral territory (for 4 IPC or move 1 land unit in this territory during combat movement and dissolve unit), then move alignment from neutral to your side at the end of the turn only if you have the most influence markers (enemy aligned => strict neutral => allied aligned) This will not turn Mongolian Neutrals in Russian army troops.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Intelligence tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
