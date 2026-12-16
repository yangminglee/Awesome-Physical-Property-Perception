# Search protocol

All searches used the Semantic Scholar bulk search API (which indexes arXiv, IEEE, Elsevier, Springer, PubMed and agricultural and medical journals), sorted by citation count, keeping at most 2000 results per query. Query strings are in `code/search.py`; scoring rules are in `code/screen.py`. Searches were run on 1 December 2026.

## Round 1: blocks A to F

| Block | Query | From year | Hits | Kept |
|---|---|---|---|---|
| A | stiffness_robot | 2000 | 6240 | 2000 |
| A | friction_robot | 2000 | 2128 | 2000 |
| A | inertia_robot | 2000 | 903 | 903 |
| A | tactile_props | 2005 | 2935 | 2000 |
| A | viscous_robot | 2005 | 3632 | 2000 |
| A | interactive_perc | 2005 | 385 | 385 |
| B | vision_props | 2015 | 6423 | 2000 |
| B | diffsim_sysid | 2015 | 347 | 347 |
| B | audio_props | 2015 | 9599 | 2000 |
| B | intuitive_phys | 2015 | 991 | 991 |
| B | fm_phys | 2021 | 2466 | 2000 |
| C | palpation | 2005 | 1494 | 1494 |
| C | tissue_props | 2005 | 1418 | 1418 |
| C | tumor_tactile | 2005 | 1756 | 1756 |
| D | fruit_firmness | 2008 | 6073 | 2000 |
| D | agri_tactile | 2010 | 416 | 416 |
| E | identifiability | 2000 | 777 | 777 |
| E | uq_est | 2005 | 893 | 893 |
| E | active_explore | 2005 | 13315 | 2000 |
| E | tactile_calib | 2010 | 14600 | 2000 |
| F | surveys | 2010 | 715 | 715 |
| F | datasets | 2015 | 10359 | 2000 |

After removing duplicates: 29,121 candidates.

Selection: each candidate was scored on its title and abstract (a physical-property term, a block-specific context term and an estimation term in the title; penalties for off-topic areas such as the robot's own dynamics, impedance control, actuator design, materials science and human psychophysics; a small bonus for citations and recency). The top papers in each block were kept (A 80, B 50, C 30, D 25, E 30, F 25), and 14 seed papers known in advance were always included. Papers without accessible full text that were not central were replaced by the next accessible ones, and 10 off-topic replacements were removed by hand.

## Round 2: block E redone

Round 1 block E drifted toward identification of the robot's own dynamics. It was redone with queries about error, uncertainty, identifiability and active probing when estimating properties of objects:

| Query | From year | Hits | Kept |
|---|---|---|---|
| obj_uq | 2005 | 21377 | 2000 |
| active_obj | 2005 | 1406 | 1406 |
| ident_obj | 2000 | 3555 | 2000 |
| sim_uq | 2015 | 1381 | 1381 |
| probe_error | 2005 | 4267 | 2000 |

These were pooled with the round 1 block E candidates (13,485 after excluding papers already selected in other blocks), rescored with a block-specific rule, and the top 31 kept. Two undergraduate theses were not included.

## Round 3: block H, recent high-profile anchors

To cover video world models, physics-based 3D Gaussians, tactile and force VLAs, tactile foundation models, VLM physical reasoning, uncertainty in embodied foundation models, real-to-sim and physical-AI surveys, seven queries (from 2023) were run and 41 named papers were picked from their results (`HOT_PICKS` in `code/search.py`).

## Exclusions after coding

Ten papers were removed after coding because they do not estimate properties of objects:

| Paper | Reason |
|---|---|
| One-Step Identification of Robot Physical Dynamic Parameters Considering the Velocity-Load Friction Model (2024) | Robot's own dynamics |
| Dynamic formulation and inertia fast estimation of a 5-DOF hybrid robot (2024) | Robot's own dynamics |
| Damping Ratio Prediction for Redundant Cartesian Impedance-Controlled Robots Using Machine Learning Techniques (2023) | Impedance control |
| Neural Network-Based Active Load-Sensing Scheme and Stiffness Adjustment for Pneumatic Soft Actuators for Minimally Invasive Surgery Support (2023) | Robot's own stiffness |
| Application of a Redundant Haptic Interface in Enhancing Soft-Tissue Stiffness Discrimination (2019) | Haptic interface for humans |
| Magnetic Levitation Haptic Augmentation for Virtual Tissue Stiffness Perception (2018) | Haptic interface for humans |
| Reliable and Enhanced Stiffness Perception in Soft-tissue Telemanipulation (2005) | Haptic interface for humans |
| Multi-Fingered In-Hand Manipulation with Various Object Properties Using Graph Convolutional Networks and Distributed Tactile Sensors (2022) | Properties are given inputs, not estimated |
| Structural Material Property Tailoring Using Deep Neural Networks (2019) | Unrelated to object properties |
| The BODY-Q: A Patient-Reported Outcome Instrument for Weight Loss and Body Contouring Treatments (2016) | Unrelated to object properties |

Final library: 253 papers (A 65, B 43, C 25, D 24, E 31, F 24, H 41).
