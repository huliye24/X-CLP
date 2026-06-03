# X-CLP v0.1 Specification

**Full name:** XuanZhen Code Life Protocol  
**中文名：** 泫榛代码生命力协议  
**Short name:** X-CLP / XCLP  
**Version:** v0.1 Draft

## 1. Purpose

X-CLP defines a protocol for evaluating whether code has long-term engineering vitality.

Its purpose is not to replace conventional linters, test frameworks, or architecture documents. Instead, it provides a higher-level engineering judgment:

> Can this code continue to evolve?

## 2. Core Distinction

X-CLP distinguishes two programming modes:

### Fast Programming / 迅捷编程

Fast programming optimizes for immediate delivery. It asks:

> Can it run today?

This is useful for experiments, scripts, demos, and prototypes.

### Strategic Programming / 战略编程

Strategic programming optimizes for long-term growth. It asks:

> Can it still evolve tomorrow?

This is required for core modules, open-source collaboration, AI-native runtime systems, and AEP-NEM engineering chains.

## 3. Code Life Formula

```text
L_code = R_speed × S_structure × M_maintainability × E_evolvability
```

Normalized:

```text
L_code = (R/100) × (S/100) × (M/100) × (E/100) × 100
```

A low score in any dimension reduces the total score sharply. This reflects the principle that code life is multiplicative, not additive.

## 4. Status Gates

| Level | Score Range | Gate |
|---|---:|---|
| Fragile | 0 <= score < 20 | REJECT |
| Script | 20 <= score < 40 | EXPERIMENTAL |
| Module | 40 <= score < 60 | HOLD |
| NEM-ready | 60 <= score < 80 | ADOPT |
| Ecosystem-ready | 80 <= score <= 100 | CORE |

## 5. Protocol Use Cases

- Reviewing AI-generated code.
- Reviewing AEP submissions.
- Deciding whether code can enter NEM.
- Deciding whether an experimental script should be refactored.
- Creating GitHub PR quality gates.
- Generating engineering life reports.

## 6. v0.1 Limitation

X-CLP v0.1 is intentionally lightweight. It combines manual scoring with basic static audit signals. Future versions may include deeper language-specific analysis.
