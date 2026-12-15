# Animal capture and rigging

Photo or video to a posable 3D body.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[MoCapAnything V2](https://arxiv.org/abs/2604.28130)**<br>MoCapAnything V2: End-to-End Motion Capture for Arbitrary Skeletons. Gong et al., arXiv; SIGGRAPH Asia 2026 | 2026 | End-to-end motion capture from one video onto any skeleton, predicting rotations directly. | Abstract | [repo](https://github.com/phongdaot/MocapAnything) |
| **[ORMA](https://arxiv.org/abs/2609.37986)**<br>ORMA: Optimization-based Monocular 4D Reconstruction of Articulated Animals. Hu et al., arXiv | 2026 | Rebuilds a quadruped's shape and motion from one video without training, keeping shape and pose separate. Adds a synthetic benchmark, PAW4D. | Abstract |  |
| **[MoCapAnything](https://arxiv.org/abs/2512.10881)**<br>MoCapAnything: Unified 3D Motion Capture for Arbitrary Skeletons from Monocular Videos. Gong et al., arXiv; CVPR 2026 | 2025 | First version: predicts 3D joint paths, then solves rotations by inverse kinematics. | Abstract |  |
| **[3D-Fauna](https://arxiv.org/abs/2401.02400)**<br>Learning the 3D Fauna of the Web. Li et al., arXiv | 2024 | One model for over 100 quadruped species that rebuilds an animal in 3D from a single photo. | Abstract | [repo](https://github.com/3DAnimals/3DAnimals) |
| **[SuperAnimal](https://arxiv.org/abs/2203.07436)**<br>SuperAnimal pretrained pose estimation models for behavioral analysis. Ye et al., arXiv | 2022 | Pretrained keypoint models that work across many quadruped species without new labels. | Abstract | [repo](https://github.com/DeepLabCut/DeepLabCut) |
| **[Anipose](https://doi.org/10.1016/j.celrep.2021.109730)**<br>Anipose: A toolkit for robust markerless 3D pose estimation. Karashchuk et al., Cell Reports | 2021 | Toolkit that turns several calibrated camera views into 3D animal poses. | Notes | [repo](https://github.com/lambdaloop/anipose) |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[4DEquine](https://arxiv.org/abs/2603.10125)**<br>4DEquine: Disentangling Motion and Appearance for 4D Equine Reconstruction from Monocular Video. Lyu et al., arXiv; CVPR 2026 | 2026 | Separates motion from appearance to rebuild horses from video. | Abstract |  |
| **[Progressive Pose-Guided 4D Reconstruction](https://arxiv.org/abs/2607.00157)**<br>Progressive Pose-Guided 4D Animal Reconstruction from Monocular Video. Li et al., arXiv; ECCV 2026 | 2026 | High-fidelity 4D animal reconstruction from one video, going from coarse shape to fine deformation. | Abstract |  |
| **[Track, Articulate, Act](https://arxiv.org/abs/2609.19119)**<br>Track, Articulate, Act: Generating Articulation from Casual Human Videos. Zhang and Bharadhwaj, arXiv | 2026 | Recovers a moving object's parts and joints from a video of a hand using it. | Abstract |  |
| **[4D-Animal](https://arxiv.org/abs/2507.10437)**<br>4D-Animal: Freely Reconstructing Animatable 3D Animals from Videos. Zhong et al., arXiv | 2025 | Fits an animatable animal model to video without keypoint labels. | Abstract | [repo](https://github.com/zhongshsh/4D-Animal) |
| **[Kinematify](https://arxiv.org/abs/2511.01294)**<br>Kinematify: Open-Vocabulary Synthesis of High-DoF Articulated Objects. Wang et al., arXiv | 2025 | Builds articulated models with many joints from an image or text. | Abstract |  |
| **[MagicArticulate](https://arxiv.org/abs/2502.12135)**<br>MagicArticulate: Make Your 3D Models Articulation-Ready. Song et al., arXiv | 2025 | Makes static 3D models articulated; comes with 33,000 annotated models. | Abstract |  |
| **[PAD3R](https://arxiv.org/abs/2509.25183)**<br>PAD3R: Pose-Aware Dynamic 3D Reconstruction from Casual Videos. Liao et al., arXiv; SIGGRAPH Asia 2025 | 2025 | Rebuilds moving articulated objects from one casual video, guided by an image-to-3D model. | Abstract |  |
| **[Puppeteer](https://arxiv.org/abs/2508.10898)**<br>Puppeteer: Rig and Animate Your 3D Models. Song et al., arXiv | 2025 | Rigs a 3D model and animates it from generated video. | Abstract |  |
| **[RigAnything](https://arxiv.org/abs/2502.09615)**<br>RigAnything: Template-Free Autoregressive Rigging for Diverse 3D Assets. Liu et al., arXiv | 2025 | Adds joints one by one to any shape, with no template. | Abstract |  |
| **[UniRig](https://arxiv.org/abs/2504.12451)**<br>One Model to Rig Them All: Diverse Skeleton Rigging with UniRig. Zhang et al., arXiv | 2025 | Predicts a skeleton and skin weights for almost any 3D model. | Abstract | [repo](https://github.com/VAST-AI-Research/UniRig) |
| **[Articulate-Anything](https://arxiv.org/abs/2410.13882)**<br>Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model. Le et al., arXiv | 2024 | A vision-language model proposes and corrects joints on everyday objects. | Abstract | [repo](https://github.com/vlongle/articulate-anything) |
| **[RAC](https://arxiv.org/abs/2305.06351)**<br>Reconstructing Animatable Categories from Videos. Yang et al., arXiv | 2023 | Learns a whole category, such as dogs, from videos, with a skeleton stretched to each individual. | Abstract |  |
| **[MagicPony](https://arxiv.org/abs/2211.12497)**<br>MagicPony: Learning Articulated 3D Animals in the Wild. Wu et al., arXiv; CVPR 2023 | 2022 | Learns articulated animals from single-view photos. | Abstract | [repo](https://github.com/3DAnimals/3DAnimals) |
| **[BANMo](https://arxiv.org/abs/2112.12761)**<br>BANMo: Building Animatable 3D Neural Models from Many Casual Videos. Yang et al., arXiv; CVPR 2022 | 2021 | Builds an animatable 3D model from many casual videos of one subject. | Abstract | [repo](https://github.com/facebookresearch/banmo) |
| **[DeepLabCut](https://doi.org/10.1038/s41593-018-0209-y)**<br>DeepLabCut: markerless pose estimation of user-defined body parts with deep learning. Mathis et al., Nature Neuroscience | 2018 | Markerless tracking of chosen body points from few labelled frames. | Notes | [repo](https://github.com/DeepLabCut/DeepLabCut) |

## Context

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Real2Code](https://arxiv.org/abs/2406.08474)**<br>Real2Code: Reconstruct Articulated Objects via Code Generation. Mandi et al., arXiv | 2024 | Rebuilds articulated objects by writing code for their joints. | Abstract |  |
| **[URDFormer](https://arxiv.org/abs/2405.11656)**<br>URDFormer: A Pipeline for Constructing Articulated Simulation Environments from Real-World Images. Chen et al., arXiv; RSS 2024 | 2024 | Predicts simulation scenes with moving parts from photos. | Abstract |  |

[Back to the index](../README.md)
