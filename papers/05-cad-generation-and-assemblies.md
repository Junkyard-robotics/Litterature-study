# CAD generation and assemblies

Parts, interfaces, joints and assembly order.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[ArtiCAD](https://arxiv.org/abs/2604.10992)**<br>ArtiCAD: Articulated CAD Assembly Design via Multi-Agent Code Generation. Shui et al., arXiv | 2026 | Four agents design, generate, assemble and review articulated CAD, deciding joints through explicit connectors before drawing parts. Exports URDF. | Abstract |  |
| **[AssemCAD](https://arxiv.org/abs/2607.05123)**<br>ASSEMCAD: Production-Ready CAD Assembly Generation from Natural Language. Dong et al., arXiv | 2026 | Builds a formal description of an assembly (interfaces, relations, engineering principles) before any geometry is generated. | Abstract |  |
| **[FunCADBench](https://arxiv.org/abs/2610.26861)**<br>Can It Actually Work? Synthesizing Functional CAD Mechanisms. Zhang et al., arXiv | 2026 | Asks agents for CAD mechanisms that must work in physical simulation, across 46 mechanism families, with a harness that writes the physical test. | Abstract |  |
| **[MechCraft](https://arxiv.org/abs/2612.10499)**<br>MechCraft: Towards Physics-Aware CAD Generation for Functional Mechanical Assemblies. Ma et al., arXiv | 2026 | Ties measurements, kinematic checks and simulation results to each design version so an agent can revise an assembly safely. Pass rate on drawings rose from 36% to 51%. | Abstract |  |
| **[MUSE](https://arxiv.org/abs/2605.28579)**<br>MUSE: Benchmarking Assembly Structure and Interface Geometry in Multi-Component Text-to-CAD Generation. Dong et al., arXiv | 2026 | Benchmark for multi-part text-to-CAD, checking structure and interfaces, not just shape. Code that runs often still has wrong interfaces. | Abstract | [repo](https://github.com/dong7313/muse-benchmark) |
| **[JoinABLe](https://arxiv.org/abs/2111.12772)**<br>JoinABLe: Learning Bottom-up Assembly of Parametric CAD Joints. Willis et al., arXiv; CVPR 2022 | 2021 | Learns how CAD parts join from existing Fusion 360 files; 79.5% accuracy against about 80% for people. | Abstract | [repo](https://github.com/AutodeskAILab/JoinABLe) |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[BenchCAD](https://arxiv.org/abs/2605.10865)**<br>BenchCAD: A Comprehensive, Industry-Standard Benchmark for Programmatic CAD. Zhang et al., arXiv | 2026 | 17,900 checked CadQuery programs over 106 industrial part families, including gears and springs. | Abstract |  |
| **[FutureCAD](https://arxiv.org/abs/2603.11831)**<br>Towards High-Fidelity CAD Generation via LLM-Driven Program Generation and Text-Based B-Rep Primitive Grounding. Li et al., arXiv | 2026 | Lets a language model select exact edges and faces in text, so fillets and chamfers land in the right place. | Abstract |  |
| **[Text2CAD-Bench](https://arxiv.org/abs/2605.18430)**<br>Text2CAD-Bench: A Benchmark for LLM-based Text-to-Parametric CAD Generation. Wang et al., arXiv | 2026 | 600 hand-made text-to-CAD tasks at four difficulty levels. | Abstract |  |
| **[CAD-Coder](https://arxiv.org/abs/2505.14646)**<br>CAD-Coder: An Open-Source Vision-Language Model for Computer-Aided Design Code Generation. Doris et al., arXiv | 2025 | Open vision-language model that writes CadQuery from an image of a part. | Abstract | [repo](https://github.com/anniedoris/CAD-Coder) |
| **[CADCrafter](https://arxiv.org/abs/2504.04753)**<br>CADCrafter: Generating Computer-Aided Design Models from Unconstrained Images. Chen et al., arXiv; CVPR 2025 | 2025 | Recovers CAD command sequences from ordinary photos. | Abstract |  |
| **[Text-to-CadQuery](https://arxiv.org/abs/2505.06507)**<br>Text-to-CadQuery: Automating CAD Model Generation from Text with Scalable Large Language Models. Xie and Ju, arXiv | 2025 | Fine-tunes language models to write CadQuery directly from text. | Abstract |  |
| **[CAD-Recode](https://arxiv.org/abs/2412.14042)**<br>CAD-Recode: Reverse Engineering CAD Code from Point Clouds. Rukhovich et al., arXiv | 2024 | Turns a point cloud into Python CAD code. | Abstract | [repo](https://github.com/filaPro/cad-recode) |
| **[ASAP](https://arxiv.org/abs/2309.16909)**<br>ASAP: Automated Sequence Planning for Complex Robotic Assembly with Physical Feasibility. Tian et al., arXiv; ICRA 2024 | 2023 | Plans assembly order under gravity so every partial assembly is stable, tested on hundreds of products. | Abstract | [repo](https://github.com/yunshengtian/ASAP) |
| **[Zero-shot CAD Re-Parameterisation](https://arxiv.org/abs/2306.03217)**<br>Zero-shot CAD Program Re-Parameterization for Interactive Manipulation. Kodnongbua et al., arXiv | 2023 | Uses pretrained models to find sensible parameter ranges for an existing CAD program. | Abstract |  |
| **[Assemble Them All](https://arxiv.org/abs/2211.03977)**<br>Assemble Them All: Physics-Based Planning for Generalizable Assembly by Disassembly. Tian et al., arXiv; SIGGRAPH Asia 2022 | 2022 | Finds assembly steps by simulating disassembly; includes a dataset of thousands of assemblies. | Abstract | [repo](https://github.com/yunshengtian/Assemble-Them-All) |
| **[AutoMate](https://arxiv.org/abs/2105.12238)**<br>AutoMate: A Dataset and Learning Approach for Automatic Mating of CAD Assemblies. Jones et al., arXiv | 2021 | Dataset and model for predicting how CAD parts mate, using exact surface geometry. | Abstract |  |
| **[Assembly-Aware Electromechanical Devices](https://doi.org/10.1145/3242587.3242655)**<br>Assembly-aware Design of Printable Electromechanical Devices. Desai et al., UIST 2018 | 2018 | Places components and fasteners inside a printable shell while keeping the device possible to assemble. | Notes |  |

## Context

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Blox-Net](https://arxiv.org/abs/2409.17126)**<br>Blox-Net: Generative Design-for-Robot-Assembly Using VLM Supervision, Physics Simulation, and a Robot with Reset. Goldberg et al., arXiv | 2024 | Designs an object from available blocks and has a robot build it. | Abstract |  |
| **[DeepCAD](https://arxiv.org/abs/2105.09492)**<br>DeepCAD: A Deep Generative Network for Computer-Aided Design Models. Wu et al., arXiv | 2021 | First transformer trained to generate CAD command sequences. | Abstract |  |

[Back to the index](../README.md)
