# Identifying objects and their specs

Affordances, product data, mass and material.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[CreativityBench](https://arxiv.org/abs/2605.02910)**<br>CreativityBench: Evaluating Agent Creative Reasoning via Affordance-Based Tool Repurposing. Qian et al., arXiv | 2026 | 4,000 objects and 150,000 affordance notes used to test creative reuse. Models pick plausible objects but struggle with parts and mechanisms. | Abstract | [repo](https://github.com/CreativityBench/CreativityBench) |
| **[MM-CreativityBench](https://arxiv.org/abs/2605.26396)**<br>Advancing Creative Physical Intelligence in Large Multimodal Models. Qian et al., arXiv | 2026 | The same test from images: which part of which object could do the job. | Abstract | [repo](https://github.com/CreativityBench/MM-CreativityBench) |
| **[WDC PAVE](https://arxiv.org/abs/2403.02130)**<br>Using LLMs for the Extraction and Normalization of Product Attribute Values. Brinkmann et al., arXiv; ADBIS 2024 | 2024 | Uses language models to extract and normalise product attributes from offers; GPT-4 reaches 91% F1. | Abstract |  |
| **[Amazon Berkeley Objects](https://arxiv.org/abs/2110.06199)**<br>ABO: Dataset and Benchmarks for Real-World 3D Object Understanding. Collins et al., arXiv | 2021 | 147,702 product listings with metadata and 7,953 3D models. | Abstract |  |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Beyond Exact Match](https://arxiv.org/abs/2607.22949)**<br>Beyond Exact Match: How Evaluation Methodology Dominates Model Choice in LLM-Based Product Attribute Extraction. Dwivedi and Soni, arXiv | 2026 | Shows that the scoring method changes results more than the model does, and that labels are noisy. | Abstract |  |
| **[SUFLECA](https://arxiv.org/abs/2607.15058)**<br>SUFLECA: Scaling Up Feature Learning for CAD-to-image Alignment. Ejaz et al., arXiv | 2026 | Matches and aligns CAD models to objects in photos without training on them. | Abstract | [repo](https://github.com/snt-arg/SUFLECA) |
| **[Visual Mass Estimation](https://arxiv.org/abs/2601.20303)**<br>Physically Guided Visual Mass Estimation from a Single RGB Image. Lee et al., arXiv; IJCAI 2026 | 2026 | Estimates mass from one photo through geometry and material. | Abstract |  |
| **[IKEA Manuals at Work](https://arxiv.org/abs/2411.11409)**<br>IKEA Manuals at Work: 4D Grounding of Assembly Instructions on Internet Videos. Liu et al., arXiv; NeurIPS 2024 | 2024 | Links IKEA manuals, 3D parts and assembly videos. | Abstract |  |
| **[ExtractGPT](https://arxiv.org/abs/2310.12537)**<br>ExtractGPT: Exploring the Potential of Large Language Models for Product Attribute Value Extraction. Brinkmann et al., arXiv | 2023 | Compares prompts for attribute extraction; best average F1 is 85%. | Abstract |  |
| **[PhysObjects / PG-VLM](https://arxiv.org/abs/2309.02561)**<br>Physically Grounded Vision-Language Models for Robotic Manipulation. Gao et al., arXiv; ICRA 2024 | 2023 | Vision-language model tuned on household objects to judge material, fragility and similar properties. | Notes |  |
| **[GAPartNet](https://arxiv.org/abs/2211.05272)**<br>GAPartNet: Cross-Category Domain-Generalizable Object Perception and Manipulation via Generalizable and Actionable Parts. Geng et al., arXiv; CVPR 2023 | 2022 | Labels actionable parts such as hinges, sliders, handles and lids across object categories. | Abstract | [repo](https://github.com/PKU-EPIC/GAPartNet) |
| **[ROCA](https://arxiv.org/abs/2112.01988)**<br>ROCA: Robust CAD Model Retrieval and Alignment from a Single Image. Gümeli et al., arXiv | 2021 | Retrieves and aligns a CAD model from a single image. | Abstract |  |
| **[image2mass](https://proceedings.mlr.press/v78/standley17a.html)**<br>image2mass: Estimating the Mass of an Object from Its Image. Standley et al., Conference on Robot Learning | 2017 | Estimates mass from a product photo, trained on online listings with sizes and weights. Estimating 3D shape first works best. | Abstract |  |

## Context

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[PartAfford](https://arxiv.org/abs/2202.13519)**<br>PartAfford: Part-level Affordance Discovery from 3D Objects. Xu et al., arXiv | 2022 | Finds which part gives an object its use, with little supervision. | Abstract |  |
| **[3D AffordanceNet](https://arxiv.org/abs/2103.16397)**<br>3D AffordanceNet: A Benchmark for Visual Object Affordance Understanding. Deng et al., arXiv; CVPR 2021 | 2021 | 23,000 shapes labelled with 18 ways people can use them. | Abstract |  |

[Back to the index](../README.md)
