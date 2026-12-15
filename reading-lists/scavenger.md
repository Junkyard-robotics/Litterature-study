# Reusing everyday objects as robot parts

The same sources, ordered by the steps of turning an object into a robot part.

## Identify the object

A photo finds the product. Matching it to an exact CAD model is still weak.

- [SUFLECA](https://arxiv.org/abs/2607.15058): Aligns a given CAD model to an object in a single photo (rotation, position and scale), learning geometry-aware features from images with object coordinates and matching them with a geometry-consistent algorithm. Its main results start from CAD models retrieved by another method.
- [ROCA](https://arxiv.org/abs/2112.01988): Retrieves and aligns a CAD model from a single image.
- [snt-arg/SUFLECA](https://github.com/snt-arg/SUFLECA): Aligns CAD models to objects in photos.

## Read its specifications

Product pages carry structured data. Language models can extract the rest, but values need a cross-check.

- [WDC PAVE](https://arxiv.org/abs/2403.02130): Introduces WDC-PAVE, a manually verified benchmark of product offers from 59 schema.org-annotated websites for extracting and normalizing attribute values, and tests GPT-3.5 and GPT-4 with zero-shot and few-shot prompts (example values, similar demonstrations) on direct extraction, extraction with normalization, and normalization alone. GPT-4 beats fine-tuned PLM baselines and is strongest at name expansion and string wrangling.
- [ExtractGPT](https://arxiv.org/abs/2310.12537): Compares prompts for attribute extraction; best average F1 is 85%.
- [Beyond Exact Match](https://arxiv.org/abs/2607.22949): Shows that the scoring method changes results more than the model does, and that labels are noisy.
- [Amazon Berkeley Objects](https://arxiv.org/abs/2110.06199): ABO is a dataset built from Amazon product listings: 147,702 listings with up to 18 metadata attributes, 398,212 catalog images, and 7,953 artist-made 3D models with physically-based materials for household objects. The authors use it to benchmark single-view 3D reconstruction transfer from ShapeNet, spatially-varying material estimation, and multi-view object retrieval.
- [schema.org Product](https://schema.org/Product): Standard fields for weight, size and material on product pages.
- [Google product data rules](https://support.google.com/merchants/answer/6386198): Google Merchant Center rules for the structured data that shops publish on product pages.
- [IKEA-Manual](https://cs.stanford.edu/~rcwang/projects/ikea_manual/): 102 IKEA objects with parts and assembly plans.
- [IKEA Manuals at Work](https://arxiv.org/abs/2411.11409): Links IKEA manuals, 3D parts and assembly videos.

## Rebuild its geometry

Image-to-CAD models are immature. Parametric part libraries are dependable for standard parts.

- [CAD-Coder](https://arxiv.org/abs/2505.14646): Open vision-language model that writes CadQuery from an image of a part.
- [CADCrafter](https://arxiv.org/abs/2504.04753): Recovers CAD command sequences from ordinary photos.
- [gumyr/bd_warehouse](https://github.com/gumyr/bd_warehouse): Parametric fasteners, bearings, gears, threads and pipes for build123d.
- [boltsparts/boltsparts](https://github.com/boltsparts/boltsparts): Open library of standard parts for several CAD programs.
- [cadbuildr/stdlib](https://github.com/cadbuildr/stdlib): Parametric standard parts with named anchors and typed interfaces: screws, bearings, rails, gears, motors, extrusions.
- [FreeCAD/FreeCAD-library](https://github.com/FreeCAD/FreeCAD-library): Community library of parts for FreeCAD.

## Check mass and material

Mass follows from volume and density, so a published weight can be checked against the CAD.

- [image2mass](https://proceedings.mlr.press/v78/standley17a.html): Estimates mass from a product photo, trained on online listings with sizes and weights. Estimating 3D shape first works best.
- [Visual Mass Estimation](https://arxiv.org/abs/2601.20303): Estimates mass from one photo through geometry and material.
- [PhysObjects / PG-VLM](https://arxiv.org/abs/2309.02561): Vision-language model tuned on household objects to judge material, fragility and similar properties.

## Find parts and roles

Short vocabularies attached to parts carry over between objects. Existing ones describe human use.

- [GAPartNet](https://arxiv.org/abs/2211.05272): Labels actionable parts such as hinges, sliders, handles and lids across object categories.
- [PartAfford](https://arxiv.org/abs/2202.13519): Finds which part gives an object its use, with little supervision.
- [3D AffordanceNet](https://arxiv.org/abs/2103.16397): 23,000 shapes labelled with 18 ways people can use them.
- [CreativityBench](https://arxiv.org/abs/2605.02910): CreativityBench builds a knowledge base linking household objects, their parts, physical and state attributes, and the uses they afford, then generates about 14K tasks that require repurposing an object under constraints. Ten LLMs often pick a plausible object but fail to name the right part and mechanism.
- [MM-CreativityBench](https://arxiv.org/abs/2605.26396): A benchmark of 333 interactive tasks in which a model must find which part of which object in a generated scene can serve an unusual purpose, inspecting entities and parts before answering. The authors show models locate the entity far more often than the correct part, and train Qwen3-VL with SFT and DPO (hard-negative trajectories) to double accuracy.

## Connect it

Adapters and add-on mechanisms are the best studied step.

- [FabHacks](https://arxiv.org/abs/2401.15279): FabHacks is a design tool for home 'fixture hacks' built from repurposed household items. Its solver-aided DSL, FabHaL, describes each item by one of eight connector primitive types with compatibility rules, and a physics solver finds the resting configuration under gravity. A 10-person user study compares it with OnShape.
- [AutoConnect](https://doi.org/10.1145/2816795.2818060): Automatically designs a printable connector between two objects.
- [Reprise](https://doi.org/10.1145/2984511.2984512): Tool for designing printable adaptations on existing objects.
- [Encore](https://doi.org/10.1145/2807442.2807498): Three ways to attach printed parts to an existing object: print over, affix, interlock.
- [Robiot](https://doi.org/10.1145/3332165.3347894): Generates printable mechanisms that motorise an everyday object from a short video.
- [Mobiot](https://doi.org/10.1145/3491102.3517645): Generates printed attachments that let everyday objects move around, from a demonstration.
- [Roman](https://arxiv.org/abs/2205.07437): Printed add-ons that let a robot arm use handheld objects, with a magnetic gripper.
- [Romeo](https://arxiv.org/abs/2007.11199): Turns part of a 3D object into a foldable robotic arm.
- [RetroFab](https://doi.org/10.1145/2858036.2858485): Builds a new motorised enclosure around a scanned device.
- [Medley](https://doi.org/10.1145/3173574.3173736): Library of everyday objects to embed in prints, searchable by the material property wanted.
- [iRobotEducation/create3_docs](https://github.com/iRobotEducation/create3_docs): Documentation of the Create 3 robot, whose faceplate and cargo bay carry a regular grid of mounting holes.
- [iRobotSTEM/CreateDocs](https://github.com/iRobotSTEM/CreateDocs): Documentation of the Create 2 robot, whose faceplate marks safe places to drill.

## Search from the need

Stock-constrained design assigns available parts first, then adjusts the geometry.

- [ReLink](https://arxiv.org/abs/2506.19657): ReLink is a framework that generates planar linkages from a discrete inventory of reusable parts (LEGO Technic beams as a stand-in) and runs inverse design with black-box optimization to match a target coupler curve. It also adds a second objective, the CO2 footprint of any new parts, to expose accuracy versus carbon trade-offs.
- [Form Follows Availability](https://doi.org/10.20898/j.iass.2019.202.033): The paper formulates mixed-integer linear programs that design truss structures from a fixed stock of reclaimed bars (assignment, topology and geometry optimisation) and, in a second formulation, design a shared kit of parts from which several different trusses are built. Case studies compare embodied energy and carbon against minimum-weight trusses of new steel.
- [Truss Structures Through Reuse](https://doi.org/10.1016/j.istruc.2018.11.006): Assigns stock elements to a truss, then adjusts the geometry to fit them.
- [Algorithmic Circular Design](https://doi.org/10.35789/fib.proc.0055.2021.cdsymp.p056): Compares algorithms that match a fixed stock of reused elements to a structure, with a timber case study.
- [Found Objects in Construction](https://doi.org/10.1016/j.autcon.2026.106803): Review of 142 publications on assigning irregular found objects to a design. Names six groups of methods and four geometric types of object.
- [Novel Uses in IKEA Hacks](https://doi.org/10.1287/mnsc.2022.4486): Studies more than 3,000 IKEA hacks. Starting from a need led to a new use more often than starting from the product, except for experienced hackers and very modular products.
- [EPFL Structural Xploration Lab, optimum reuse](https://www.epfl.ch/labs/sxl/research/optimum-reuse): Research page on designing structures from a fixed stock of reused elements.

## Suggest while designing

Suggestions work best at the moment a part is chosen.

- [ecoEDA](https://doi.org/10.1145/3586183.3606745): ecoEDA is a plugin for the KiCad schematic editor that checks a library of parts taken from discarded devices and, as the designer places components, offers drop-in or ranked replacements from that library. It also manages the library (which device holds which part) and was evaluated in a user study.
- [Mix&Match](https://arxiv.org/abs/2003.09169): Mixed reality tool to adapt repository models to the physical space.
- [ShapeFindAR](https://arxiv.org/abs/2203.17211): Searches printable models by sketching in place.

## Learn from builds

Documented robots and hacks show which reuse has already worked.

- [Vector-Wangel/XLeRobot](https://github.com/Vector-Wangel/XLeRobot): Two-arm home robot on an IKEA cart, from 660 USD.
- [sigrobotics-uiuc/LeKiwi](https://github.com/sigrobotics-uiuc/LeKiwi): Low-cost mobile base with a standard hole grid.
- [ROMR](https://doi.org/10.1016/j.ohx.2023.e00426): Open mobile robot built from a consumer hoverboard, aluminium profiles, printed parts and off-the-shelf components.
- [IRL-CT/mobile_hoverboard_robot_base](https://github.com/IRL-CT/mobile_hoverboard_robot_base): Documentation of a low-cost mobile base on hoverboard motors from a Cornell lab: parts list, assembly and software.
- [CharlestonRobotics/ChIMP](https://github.com/CharlestonRobotics/ChIMP): Self-balancing robot on hoverboard motors. Replaces LuSeKa/HoverBot, which is deprecated.
- [ODrive hoverboard motor guide](https://docs.odriverobotics.com/v/0.5.5/hoverboard.html): Setup guide for driving standard 6.5 inch hoverboard hub motors, which it gives as 15 pole pairs.
- [AI-Driven Product Repurposing](https://doi.org/10.1017/pds.2025.10207): The paper proposes using a multimodal model (GPT-4o) to list ways a product's components can be combined into precursor structures for new designs, following the Geneplore creativity model. It checks the list against structures extracted from 49 IKEA Hackers redesigns of the LACK side table, which cover most of the AI list but also show structures the AI missed.
- [Learning from IKEA Hacking](https://doi.org/10.1145/1518701.1518768): Interviews with nine people who modify IKEA products and share them online.

## Estimate supply

Repair records hint at what breaks and gets thrown away.

- [openrepair/data](https://github.com/openrepair/data): Community repair records: 619,873 in the October 2026 update.
- [iFixit API](https://www.ifixit.com/api): Teardowns and device pages as data.
- [EU Digital Product Passport](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport_en): Coming rules for product data, furniture later.
- [EEB briefing on Digital Product Passports](https://eeb.org/wp-content/uploads/2026/03/Joint-paper-Everything-you-need-to-know-about-DPPs-March-2026.pdf): March 2026 briefing by environmental groups on what the passports will contain and when.

[Back to the index](../README.md)
