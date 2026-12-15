# Literature study

What the papers in this repository say together. Most were read as abstracts only. The [index](README.md) shows how far each one was read. Most arXiv links are preprints.

## Main findings

1. Generating a robot body is no longer the hard part. Choosing the mechanism, and proving that the parts work together, still is.
2. Finding a mechanism from a motion is well studied for flat linkages with one motor. It is thin for spatial, compliant and geared mechanisms.
3. Agents design better when an engineering tool judges their work. Extra instructions alone help little.
4. Nobody offers an open set of everyday objects described by where they can be mounted.

## Mechanisms

**Search by motion has strong foundations.** Older graphics work already went from a motion to a mechanism: [Zhu 2012](https://doi.org/10.1145/2366145.2366146) picks standard mechanisms for a toy, [Coros 2013](https://doi.org/10.1145/2461912.2461953) sizes linkages and gears from sketched curves, and [Ceylan 2013](https://doi.org/10.1145/2508363.2508400) starts from motion capture. Newer work relies on scale. [LINKS](https://arxiv.org/abs/2208.14567) supplies 100 million linkages, and [LInK](https://arxiv.org/abs/2405.20592) retrieves candidates from a subset of 10 million and then optimises them. [MechaFormer](https://arxiv.org/abs/2508.09005) skips retrieval and writes the mechanism directly.

**Coverage is narrow.** These datasets hold planar linkages with one degree of freedom. Cams, flexures, belts and spatial mechanisms are mostly missing. [INGRID](https://arxiv.org/abs/2509.03842) (preprint) covers parallel mechanisms, and [Megaro 2017](https://doi.org/10.1145/3072959.3073636) covers compliant ones.

**A benchmark now exists.** [FunCADBench](https://arxiv.org/abs/2610.26861) (preprint, October 2026) asks agents for mechanisms that must work in simulation, across 46 families. It can show whether a design tool or library helps.

## Composition and the design loop

**Three groups arrived at typed interfaces.** [AssemCAD](https://arxiv.org/abs/2607.05123) describes an assembly formally before drawing it. [ArtiCAD](https://arxiv.org/abs/2604.10992) decides joints through explicit connectors. [MobileCopilot](https://arxiv.org/abs/2611.38523) puts the checks in a compiler and reports 42 to 50 points higher execution success than writing ROS and Gazebo files directly, judged against the behaviour in the agent's own program. All three are 2026 preprints.

**Selecting components has its own methods.** [Censi 2015](https://arxiv.org/abs/1512.08055) gives the theory of trading functions against resources. [Wilhelm 2025](https://arxiv.org/abs/2505.11624) applies a related idea to choosing compatible parts from a large catalogue. [Wilhelm 2026](https://arxiv.org/abs/2609.33423) has a language model write the engineering model, which a person can inspect, and a solver optimise it.

**Closing the loop works.** The first demonstration used [simple trusses](https://arxiv.org/abs/2404.17525). A November 2026 preprint handles [more than a thousand CAD parameters](https://arxiv.org/abs/2611.26003) with nonlinear simulation, and re-checks an earlier design in a higher-fidelity model of the full deployment. [MechCraft](https://arxiv.org/abs/2612.10499) found that measuring the geometry was what helped agents most.

**Simulation still misleads.** In [RoboBuilder](https://arxiv.org/abs/2611.23855), 135 robots were built. With public part data, none of 15 simulated passes held in reality. After the agent fitted its simulator to measurements and videos, 66% (57 of 86) did. This suggests physical test records remain valuable however good the models become.

**Tools must prove their worth.** In [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401), agent skills raised the average pass rate in software tasks only from 76.6% to 76.9%. Of 98 skills, 92 showed no detectable effect, 4 helped clearly (up to 17.7 points) and 2 hurt (down to 17.0 points). This is a software result, but it supports measuring any agent tool with and without it.

## Animal motion

**Video to a moving skeleton is improving fast.** [ORMA](https://arxiv.org/abs/2609.37986) needs no training and separates shape from pose. [MoCapAnything V2](https://arxiv.org/abs/2604.28130) predicts joint rotations for any skeleton. ORMA is limited to quadrupeds. The full texts of both show no results on insects or spiders.

**Fewer motors is a documented option.** [Stella 2025](https://doi.org/10.1038/s42256-025-00988-x) turns coordination patterns measured in animals into mechanical couplings, and the robot needs four motors. [Moro 2013](https://doi.org/10.1007/s00422-013-0551-9) reduces the walk, trot and gallop of one horse to four patterns per gait. [Liu 2020](https://doi.org/10.1115/1.4045689) couples hip and knee with a six-bar linkage. These are partial answers: none goes from a video of any animal to a chosen mechanism.

**Data is the constraint.** The best measured sets ([3DDogs](https://arxiv.org/abs/2406.14412), [PFERD](https://doi.org/10.1038/s41597-024-03312-1)) are released for non-commercial research only, according to their data pages. Larger sets such as [Kirin's AiM3D](https://arxiv.org/abs/2609.01823) hold reconstructed motion, not measurements.

## Reusing everyday objects

The [reading list](reading-lists/scavenger.md) orders these sources by step.

**Designing from stock is studied for structures, and little for mechanisms.** [ReLink](https://arxiv.org/abs/2506.19657), from ETH Zurich, designs linkages from an inventory of available parts (LEGO Technic beams in its demonstration) and lets the optimiser add new parts at a carbon cost, so accuracy is weighed against CO2. Its authors say they know of no earlier method for reusing parts in mechanisms. Its code is open. [Brütting 2019](https://doi.org/10.20898/j.iass.2019.202.033) designs steel trusses from a stock of reclaimed elements, and in tests it cut embodied energy and carbon by 36% to 64% against new steel. A [2026 review](https://doi.org/10.1016/j.autcon.2026.106803) reviews 142 publications on assigning irregular found objects to a design, all in construction (number from its abstract).

**Starting from the need finds more new uses.** [Chan and Lim 2023](https://doi.org/10.1287/mnsc.2022.4486) studied user hacks of IKEA products (from the abstract; the full text could not be obtained). Hackers who began with a problem gave a product a new function more often than those who began with the product. Experienced hackers and very modular products were exceptions.

**Suggestions can live inside the design tool.** [ecoEDA](https://doi.org/10.1145/3586183.3606745) proposes salvaged electronic components while the designer draws a circuit. No equivalent for mechanical parts was found.

**Adapters are the best studied step.** [Robiot](https://doi.org/10.1145/3332165.3347894) motorises an object from a short video, [Mobiot](https://doi.org/10.1145/3491102.3517645) makes objects move around, and [FabHacks](https://arxiv.org/abs/2401.15279) joins household items through typed connectors. [Roman](https://arxiv.org/abs/2205.07437) adds printed parts so that a robot arm can use handheld tools.

**Models should not decide roles alone.** [CreativityBench](https://arxiv.org/abs/2605.02910) and its [image version](https://arxiv.org/abs/2605.26396) find that models often name a plausible object but miss the part or property that makes it work. Labels on parts help: [GAPartNet](https://arxiv.org/abs/2211.05272) defines nine part classes across 27 object categories (from its abstract). Those classes cover how people handle objects, so roles in a robot need their own list.

**Product pages beat photos.** Language models extract product attributes with F1 scores of [91%](https://arxiv.org/abs/2403.02130) (full text, with ten example values and ten demonstrations in the prompt) and [85%](https://arxiv.org/abs/2310.12537) (abstract only) in two studies. Matching photos to CAD models is weaker: [SUFLECA](https://arxiv.org/abs/2607.15058) aligns a given CAD model to a photo with 42.6% instance accuracy on ScanNet25k, above the strongest zero-shot baseline, but its own zero-shot retrieval of the right CAD model reaches only 5.5%.

**Mass can be checked.** [image2mass](https://proceedings.mlr.press/v78/standley17a.html) estimates weight from a photo and does best when it estimates 3D shape first. The same link between volume, density and mass lets a published weight be checked against a CAD model.

## What is missing

| Gap | Nearest work |
| --- | --- |
| Search by motion across linkages, cams, gears and flexures | LInK, planar linkages only |
| Animal video to a chosen, sized mechanism | Stella 2025, Ceylan 2013 |
| Open data on the mounting points of everyday objects | FabHacks, ReLink |
| A vocabulary of robot roles for object parts | CreativityBench, GAPartNet (human use) |
| First-try physical success over many robots | RoboBuilder, one obstacle course |
| Strength and fatigue data for printed joints | Martins 2024, test samples only |

Each gap means "not found in this search", not "does not exist".
