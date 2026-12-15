# Animal motion and locomotion

Motion data, imitation, coupled joints.

## Core

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[Kirin](https://arxiv.org/abs/2609.01823)**<br>Kirin: Animal Motion Generation from In-the-Wild Video. Zhao et al., arXiv; ECCV 2026 | 2026 | Rebuilds quadruped motion from web video, then generates motion from text and an image. Introduces AiM3D. | Abstract |  |
| **[Animal-in-Motion](https://arxiv.org/abs/2511.01169)**<br>Web-Scale Collection of Video Data for 4D Animal Reconstruction. Zhao et al., arXiv; NeurIPS 2025 | 2025 | Pipeline that mined 30,000 quadruped clips, plus a benchmark of 230 checked sequences. | Abstract | [repo](https://github.com/briannlongzhao/Animal-in-Motion) |
| **[Synergy-Based Quadruped](https://doi.org/10.1038/s42256-025-00988-x)**<br>Synergy-based robotic quadruped leveraging passivity for natural intelligence and behavioural diversity. Stella et al., Nature Machine Intelligence | 2025 | The paper presents PAWS, a quadruped whose leg coordination is derived by principal component analysis of dog motion capture and realised as tendon routing and joint springs optimised by a computational pipeline. Four motors drive 12 joints, and the compliant body gives passive gaits, perturbation recovery and, with inverse-kinematics-driven actuation, walking, sitting and jumping.<br>**Result:** PAWS controls all 12 joints (3 per leg) with four motors (two synergies per half-body); with that four-motor arrangement the dog motion-capture data are captured to an upper bound of about 79% explained variance, and the passive robot overcame 65% of 60 mm obstacles (20% of robot height) over 30 trials per height on a treadmill.<br>**Limits:** The synergies come from a single open-source dog motion-capture dataset and are tested on a treadmill setup; the authors note that further research is needed to understand how variable stiffness can be translated to robots for body-driven locomotion, and success falls at higher obstacles where active control would be needed. | In full |  |
| **[3DDogs](https://arxiv.org/abs/2406.14412)**<br>Benchmarking Monocular 3D Dog Pose Estimation Using In-The-Wild Motion Capture Data. Shooter et al., arXiv | 2024 | Benchmark of 3D dog pose from one camera, against optical motion capture. | Abstract |  |
| **[SLoMo](https://arxiv.org/abs/2304.14389)**<br>SLoMo: A General System for Legged Robot Motion Imitation from Casual Videos. Zhang et al., arXiv; RA-L 2023 | 2023 | Takes casual videos of animals or people to motions a real quadruped can execute. | Abstract | [repo](https://github.com/johnzhang3/SLoMo) |
| **[Imitating Animals](https://doi.org/10.15607/RSS.2020.XVI.064)**<br>Learning Agile Robotic Locomotion Skills by Imitating Animals. Peng et al., RSS 2020 | 2020 | Maps dog motion capture onto a quadruped robot and trains policies that transfer to hardware. | Notes | [repo](https://github.com/erwincoumans/motion_imitation) |
| **[Horse Motion Primitives](https://doi.org/10.1007/s00422-013-0551-9)**<br>Horse-like walking, trotting, and galloping derived from kinematic Motion Primitives (kMPs) and their application to walk/trot transitions in a compliant quadruped robot. Moro et al., Biological Cybernetics | 2013 | Reduces horse walk, trot and gallop to a few shared motion patterns and replays them on a quadruped robot. | Notes |  |

## Useful

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[InterPet4D](https://arxiv.org/abs/2607.10287)**<br>InterPet4D: A Multimodal 4D Human-Pet Interaction Dataset for Pet Motion Generation. Peng et al., arXiv | 2026 | Dogs and people filmed together: 13 dogs, 11 breeds, 6.8 million frames with meshes and keypoints. | Abstract |  |
| **[Quad-Imaginarium](https://arxiv.org/abs/2606.28237)**<br>Unleashing Infinite Motion: Scaling Expressive Quadrupedal Motion via Generative Video Priors. Liu et al., arXiv | 2026 | 7,488 quadruped motions made from generated video; 97% of a tested sample ran on a real robot. | Abstract |  |
| **[QuadFM](https://arxiv.org/abs/2603.24021)**<br>QuadFM: Foundational Text-Driven Quadruped Motion Dataset for Generation and Control. Gao et al., arXiv | 2026 | 11,784 quadruped motion clips with text descriptions, and a controller trained on them. | Abstract |  |
| **[Bipedal Robotic Character](https://doi.org/10.15607/RSS.2024.XX.103)**<br>Design and Control of a Bipedal Robotic Character. Grandia et al., RSS 2024 | 2024 | Disney biped whose mechanics, controller and animation were designed together. | Notes |  |
| **[PFERD](https://doi.org/10.1038/s41597-024-03312-1)**<br>The Poses for Equine Research Dataset (PFERD). Li et al., Scientific Data | 2024 | Horses recorded with over 100 markers and ten cameras. | Abstract | [repo](https://github.com/Celiali/PFERD) |
| **[RL from Wild Animal Videos](https://arxiv.org/abs/2412.04273)**<br>Reinforcement Learning from Wild Animal Videos. Chane-Sane et al., arXiv | 2024 | Uses a video classifier trained on wildlife clips as the reward for learning locomotion. | Abstract |  |
| **[AcinoSet](https://arxiv.org/abs/2103.13282)**<br>AcinoSet: A 3D Pose Estimation Dataset and Baseline Models for Cheetahs in the Wild. Joska et al., arXiv | 2021 | Free-running cheetahs filmed from several cameras: 119,490 frames. | Abstract | [repo](https://github.com/African-Robotics-Unit/AcinoSet) |
| **[SyDog](https://arxiv.org/abs/2108.00249)**<br>SyDog: A Synthetic Dog Dataset for Improved 2D Pose Estimation. Shooter et al., arXiv; CVPR 2021 workshop | 2021 | Synthetic dog images with exact pose labels. MV-SyDog extends the idea to several cameras. | Abstract |  |
| **[Closed-Chain Planar Leg](https://doi.org/10.1115/1.4045689)**<br>An Articulated Closed Kinematic Chain Planar Robotic Leg for High-Speed Locomotion. Liu and Ben-Tzvi, Journal of Mechanisms and Robotics | 2020 | Six-bar leg that couples hip and knee so one motor drives both. | Abstract |  |
| **[RGBD-Dog](https://arxiv.org/abs/2004.07788)**<br>RGBD-Dog: Predicting Canine Pose from RGBD Sensors. Kearney et al., arXiv; CVPR 2020 | 2020 | Dog pose from depth cameras, with motion-capture skeletons. | Abstract | [repo](https://github.com/CAMERA-Bath/RGBD-Dog) |
| **[Agile Motor Skills (ANYmal)](https://doi.org/10.1126/scirobotics.aau5872)**<br>Learning agile and dynamic motor skills for legged robots. Hwangbo et al., Science Robotics | 2019 | Trains legged control in simulation with a learned actuator model, then transfers it to hardware. | Notes |  |

## Context

| Paper | Year | What it is | Read | Code |
| --- | --- | --- | --- | --- |
| **[TigDog](https://doi.org/10.1007/s11263-016-0939-9)**<br>Behavior Discovery and Alignment of Articulated Object Classes from Unstructured Video. Del Pero et al., International Journal of Computer Vision | 2016 | Finds and aligns recurring behaviours in animal videos. Source of the TigDog set: tiger, horse and dog clips with behaviour labels and 2D landmarks. | Abstract |  |

[Back to the index](../README.md)
