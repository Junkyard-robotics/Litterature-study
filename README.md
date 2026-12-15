# Junkyard literature study

197 papers, 99 repositories and 27 other sources on designing robots and their mechanics with AI agents. Each has a short description. Last checked on 15 December 2026.

## Contents

- [Literature study](STUDY.md): what the papers say together, and what is missing
- [Repositories](repos.md), with licence and last commit
- [Other sources](resources.md): datasets, parts databases, standards and tools
- [Reusing everyday objects as robot parts](reading-lists/scavenger.md): a reading list by step

| Papers by topic | Covers | Papers | Core |
| --- | --- | --- | --- |
| [Robot design from intent](papers/01-robot-design-from-intent.md) | Text, images or motion in; a robot design out | 15 | 8 |
| [Composition and co-design](papers/02-composition-and-co-design.md) | Combining components, graphs, grammars, system trade-offs | 14 | 6 |
| [Mechanism and linkage synthesis](papers/03-mechanism-and-linkage-synthesis.md) | From a wanted motion to a mechanism and its dimensions | 18 | 7 |
| [Compliant mechanisms, grippers and transmissions](papers/04-compliant-mechanisms-grippers-and-transmissions.md) | Flexures, grippers, variable transmissions | 10 | 3 |
| [CAD generation and assemblies](papers/05-cad-generation-and-assemblies.md) | Parts, interfaces, joints and assembly order | 20 | 6 |
| [Simulation in the loop](papers/06-simulation-in-the-loop.md) | Agents that design, simulate and revise | 9 | 4 |
| [Agent benchmarks and skills](papers/07-agent-benchmarks-and-skills.md) | How good agents are at engineering, and what tools add | 11 | 3 |
| [Design knowledge and rationale](papers/08-design-knowledge-and-rationale.md) | Functions, ontologies, why a choice was made | 6 | 4 |
| [Animal capture and rigging](papers/09-animal-capture-and-rigging.md) | Photo or video to a posable 3D body | 23 | 6 |
| [Animal motion and locomotion](papers/10-animal-motion-and-locomotion.md) | Motion data, imitation, coupled joints | 19 | 7 |
| [Reusing everyday objects](papers/11-reusing-everyday-objects.md) | Repurposing, adapters, design from existing stock | 25 | 9 |
| [Identifying objects and their specs](papers/12-identifying-objects-and-their-specs.md) | Affordances, product data, mass and material | 15 | 4 |
| [Actuators, materials and meshing](papers/13-actuators-materials-and-meshing.md) | Printed-part strength, gearboxes, leg actuators, meshers | 10 | 5 |
| [Adoption and cost](papers/14-adoption-and-cost.md) | Use of AI in coding, and the cost of physical iteration | 2 | 0 |

## Read these first

| Paper | Why |
| --- | --- |
| [ReLink](https://arxiv.org/abs/2506.19657) | Designs linkages from available parts, with open code. |
| [FunCADBench](https://arxiv.org/abs/2610.26861) | Tests whether agents can design mechanisms that work, across 46 families. |
| [LInK](https://arxiv.org/abs/2405.20592) | Finds a linkage by motion, then refines it. |
| [Language to Co-Design (L2D)](https://arxiv.org/abs/2612.06259) | Goes from a prompt to optimised, printed robot parts. |
| [AssemCAD](https://arxiv.org/abs/2607.05123) | Describes interfaces and relations before geometry. |
| [Synergy-Based Quadruped](https://doi.org/10.1038/s42256-025-00988-x) | Couples joints from animal data and walks with four motors. |
| [ecoEDA](https://doi.org/10.1145/3586183.3606745) | Suggests reused components while the designer works. |
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | Shows that agent skills often add little, so each one needs measuring. |

## How it is sorted

By topic, then by importance. Papers are then sorted newest first, and repositories by name.

- **Core:** most important for open robot mechanics.
- **Useful:** a method, dataset or tool to reach for.
- **Context:** background.

## How far each paper was read

- **In full:** 47 papers.
- **Abstract:** 106. The description comes from the abstract.
- **Notes:** 44. Title, authors and link were checked. The description comes from earlier notes, a page about the paper or general knowledge.

Read a paper in full before a decision depends on it.

## Known limits

- Links to sites other than GitHub, arXiv and DOI records were not all reopened.
- Repository licences were read from licence files or READMEs. Licences of model weights and training data were not checked.

## For AI agents

Read [literature.json](literature.json) for every entry in one file. [references.bib](references.bib) has the papers for a reference manager; check author lists before citing, because long ones are shortened.

## Add an entry

1. Run `pip install pyyaml`, then `python scripts/add.py <arXiv, DOI or GitHub link> --topic 03`. It fills in title, authors, year and venue (or licence and last commit), and refuses a source that is already listed. For anything else, add the entry to `data/resources.yaml` by hand.
2. Write the description in your own words in the new entry. It is left empty, and `python scripts/build.py --check` fails until you do.
3. Run `python scripts/build.py`, then commit the data and the rebuilt files together.

## Licence

Code is Apache-2.0 and the list is CC BY 4.0. The works listed keep their own licences.
