# Mechanism and linkage synthesis

From a wanted motion to a mechanism and its dimensions.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[MechaFormer](https://arxiv.org/abs/2508.09005)**<br>MechaFormer: Sequence Learning for Kinematic Mechanism Design Automation. Bolanos et al., arXiv | 2025 | Writes a mechanism as text in a small language from a target curve, choosing type and dimensions in one pass. | Abstract |  |
| **[LInK](https://arxiv.org/abs/2405.20592)**<br>LInK: Learning Joint Representations of Design and Performance Spaces through Contrastive Learning for Mechanism Synthesis. Heyrani Nobari et al., arXiv | 2024 | Learns a shared embedding of curves and linkages, retrieves candidates from 10 million mechanisms, then refines them by optimisation. | Abstract | [repo](https://github.com/ahnobari/LInK) |
| **[LINKS](https://arxiv.org/abs/2208.14567)**<br>LINKS: A dataset of a hundred million planar linkage mechanisms for data-driven kinematic design. Heyrani Nobari et al., arXiv | 2022 | 100 million one-degree-of-freedom planar linkages with 1.1 billion traced curves, and the code that generated them. | Abstract | [repo](https://github.com/ahnobari/LINKS) |
| **[Linkage-Based Characters](https://doi.org/10.1145/2601097.2601143)**<br>Computational design of linkage-based characters. Thomaszewski et al., ACM Transactions on Graphics | 2014 | Lets a user browse linkage types for a character, then optimises dimensions while avoiding singular positions. | Notes |  |
| **[Automata from Mocap Sequences](https://doi.org/10.1145/2508363.2508400)**<br>Designing and fabricating mechanical automata from mocap sequences. Ceylan et al., ACM Transactions on Graphics | 2013 | Converts motion-capture sequences into a crank-driven automaton that can be fabricated. | Notes |  |
| **[Computational Design of Mechanical Characters](https://doi.org/10.1145/2461912.2461953)**<br>Computational design of mechanical characters. Coros et al., ACM Transactions on Graphics | 2013 | From sketched motion curves, finds and tunes linkages and gear trains driven by one motor. | Notes |  |
| **[Motion-Guided Mechanical Toys](https://doi.org/10.1145/2366145.2366146)**<br>Motion-guided mechanical toy modeling. Zhu et al., ACM Transactions on Graphics | 2012 | Chooses and places standard mechanisms (cams, cranks, gears) in a box so that a toy performs a given motion. | Notes |  |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Discrete Autoregressive Transformer](https://arxiv.org/abs/2606.17409)**<br>Discrete Autoregressive Transformer for Generative Mechanism Synthesis. Nurizada and Purwar, arXiv | 2026 | Generates mechanisms token by token for a target curve, scored after real forward kinematics on a corpus of over a million mechanisms. | Abstract |  |
| **[Advancements in Kinematic Synthesis](https://doi.org/10.1115/1.4070204)**<br>Advancements in Kinematic Synthesis: Data-Driven Methods for Mechanism Design. Purwar and Ge, Journal of Computing and Information Science in Engineering | 2025 | Review of geometric and machine-learning methods for designing planar, spherical and spatial linkages. | Abstract |  |
| **[Four-bar Function Generation](https://arxiv.org/abs/2507.08269)**<br>Data-Driven Dimensional Synthesis of Diverse Planar Four-bar Function Generation Mechanisms via Direct Parameterization. Kim et al., arXiv | 2025 | Learns four-bar dimensions from precision points, with one expert network per linkage type. | Abstract |  |
| **[One-DoF Overconstrained Limbs](https://arxiv.org/abs/2509.22002)**<br>One-DoF Robotic Design of Overconstrained Limbs with Energy-Efficient, Self-Collision-Free Motion. Gu et al., arXiv | 2025 | Designs a robot limb that follows a spatial path with one motor, full rotation and no self-collision. | Abstract |  |
| **[Symbolic Intermediaries](https://arxiv.org/abs/2505.17607)**<br>Symbolic Intermediaries as a Linguistic-Numerical Interface for LLM-Driven Geometric Reasoning. Gandarela et al., arXiv | 2025 | Gives a language model short equations fitted to simulator output so it can reason about geometry such as linkage paths. | Abstract |  |
| **[Generative Four-bar Synthesis](https://arxiv.org/abs/2402.14882)**<br>Deep Generative Model-based Synthesis of Four-bar Linkage Mechanisms with Target Conditions. Lee et al., arXiv | 2024 | Generates crank-rocker linkages that meet both motion and torque-transmission targets. | Abstract |  |
| **[Joint Search of Topology and Trajectory](https://arxiv.org/abs/2109.03392)**<br>Joint Search of Optimal Topology and Trajectory for Planar Linkages. Pan et al., arXiv | 2021 | Finds both the structure and the dimensions of a planar linkage for a target path by numerical optimisation. | Abstract |  |
| **[Interactive Design of Printable Creatures](https://doi.org/10.1145/2816795.2818137)**<br>Interactive design of 3D-printable robotic creatures. Megaro et al., ACM Transactions on Graphics | 2015 | User sketches a legged creature; the system finds stable gaits and printable servo-driven parts. | Notes |  |
| **[LinkEdit](https://doi.org/10.1145/2766985)**<br>LinkEdit: interactive linkage editing using symbolic kinematics. Bächer et al., ACM Transactions on Graphics | 2015 | Interactive editing of planar linkages while keeping the motion valid. | Notes |  |
| **[Algebraic Kinematics](https://doi.org/10.1017/s0962492911000067)**<br>Numerical algebraic geometry and algebraic kinematics. Wampler and Sommese, Acta Numerica | 2011 | Long survey of solving mechanism equations with numerical algebraic geometry. | Notes |  |

## Context

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Transformer Interfaces for Gear Trains](https://arxiv.org/abs/2504.08633)**<br>Transformer-Based Interfaces for Mechanical Assembly Design: A Gear Train Case Study. Ataei et al., arXiv | 2025 | A model proposes gear-train assemblies, with one mode for exploring and one for co-writing. | Abstract |  |

[Back to the index](../README.md)
