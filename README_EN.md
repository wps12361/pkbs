# PKBS — Personal Knowledge Base System

> An AI-powered knowledge base framework. Let LLMs maintain your Wiki.

[中文](README.md) | [MIT License](LICENSE)

## What

PKBS is a methodology + rules + templates, not software. Core idea from Karpathy's LLM Wiki pattern:

> The pain of maintaining a knowledge base is clerical work. LLMs don't get bored. The wiki stays current because maintenance cost approaches zero.

Unlike RAG (search on every query), PKBS compiles once and maintains continuously.

## Components

| Component | Description |
|------|------|
| 3-layer architecture | Raw → Wiki → Schema |
| Agent team | Source Analyst → Wiki Composer → QA Agent |
| Big Idea 7-module format | Based on Bloom's taxonomy |
| Dual workflows | From-scratch + incremental updates |
| PDF pipeline | PDF → MinerU → LLM cleaning → Raw |
| Anki dual output | Wiki for humans, Anki for spaced repetition |
| Cross-book citation index | Match co-cited references |

## Getting started

1. Read `docs/01-系统概览.md`
2. Read `rules/AI执行规则.md`
3. Read `docs/03-Agent团队工作流.md`
4. Copy templates to your Obsidian vault
5. Paste rules into your project's CLAUDE.md

## References

- [Karpathy LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [Obsidian](https://obsidian.md)
