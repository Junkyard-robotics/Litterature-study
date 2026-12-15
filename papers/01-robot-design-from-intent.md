# Robot design from intent

Text, images or motion in; a robot design out.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[anything2robot](https://doi.org/10.1038/s44182-026-00101-3)**<br>Automatic personalized limbed robot design from media inputs. Chen et al., npj Robotics | 2026 | Turns a text prompt or image into a printable, motorised limbed robot: mesh, links, motor choice by genetic algorithm, lattice infill, finite-element check. One 19-joint Centaur was built and walked. | In full | [repo](https://github.com/g-ch/anything2robot) |
| **[Language to Co-Design (L2D)](https://arxiv.org/abs/2612.06259)**<br>Language to Co-Design (L2D): Towards Self Evolving Robots. Fay et al., arXiv | 2026 | Takes a prompt and a starting robot and returns an optimised design, controller and printable parts. Language picks what to change; simulation picks how much. 15 tasks, two on real hardware. | Abstract |  |
| **[LLMs for Model-Based Robot Design](https://arxiv.org/abs/2609.33423)**<br>Large Language Models for Model-Based Robot Design. Wilhelm et al., arXiv | 2026 | The language model writes an explicit engineering model (physics, compatibility constraints, objectives) that a person can inspect, and a formal optimiser then solves it. | Abstract |  |
| **[MobileCopilot](https://arxiv.org/abs/2611.38523)**<br>MobileCopilot: A Domain-Specific Language Framework for Agentic Mobile Robot Design. Watanabe et al., arXiv | 2026 | A domain-specific language and compiler for mobile robots. An agent searches a component library, writes a program, and fixes it from compiler errors. | Abstract |  |
| **[RoboBuilder](https://arxiv.org/abs/2611.23855)**<br>RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop. Nehme et al., arXiv | 2026 | Benchmark where coding agents design a robot and its program from standard parts, and simulated passes are built for real. 135 robots were built; 66% of simulated passes held. | Abstract |  |
| **[RoboForge](https://arxiv.org/abs/2610.17881)**<br>Agentic Robot Creation through Generation, Verification, and Revision. Li et al., arXiv | 2026 | Measures how well multimodal models capture mechanical requirements, proposes metrics to run before fabrication, and lets an agent revise motion and reward from rollouts. | Abstract |  |
| **[RobotDesignGPT](https://arxiv.org/abs/2601.11801)**<br>RobotDesignGPT: Automated Robot Design Synthesis using Vision Language Models. Sontakke et al., arXiv | 2026 | A vision-language model builds robot models from a prompt and a reference image, comparing renders with the reference and correcting itself. | In full |  |
| **[Text2Robot](https://arxiv.org/abs/2406.19963)**<br>Text2Robot: Evolutionary Robot Design from Text Descriptions. Ringel et al., arXiv | 2024 | Goes from a text description to a printed walking quadruped with hobby servos, evolving body and gait together in simulation. Four robots were printed and walked. | In full | [repo](https://github.com/generalroboticslab/Text2Robot) |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Battle Robots](https://arxiv.org/abs/2612.09300)**<br>Battle Robots: Evaluating Agents through Robot Design and Simulated Combat. Dai et al., arXiv | 2026 | Agents assemble robots from components, test them, then fight in simulation. | Abstract |  |
| **[Debate2Create](https://arxiv.org/abs/2510.25850)**<br>Debate2Create: Robot Co-design via Multi-Agent LLM Debate. Qiu and Cygan, arXiv | 2025 | Design and control agents argue in rounds, with simulator results and model judges deciding. | Abstract |  |
| **[INGRID](https://arxiv.org/abs/2509.03842)**<br>INGRID: Intelligent Generative Robotic Design Using Large Language Models. Jia et al., arXiv | 2025 | Uses a language model with screw theory to design parallel mechanisms in four steps: constraints, joints, chains, full mechanism. | Abstract |  |
| **[LLM-assisted black-box robot design](https://arxiv.org/abs/2511.17178)**<br>Efficient Robot Design with Multi-Objective Black-Box Optimization and Large Language Models. Kawaharazuka et al., arXiv | 2025 | Mixes language-model proposals with multi-objective black-box optimisation to find good robot bodies in fewer evaluations. | Abstract |  |
| **[RoboMoRe](https://arxiv.org/abs/2506.00276)**<br>RoboMoRe: LLM-based Robot Co-design via Joint Optimization of Morphology and Reward. Fang et al., arXiv | 2025 | A language model proposes morphology and reward function together, coarse search first and refinement second. | Abstract |  |
| **[RoboMorph](https://arxiv.org/abs/2407.08626)**<br>RoboMorph: Evolving Robot Morphology using Large Language Models. Qiu et al., arXiv | 2024 | Evolves modular robots by prompting a language model over a grammar of parts, scored by reinforcement learning on four terrains. | Abstract |  |

## Context

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[LLMs in the robotic design process](https://doi.org/10.1038/s42256-023-00669-7)**<br>How can LLMs transform the robotic design process?. Stella et al., Nature Machine Intelligence | 2023 | Early commentary on language models as design partners for a robot, from idea to fabrication. | Notes |  |

[Back to the index](../README.md)
