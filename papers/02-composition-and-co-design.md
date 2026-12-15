# Composition and co-design

Combining components, graphs, grammars, system trade-offs.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Graph framework for industrial robot design](https://doi.org/10.1016/j.aei.2025.103995)**<br>Knowledge-driven automated design of industrial robots: A unified graph-based framework with multi-engine reasoning. Sun et al., Advanced Engineering Informatics | 2026 | Combines a robot knowledge graph, rule and case reasoning, force analysis, actuator selection and automatic CAD assembly. | Notes |  |
| **[Monotone Subsystem Decomposition](https://arxiv.org/abs/2505.11624)**<br>Monotone Subsystem Decomposition for Efficient Multi-Objective Robot Design. Wilhelm and Napp, arXiv | 2025 | Selects compatible robot components from a large catalogue under several objectives, splitting the problem into subsystems. | Abstract |  |
| **[RoboGrammar](https://doi.org/10.1145/3414685.3417831)**<br>RoboGrammar: graph grammar for terrain-optimized robot design. Zhao et al., ACM Transactions on Graphics | 2020 | Encodes legal robot assemblies as a graph grammar, then searches it for the best body and controller per terrain. | Notes | [repo](https://github.com/allanzhao/RoboGrammar) |
| **[Robotic Devices from Motion Specifications](https://doi.org/10.1109/tro.2018.2830419)**<br>Computational Design of Robotic Devices From High-Level Motion Specifications. Ha et al., IEEE Transactions on Robotics | 2018 | Searches combinations of modular parts to reach a motion given at a high level. | Notes |  |
| **[Computational Abstractions for Robotic Devices](https://doi.org/10.1109/icra.2017.7989143)**<br>Computational abstractions for interactive design of robotic devices. Desai et al., ICRA 2017 | 2017 | Interactive design of robots from a configurable library of actuators, connectors and printable parts, through to built devices. | Notes |  |
| **[A Mathematical Theory of Co-Design](https://arxiv.org/abs/1512.08055)**<br>A Mathematical Theory of Co-Design. Censi, arXiv | 2015 | Describes each subsystem by what it provides and what it needs, then solves the whole for minimal resources. | Notes |  |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Configuration Design of Mechanical Assemblies](https://arxiv.org/abs/2503.11002)**<br>Configuration Design of Mechanical Assemblies using an Estimation of Distribution Algorithm and Constraint Programming. Cheong et al., arXiv | 2025 | Picks the configuration of a mechanical assembly with an estimation-of-distribution algorithm plus constraint programming. | Abstract |  |
| **[Efficient Automatic Design of Robots](https://doi.org/10.1073/pnas.2305180120)**<br>Efficient automatic design of robots. Matthews et al., Proceedings of the National Academy of Sciences | 2023 | Optimises a soft robot body through repeated simulation, then builds and tests it. | Notes |  |
| **[Differentiable Contact-Aware Robot Design](https://arxiv.org/abs/2107.07501)**<br>An End-to-End Differentiable Framework for Contact-Aware Robot Design. Xu et al., arXiv | 2021 | Optimises the shape of articulated rigid robots by differentiating through a contact simulation. | Abstract |  |
| **[Beyond the Monotone Case](https://arxiv.org/abs/1902.05880)**<br>Robot Co-design: Beyond the Monotone Case. Carlone and Pinciroli, arXiv; ICRA 2019 | 2019 | Treats robot co-design as choosing modules under system constraints, without the monotonicity assumption of Censi's theory. | Abstract |  |

## Context

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Evolution Gym](https://arxiv.org/abs/2201.09863)**<br>Evolution Gym: A Large-Scale Benchmark for Evolving Soft Robots. Bhatia et al., arXiv; NeurIPS 2021 | 2022 | Benchmark and simulator for evolving soft robots with their controllers. | Abstract | [repo](https://github.com/EvolutionGym/evogym) |
| **[Embodied Intelligence via Learning and Evolution](https://arxiv.org/abs/2102.02202)**<br>Embodied Intelligence via Learning and Evolution. Gupta et al., arXiv | 2021 | Evolves simulated bodies and shows that harder environments produce bodies that learn new tasks faster. | Abstract |  |
| **[Transform2Act](https://arxiv.org/abs/2110.03659)**<br>Transform2Act: Learning a Transform-and-Control Policy for Efficient Agent Design. Yuan et al., arXiv | 2021 | One policy first edits the robot's skeleton, then controls it. | Abstract |  |
| **[Robotic Lifeforms](https://doi.org/10.1038/35023115)**<br>Automatic design and manufacture of robotic lifeforms. Lipson and Pollack, Nature | 2000 | Evolved simple robots in simulation and printed them automatically, in 2000. | Notes |  |

[Back to the index](../README.md)
