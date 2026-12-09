---
tech_id: "M.1.01"
aliases:
  - "M.1.01"
tags:
  - domain/manufacturing
  - tier/1
  - module/core
  - type/base
domain_code: "M"
tier: 1
domain: "Manufacturing"
name: "Seaplane base"
type: "Base"
module: "CORE"
category: ""
path:
  - "PRODUCTION"
unit_id:
  - "Seaplane base"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Manufacturing tier 1 (applies to every member)"
---

# M.1.01 Seaplane base

## Description

You are now able to build a Seaplane base: an air base and naval base at the same time and has both capabilities. Cost = 20 IPC.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Manufacturing tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
