---
tech_id: "M.4.01"
aliases:
  - "M.4.01"
tags:
  - domain/manufacturing
  - tier/4
  - module/core
  - type/upgrade
domain_code: "M"
tier: 4
domain: "Manufacturing"
name: "Strategic Rail Network"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "RAIL"
unit_id:
  - "Rails"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "M.3.01"
  - group: 2
    mode: "required"
    alternatives:
      - "M.2.02"
---

# M.4.01 Strategic Rail Network

## Description

Land Units moving in interconnected rail territories get a + 2 move bonus.

## Dependencies

### Requirement group 1 — required

- [[M.3.01 Industrial & Logistics Bureau]]

### Requirement group 2 — required

- [[M.2.02 Rail Coordination]]
