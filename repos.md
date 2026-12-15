# Repositories

Sorted by what they do, then by importance, then by name. Licences and last commits were read from each repository.

## Robot design from intent

Code that turns text, images or video into robots or articulated models.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [g-ch/anything2robot](https://github.com/g-ch/anything2robot) | Core | Code of the npj Robotics paper: image or text to printable limbed robot. | Non-commercial research | 2026-04-12 |
| [drfenixion/freecad.robotcad](https://github.com/drfenixion/freecad.robotcad) | Core | FreeCAD workbench that builds robot models (URDF, ROS 2, Gazebo), with an MCP server and an agent that designs mechanics and electronics. | LGPL-2.1 | 2026-12-06 |
| [allanzhao/RoboGrammar](https://github.com/allanzhao/RoboGrammar) | Core | Graph grammar and search for robot assemblies. | MIT | 2022-09-18 |
| [generalroboticslab/Text2Robot](https://github.com/generalroboticslab/Text2Robot) | Core | Code of Text2Robot: text to printed walking quadruped. | Apache-2.0 | 2026-03-12 |
| [vlongle/articulate-anything](https://github.com/vlongle/articulate-anything) | Useful | Vision-language system that adds joints to 3D objects. | MIT (stated in README) | 2025-07-08 |
| [SungHyunC/video2urdf](https://github.com/SungHyunC/video2urdf) | Useful | Short video of a real articulated object in, measured URDF and MJCF out. | MIT | 2026-11-09 |
| [EvolutionGym/evogym](https://github.com/EvolutionGym/evogym) | Context | Simulator and benchmark for evolving soft robots. | MIT | 2025-06-05 |

## CAD kernels and parts libraries

Python CAD, standard parts and geometry tools.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [gumyr/bd_warehouse](https://github.com/gumyr/bd_warehouse) | Core | Parametric fasteners, bearings, gears, threads and pipes for build123d. | Apache-2.0 | 2026-12-13 |
| [gumyr/build123d](https://github.com/gumyr/build123d) | Core | Python CAD library on the OpenCascade kernel. | Apache-2.0 | 2026-12-14 |
| [CadQuery/cadquery](https://github.com/CadQuery/cadquery) | Core | Python CAD scripting library on the same kernel. | Apache-2.0 | 2026-12-08 |
| [partcad/partcad](https://github.com/partcad/partcad) | Core | Package manager for manufacturable things: parts, assemblies, materials, tests and bills of materials as text. | Apache-2.0 | 2026-12-15 |
| [cadbuildr/stdlib](https://github.com/cadbuildr/stdlib) | Core | Parametric standard parts with named anchors and typed interfaces: screws, bearings, rails, gears, motors, extrusions. | MIT | 2026-12-10 |
| [boltsparts/boltsparts](https://github.com/boltsparts/boltsparts) | Useful | Open library of standard parts for several CAD programs. | GPL-3.0 (check per part) | 2022-11-17 |
| [meadiode/cq_gears](https://github.com/meadiode/cq_gears) | Useful | Involute gear generator for CadQuery. | Apache-2.0 | 2024-12-27 |
| [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD) | Useful | Open parametric CAD application with Python scripting. | LGPL-2.1 | 2026-12-14 |
| [FreeCAD/FreeCAD-library](https://github.com/FreeCAD/FreeCAD-library) | Useful | Community library of parts for FreeCAD. | CC BY 3.0 (parts) | 2026-11-21 |
| [elalish/manifold](https://github.com/elalish/manifold) | Useful | Fast and reliable mesh booleans. | Apache-2.0 | 2026-12-15 |
| [mikedh/trimesh](https://github.com/mikedh/trimesh) | Useful | Python library for loading and analysing meshes. | MIT | 2026-12-12 |
| [bernhard-42/vscode-ocp-cad-viewer](https://github.com/bernhard-42/vscode-ocp-cad-viewer) | Useful | CAD viewer for build123d and CadQuery inside VS Code. | Apache-2.0 | 2026-12-01 |

## Agent tools for CAD and engineering

MCP servers, skills and benchmarks for coding agents.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [pzfreo/build123d-mcp](https://github.com/pzfreo/build123d-mcp) | Core | MCP server that gives an agent a live build123d session with renders. Its authors report a CADGenBench score rising from 0.360 to 0.457. | Apache-2.0 | 2026-12-11 |
| [BaratiLab/mechanical-engineering-skills](https://github.com/BaratiLab/mechanical-engineering-skills) | Core | 33 agent skills for mechanical engineering, each with tested scripts and a check. | MIT | 2026-11-03 |
| [elvarofficial/teardown](https://github.com/elvarofficial/teardown) | Core | Agent skill that turns a machine into one offline 3D page you can take apart. | MIT | 2026-10-31 |
| [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | Core | Plugin that lets coding agents build STEP, STL and 3MF parts locally, with a live viewer. Earlier versions also bundled URDF skills. | MIT | 2026-12-15 |
| [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) | Useful | Motion-design toolkit for coding agents, with frame-by-frame capture and self-review. | MIT | 2026-11-08 |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | Useful | Generates command-line tools so agents can drive existing software, including CAD. | Apache-2.0 | 2026-09-22 |
| [anniedoris/design_qa](https://github.com/anniedoris/design_qa) | Useful | DesignQA benchmark on engineering rules. | None found | 2025-08-10 |
| [spkane/freecad-robust-mcp-and-more](https://github.com/spkane/freecad-robust-mcp-and-more) | Useful | MCP server and macros to drive FreeCAD. | Apache-2.0 (code) | 2026-11-25 |
| [YUI-TIEN/img2cad](https://github.com/YUI-TIEN/img2cad) | Useful | Agent workflow from image or drawing to editable CAD, with dimension checks. | MIT | 2026-10-16 |
| [dong7313/muse-benchmark](https://github.com/dong7313/muse-benchmark) | Useful | Data and code of the MUSE assembly benchmark. | None found | 2026-06-03 |
| [ControllableModel/SWE-Skills-Bench](https://github.com/ControllableModel/SWE-Skills-Bench) | Useful | Code to measure what an agent skill adds. | MIT | 2026-10-16 |
| [atopile/atopile](https://github.com/atopile/atopile) | Context | Electronics design as code. | MIT | 2026-03-11 |
| [morluto/rea](https://github.com/morluto/rea) | Context | Reverse-engineering server for compiled programs. | MIT | 2026-12-14 |

## Mechanisms gears and optimisation

Linkages, gear trains, compliant shapes and optimisers.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [ahnobari/LInK](https://github.com/ahnobari/LInK) | Core | Code and checkpoints to find a linkage for a drawn curve. | CC BY-NC-SA 4.0 | 2024-10-14 |
| [ahnobari/LINKS](https://github.com/ahnobari/LINKS) | Core | Generator and simulator for the LINKS linkage dataset; a 10 million sample is on Hugging Face. | None found | 2026-07-27 |
| [EelcoHoogendoorn/pygeartrain](https://github.com/EelcoHoogendoorn/pygeartrain) | Core | Gear-train ratios, optimisation, plots and CAD export in Python. | MIT | 2025-01-04 |
| [ETHZ-EDAC/ReLink](https://github.com/ETHZ-EDAC/ReLink) | Core | Designs linkages from a stock of standard parts. | MIT-style (ETH Zurich) | 2026-08-07 |
| [ninja7v/TopOptComec](https://github.com/ninja7v/TopOptComec) | Core | Interactive topology optimisation for compliant mechanisms in 2D and 3D. | MIT | 2026-12-04 |
| [UW-ERSL/AuTO](https://github.com/UW-ERSL/AuTO) | Useful | Short educational topology-optimisation code with automatic derivatives, including compliant mechanisms. | GPL-3.0 | 2023-07-19 |
| [OpenMDAO/OpenMDAO](https://github.com/OpenMDAO/OpenMDAO) | Useful | Framework for multidisciplinary design optimisation. | Apache-2.0 | 2026-12-14 |
| [anyoptimization/pymoo](https://github.com/anyoptimization/pymoo) | Useful | Multi-objective optimisation algorithms in Python. | Apache-2.0 | 2026-12-13 |

## Simulation kinematics and strength

Physics engines, inverse kinematics and finite elements.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [fenics/dolfinx](https://github.com/fenics/dolfinx) | Core | Finite-element solver behind FEniCSx. | LGPL-3.0 | 2026-12-15 |
| [kevinzakka/mink](https://github.com/kevinzakka/mink) | Core | Inverse kinematics on MuJoCo. | Apache-2.0 | 2026-11-18 |
| [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | Core | Physics engine for articulated bodies and contact. | Apache-2.0 | 2026-12-15 |
| [newton-physics/newton](https://github.com/newton-physics/newton) | Core | GPU physics engine grouping several solvers, one made for mechanisms with closed loops. | Apache-2.0 | 2026-12-14 |
| [stack-of-tasks/pinocchio](https://github.com/stack-of-tasks/pinocchio) | Core | Fast rigid-body kinematics and dynamics. | BSD-2-Clause | 2026-12-15 |
| [RobotLocomotion/drake](https://github.com/RobotLocomotion/drake) | Useful | Modelling, simulation and optimisation for robots. | BSD-3-Clause | 2026-12-14 |
| [wildmeshing/fTetWild](https://github.com/wildmeshing/fTetWild) | Useful | Tetrahedral meshing that tolerates bad input. | MPL-2.0 | 2026-09-23 |
| [Genesis-Embodied-AI/genesis-world](https://github.com/Genesis-Embodied-AI/genesis-world) | Useful | Multi-physics simulator for robots. | Apache-2.0 | 2026-12-15 |
| [isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab) | Useful | Robot learning framework on NVIDIA Isaac Sim. | BSD-3-Clause | 2026-12-15 |
| [google-deepmind/mujoco_menagerie](https://github.com/google-deepmind/mujoco_menagerie) | Useful | Checked MuJoCo models of real robots. | Per robot | 2026-12-13 |
| [google-deepmind/mujoco_mpc](https://github.com/google-deepmind/mujoco_mpc) | Useful | Real-time predictive control on MuJoCo. | Apache-2.0 | 2025-05-27 |
| [google-deepmind/mujoco_playground](https://github.com/google-deepmind/mujoco_playground) | Useful | Robot learning environments on MuJoCo. | Apache-2.0 | 2026-12-14 |
| [stephane-caron/pink](https://github.com/stephane-caron/pink) | Useful | Inverse kinematics on Pinocchio. | Apache-2.0 | 2026-09-13 |
| [robot-descriptions/robot_descriptions.py](https://github.com/robot-descriptions/robot_descriptions.py) | Useful | Loads many open robot descriptions with one line of Python. | Apache-2.0 | 2026-11-27 |
| [kinnala/scikit-fem](https://github.com/kinnala/scikit-fem) | Useful | Light finite-element library in pure Python. | BSD-3-Clause | 2026-12-08 |
| [haosulab/SAPIEN](https://github.com/haosulab/SAPIEN) | Context | Simulator tied to the PartNet-Mobility articulated objects. | Apache-2.0 | 2026-10-08 |

## Animal capture rigging and motion

Pose, reconstruction, rigs and datasets.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [3DAnimals/3DAnimals](https://github.com/3DAnimals/3DAnimals) | Core | MagicPony and 3D-Fauna in one codebase: animal mesh from a photo. | MIT | 2025-10-12 |
| [DeepLabCut/DeepLabCut](https://github.com/DeepLabCut/DeepLabCut) | Core | Markerless animal pose toolkit, home of the SuperAnimal models. | LGPL-3.0 | 2026-11-18 |
| [phongdaot/MocapAnything](https://github.com/phongdaot/MocapAnything) | Core | Video to joint rotations on any skeleton. | MIT | 2026-09-04 |
| [VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig) | Core | Automatic skeleton and skinning for 3D models. | MIT | 2026-06-04 |
| [zhongshsh/4D-Animal](https://github.com/zhongshsh/4D-Animal) | Useful | Animatable dogs from video without keypoints. | Apache-2.0 | 2025-11-17 |
| [African-Robotics-Unit/AcinoSet](https://github.com/African-Robotics-Unit/AcinoSet) | Useful | Cheetah dataset and 3D pose code. | None found | 2022-06-23 |
| [briannlongzhao/Animal-in-Motion](https://github.com/briannlongzhao/Animal-in-Motion) | Useful | Pipeline and benchmark for quadruped video. | Apache-2.0 (code) | 2025-12-04 |
| [lambdaloop/anipose](https://github.com/lambdaloop/anipose) | Useful | Full multi-camera animal pose workflow. | BSD-2-Clause | 2026-06-02 |
| [lambdaloop/aniposelib](https://github.com/lambdaloop/aniposelib) | Useful | Camera calibration and triangulation. | BSD-2-Clause | 2026-11-05 |
| [lab4d-org/lab4d](https://github.com/lab4d-org/lab4d) | Useful | 4D reconstruction from casual video; successor to BANMo. | MIT | 2025-02-02 |
| [SeedeXR/mesh2motion-app](https://github.com/SeedeXR/mesh2motion-app) | Useful | Browser app to rig and animate creatures. | MIT code, CC0 models | 2026-10-05 |
| [erwincoumans/motion_imitation](https://github.com/erwincoumans/motion_imitation) | Useful | Code for learning locomotion by imitating animals. | Apache-2.0 | 2021-08-26 |
| [Celiali/PFERD](https://github.com/Celiali/PFERD) | Useful | Horse motion-capture dataset tools. | CC BY-NC (README and licence file differ) | 2024-05-31 |
| [CAMERA-Bath/RGBD-Dog](https://github.com/CAMERA-Bath/RGBD-Dog) | Useful | Dog motion-capture dataset and code. | Academic use on request | 2021-04-14 |
| [johnzhang3/SLoMo](https://github.com/johnzhang3/SLoMo) | Useful | Video to quadruped motion imitation. | MIT | 2024-07-17 |
| [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS) | Useful | Image or text to textured 3D model. | MIT (some submodules differ) | 2026-10-27 |
| [facebookresearch/banmo](https://github.com/facebookresearch/banmo) | Context | Animatable models from many videos. | Non-commercial | 2024-01-18 |

## Open robots and actuators

Built hardware to learn from and decompose.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [sigrobotics-uiuc/LeKiwi](https://github.com/sigrobotics-uiuc/LeKiwi) | Core | Low-cost mobile base with a standard hole grid. | Apache-2.0 | 2026-08-05 |
| [huggingface/lerobot](https://github.com/huggingface/lerobot) | Core | Robot learning tools, datasets and hardware drivers. | Apache-2.0 | 2026-12-14 |
| [open-dynamic-robot-initiative/open_robot_actuator_hardware](https://github.com/open-dynamic-robot-initiative/open_robot_actuator_hardware) | Core | Open actuator modules and legged robots. | BSD-3-Clause | 2022-09-06 |
| [TheRobotStudio/SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) | Core | SO-100 and SO-101 low-cost printed robot arms. | Apache-2.0 | 2026-11-20 |
| [Vector-Wangel/XLeRobot](https://github.com/Vector-Wangel/XLeRobot) | Core | Two-arm home robot on an IKEA cart, from 660 USD. | Apache-2.0 | 2026-12-08 |
| [robot-descriptions/awesome-robot-descriptions](https://github.com/robot-descriptions/awesome-robot-descriptions) | Useful | List of open robot description files. | CC0 | 2026-10-11 |
| [HybridRobotics/Berkeley-Humanoid-Lite](https://github.com/HybridRobotics/Berkeley-Humanoid-Lite) | Useful | Open humanoid with printed gearboxes. | MIT code, CC BY-SA 4.0 assets | 2026-03-10 |
| [CharlestonRobotics/ChIMP](https://github.com/CharlestonRobotics/ChIMP) | Useful | Self-balancing robot on hoverboard motors. Replaces LuSeKa/HoverBot, which is deprecated. | MIT | 2022-04-21 |
| [iRobotEducation/create3_docs](https://github.com/iRobotEducation/create3_docs) | Useful | Documentation of the Create 3 robot, whose faceplate and cargo bay carry a regular grid of mounting holes. | BSD-style (iRobot) | 2026-09-25 |
| [IRL-CT/mobile_hoverboard_robot_base](https://github.com/IRL-CT/mobile_hoverboard_robot_base) | Useful | Documentation of a low-cost mobile base on hoverboard motors from a Cornell lab: parts list, assembly and software. | MIT | 2026-09-22 |
| [neurobionics/opensourceleg](https://github.com/neurobionics/opensourceleg) | Useful | Software kit for the Open-Source Leg's actuators and sensors. | LGPL-2.1 | 2026-09-16 |
| [unitreerobotics/Qmini](https://github.com/unitreerobotics/Qmini) | Useful | Fully printable biped from Unitree. | CC BY-NC-SA 4.0 | 2025-09-17 |
| [bbokser/sprydrive](https://github.com/bbokser/sprydrive) | Useful | Low-cost actuator with a metal gearbox and printed housing. | MIT | 2021-04-21 |
| [DarrenLevine/TipTapMotor](https://github.com/DarrenLevine/TipTapMotor) | Useful | Small printed actuator with an 8:1 planetary gearbox. | MIT | 2020-02-15 |
| [iRobotSTEM/CreateDocs](https://github.com/iRobotSTEM/CreateDocs) | Context | Documentation of the Create 2 robot, whose faceplate marks safe places to drill. | All rights reserved | 2024-05-02 |

## Assembly and CAD learning

Datasets and models for how parts fit together.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [AutodeskAILab/Fusion360GalleryDataset](https://github.com/AutodeskAILab/Fusion360GalleryDataset) | Core | CAD sequences, assemblies and joints made by Fusion 360 users. | Non-commercial research | 2022-04-23 |
| [AutodeskAILab/JoinABLe](https://github.com/AutodeskAILab/JoinABLe) | Core | Joint prediction between CAD parts. | MIT (code) | 2022-04-22 |
| [yunshengtian/ASAP](https://github.com/yunshengtian/ASAP) | Useful | Assembly sequence planning under gravity. | MIT | 2025-02-13 |
| [yunshengtian/Assemble-Them-All](https://github.com/yunshengtian/Assemble-Them-All) | Useful | Assembly by simulated disassembly, with dataset. | MIT | 2024-03-18 |
| [anniedoris/CAD-Coder](https://github.com/anniedoris/CAD-Coder) | Useful | Image to CadQuery model. | Apache-2.0 | 2025-07-17 |
| [filaPro/cad-recode](https://github.com/filaPro/cad-recode) | Useful | Point cloud to CAD code. | CC BY-NC 4.0 | 2025-11-16 |

## Everyday objects and product data

Data and code for recognising objects and reading their specifications.

| Name | Importance | What it is | Licence | Last commit |
| --- | --- | --- | --- | --- |
| [CreativityBench/CreativityBench](https://github.com/CreativityBench/CreativityBench) | Core | Object, part and affordance knowledge base with tasks. | None found | 2026-05-05 |
| [openrepair/data](https://github.com/openrepair/data) | Useful | Community repair records: 619,873 in the October 2026 update. | CC BY-SA 4.0 | 2026-10-21 |
| [PKU-EPIC/GAPartNet](https://github.com/PKU-EPIC/GAPartNet) | Useful | Part labels on articulated household objects. | CC BY-NC 4.0 | 2024-10-28 |
| [CreativityBench/MM-CreativityBench](https://github.com/CreativityBench/MM-CreativityBench) | Useful | Image version of the same benchmark. | None found | 2026-05-26 |
| [snt-arg/SUFLECA](https://github.com/snt-arg/SUFLECA) | Useful | Aligns CAD models to objects in photos. | Apache-2.0 | 2026-09-29 |

[Back to the index](README.md)
