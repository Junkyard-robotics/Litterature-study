# Agent benchmarks and skills

How good agents are at engineering, and what tools add.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[CADEngBench](https://arxiv.org/abs/2608.09296)**<br>CADEngBench: It Looks Like CAD, but Does It Work? Evaluating Parametric Design, Assembly Reasoning, and Physics Simulation. Singh et al., arXiv | 2026 | Checks whether generated CAD behaves as an engineering model: parameters, manufacturability, joints and matched finite-element results. | Abstract |  |
| **[Mechanical Engineering Skills](https://arxiv.org/abs/2611.05758)**<br>Mechanical Engineering Skills: An Open Library of Agent Skills for Design, Analysis and Manufacturing. Chandrasekhar et al., arXiv | 2026 | Open library of 33 agent skills for design, analysis and manufacturing, with tools doing the calculations. | Abstract | [repo](https://github.com/BaratiLab/mechanical-engineering-skills) |
| **[SWE-Skills-Bench](https://arxiv.org/abs/2603.15401)**<br>SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?. Han et al., arXiv | 2026 | A benchmark that pairs 98 public software-engineering agent skills with pinned GitHub repositories and executable verifiers, then runs each task with and without the skill under four agent-model setups. It finds the average benefit is negligible, with a handful of skills helping (up to +17.7 points) and a couple hurting (down to -17.0 points).<br>**Result:** Across 98 public SWE skills and 3,920 paired runs (4 agent-model configurations, 10 requirements per skill), adding a skill moved the pooled mean pass ratio only from 76.59% to 76.93% (+0.34 points), and 92 of 98 skills were classed Ineffective (4 Golden, 2 Harmful).<br>**Limits:** Requirements are synthesized from each skill's own claims rather than drawn from real request distributions, each evaluation was run once, and with ten requirements per skill 'Ineffective' means no effect detected, not zero effect. | In full | [repo](https://github.com/ControllableModel/SWE-Skills-Bench) |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[LLMs in Manufacturing and Mechanical Engineering: Review](https://doi.org/10.1007/s10845-026-02927-y)**<br>Large language models in intelligent manufacturing and mechanical engineering: a review of robotics, fault diagnosis, design, and engineering knowledge workflows. Sorour and Sahbel, Journal of Intelligent Manufacturing | 2026 | Review of 78 studies; results are most credible when models use structured knowledge, tools and validation. | Notes |  |
| **[LLMs in Mechanical Design: Review](https://doi.org/10.1016/j.aei.2026.104807)**<br>Large language models in mechanical design of mechatronic systems: A review. Zeman et al., Advanced Engineering Informatics | 2026 | Systematic review of 58 studies; describes a fragmented field. | Notes |  |
| **[MechBench (parallel mechanisms)](https://arxiv.org/abs/2611.15342)**<br>MechBench: A Domain-Specific LLM Benchmark for Parallel Mechanisms. Xia et al., arXiv | 2026 | 2,541 questions on parallel mechanisms, covering knowledge, analysis and design. | Abstract |  |
| **[MechReason](https://arxiv.org/abs/2609.16012)**<br>MechReason: Benchmarking Multi-Image Multi-Hop Reasoning in Mechanical Engineering. Wang et al., arXiv | 2026 | 12,000 multi-step questions built from real mechanical engineering papers with several figures. | Abstract |  |
| **[MechVQA](https://arxiv.org/abs/2605.30794)**<br>MechVQA: Benchmarking and Enhancing Multimodal LLMs on Comprehensive Mechanical Drawing Understanding. Kou et al., arXiv; ICML 2026 | 2026 | 21,000 questions about 3,300 mechanical drawings. | Abstract |  |
| **[EngDesign](https://arxiv.org/abs/2509.16204)**<br>Toward Engineering AGI: Benchmarking the Engineering Design Capabilities of LLMs. Guo et al., arXiv; NeurIPS 2025 | 2025 | Engineering design tasks over nine domains, graded by simulation. | Abstract |  |
| **[FEABench](https://arxiv.org/abs/2504.06260)**<br>FEABench: Evaluating Language Models on Multiphysics Reasoning Ability. Mudur et al., arXiv; NeurIPS 2024 workshop | 2025 | Tests agents that drive finite-element software through its interface. | Abstract |  |
| **[DesignQA](https://arxiv.org/abs/2404.07917)**<br>DesignQA: A Multimodal Benchmark for Evaluating Large Language Models' Understanding of Engineering Documentation. Doris et al., arXiv | 2024 | Tests whether models can apply a real rulebook to designs; they struggle to find the right rule. | Abstract | [repo](https://github.com/anniedoris/design_qa) |

[Back to the index](../README.md)
