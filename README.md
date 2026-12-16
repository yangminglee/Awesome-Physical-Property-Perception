# Awesome Physical Property Perception [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of 253 papers on how robots and AI models perceive stiffness, mass, friction and other physical properties, from tactile sensing and interactive perception to video world models, vision-language models, digital twins and tactile vision-language-action (VLA) models. Each paper is coded for how it observes the object, what it estimates, how it checks the estimate and whether it reports uncertainty.

The list accompanies the survey **Seeing Is Not Feeling: Identifiability and Uncertainty of Physical Properties for World Models and Embodied AI** (Yangming Lee, Rochester Institute of Technology; under review, preprint link coming soon).

## The argument in one figure

<p align="center"><img src="assets/i2i_framework.png" width="520" alt="Intervene-to-Identify causal graph"></p>

**Intervene-to-Identify (I2I)** treats every method on this list as identifying latent physical parameters from data.

- **Looking is not enough.** From passive video, stiffness, damping and mass are fixed only up to a common scale. More pixels or more text cannot remove the ambiguity; only a prior can hide it.
- **One known force fixes the scale.** Pressing, pushing or weighing makes the parameters identifiable, and the chosen action sets the best achievable error.
- **Some errors never average out.** Contact geometry, force and position timing, calibration and model mismatch bias the estimate in ways more data does not shrink. A 5 ms delay between force and position can halve an estimated damping.

What the field reports today, from the abstracts of the 192 papers that estimate a property:

- 25 of 192 (13%) report any uncertainty.
- 20 of 192 (10%) check the estimate against a reference instrument such as a durometer, testing machine or force sensor.
- 49 of 192 (26%) only classify the property instead of measuring it.

<p align="center"><img src="assets/what_each_family_reports.png" width="640" alt="What each method family reports"></p>

## Contents

- [Five open questions](#five-open-questions)
  - [Q1: Can world models learn physics from video?](#q1-can-world-models-learn-physics-from-video)
  - [Q2: Can large models reason about physical properties?](#q2-can-large-models-reason-about-physical-properties)
  - [Q3: Are digital twins physically faithful?](#q3-are-digital-twins-physically-faithful)
  - [Q4: Do vision-language-action models need touch?](#q4-do-vision-language-action-models-need-touch)
  - [Q5: How certain are robots about physical parameters?](#q5-how-certain-are-robots-about-physical-parameters)
- [Papers by method](#papers-by-method)
  - [Passive estimation](#passive-estimation)
  - [World models, VLMs and digital twins](#world-models-vlms-and-digital-twins)
  - [Tactile VLAs and tactile foundation models](#tactile-vlas-and-tactile-foundation-models)
  - [Interactive estimation](#interactive-estimation)
  - [Uncertainty and active probing](#uncertainty-and-active-probing)
- [Surveys](#surveys)
- [Other related work](#other-related-work)
- [Data and code](#data-and-code)
- [Citation](#citation)

Tags after each paper: how it observes the object (`passive`, `interactive`, `interactive+passive`), which properties it targets, and whether its abstract reports uncertainty or an instrument ground truth. Contributions are welcome: open an issue or pull request with the paper and its tags.

## Five open questions

### Q1: Can world models learn physics from video?

- [Aligning Perception, Reasoning, Modeling and Interaction: A Survey on Physical AI](https://doi.org/10.1109/tpami.2026.3703038). IEEE Transactions on Pattern Analysis and Machine Intelligence 2026.
- [Do generative video models understand physical principles?](https://doi.org/10.1109/wacv61042.2026.00099). WACV 2026.
- [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949). arXiv 2026.
- [PhysReal: Learning Real-World Deformable Object Physics via Hybrid Constitutive Modeling](https://arxiv.org/abs/2609.07532). arXiv 2026. `interactive+passive` `stiffness` `other property`
- [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732). arXiv 2025.
- [A Survey: Learning Embodied Intelligence from Physical Simulators and World Models](https://arxiv.org/abs/2507.00917). arXiv 2025.
- [Compositional Physical Reasoning of Objects and Events From Videos](https://doi.org/10.1109/tpami.2025.3574322). IEEE Transactions on Pattern Analysis and Machine Intelligence 2025. `passive` `mass` `other property`
- [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575). arXiv 2025. `passive` `other property`
- [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983). ICML 2025. `interactive+passive` `other property`
- [How Far is Video Generation from World Model: A Physical Law Perspective](https://arxiv.org/abs/2411.02385). ICML 2025. `passive` `other property`
- [Inferring Dynamic Physical Properties from Video Foundation Models](https://arxiv.org/abs/2510.02311). arXiv 2025. `passive` `viscosity` `friction` `other property`
- [IntPhys 2: Benchmarking Intuitive Physics Understanding In Complex Synthetic Environments](https://arxiv.org/abs/2506.09849). arXiv 2025. `other property`
- [Particle-Grid Neural Dynamics for Learning Deformable Object Models from RGB-D Videos](https://doi.org/10.15607/rss.2025.xxi.036). RSS 2025. `interactive+passive` `other property`
- [RoboScape: Physics-informed Embodied World Model](https://doi.org/10.52202/085713-2138). NeurIPS 2025. `passive` `other property`
- [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985). arXiv 2025. `passive` `other property`
- [VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness](https://arxiv.org/abs/2503.21755). arXiv 2025.
- [Video models are zero-shot learners and reasoners](https://arxiv.org/abs/2509.20328). arXiv 2025. `passive` `other property`
- [VideoPhy: Evaluating Physical Commonsense for Video Generation](https://arxiv.org/abs/2406.03520). ICLR 2025.
- [World Simulation with Video Foundation Models for Physical AI](https://arxiv.org/abs/2511.00062). arXiv 2025.
- [ContPhy: Continuum Physical Concept Learning and Reasoning from Videos](https://arxiv.org/abs/2402.06119). ICML 2024. `passive` `mass` `other property`
- [PhysDreamer: Physics-Based Interaction with 3D Objects via Video Generation](https://doi.org/10.1007/978-3-031-72627-9_22). ECCV 2024. `passive` `stiffness`
- [PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation](https://doi.org/10.1007/978-3-031-73007-8_21). ECCV 2024. `passive` `mass` `friction` `other property`
- [Towards World Simulator: Crafting Physical Commonsense-Based Benchmark for Video Generation](https://arxiv.org/abs/2410.05363). arXiv 2024.
- [PAC-NeRF: Physics Augmented Continuum Neural Radiance Fields for Geometry-Agnostic System Identification](https://arxiv.org/abs/2303.05512). ICLR 2023. `passive` `stiffness` `viscosity` `other property`
- [Physion++: Evaluating Physical Scene Understanding that Requires Online Inference of Different Physical Properties](https://doi.org/10.52202/075280-2929). NeurIPS 2023. `mass` `friction` `stiffness` `other property`
- [ComPhy: Compositional Physical Reasoning of Objects and Events from Videos](https://arxiv.org/abs/2205.01089). ICLR 2022. `passive` `mass` `other property`
- [gradSim: Differentiable simulation for system identification and visuomotor control](https://arxiv.org/abs/2104.02646). arXiv 2021. `passive` `mass` `friction` `stiffness`
- [Learning to Identify Physical Parameters from Video Using Differentiable Physics](https://doi.org/10.1007/978-3-030-71278-5_4). Pattern Recognition 2021. `interactive+passive` `mass` `friction`
- [Physion: Evaluating Physical Prediction from Vision in Humans and Machines](https://arxiv.org/abs/2106.08261). NeurIPS 2021. `other property`
- [Physics-as-Inverse-Graphics: Unsupervised Physical Parameter Estimation from Video](https://arxiv.org/abs/1905.11169). ICLR 2020. `passive` `other property`
- [Self-Supervised Learning of State Estimation for Manipulating Deformable Linear Objects](https://doi.org/10.1109/lra.2020.2969931). IEEE Robotics and Automation Letters 2020. `passive` `other property`
- [Galileo: Perceiving Physical Object Properties by Integrating a Physics Engine with Deep Learning](https://www.semanticscholar.org/paper/74a6c2b6408fb1a14664b08c018fefa6aee22dc7). NeurIPS 2015. `passive` `mass` `friction` `reports uncertainty`

### Q2: Can large models reason about physical properties?

- [RFW-S: Everyday Deformable Objects with Independent Simulation Verification](https://arxiv.org/abs/2611.23056). arXiv 2026. `stiffness` `other property`
- [SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction](https://arxiv.org/abs/2611.26994). arXiv 2026. `passive` `other property` `reports uncertainty`
- [SiPhy: Single-Image Physical Property Reasoning](https://doi.org/10.1007/978-3-032-37520-9_1). ECCV 2026. `passive` `mass` `stiffness` `other property`
- [TouchBench: Can Vision-Language Models Feel Invisible Physical Properties?](https://arxiv.org/abs/2611.26883). arXiv 2026. `interactive+passive` `stiffness` `other property`
- [A Shortcut-aware Video-QA Benchmark for Physical Understanding via Minimal Video Pairs](https://arxiv.org/abs/2506.09987). Transactions on Machine Learning Research 2025. `other property`
- [CausalVQA: A Physically Grounded Causal Reasoning Benchmark for Video Models](https://arxiv.org/abs/2506.09943). arXiv 2025. `other property`
- [Cosmos-Reason1: From Physical Common Sense To Embodied Reasoning](https://arxiv.org/abs/2503.15558). arXiv 2025. `passive` `other property`
- [GaussianProperty: Integrating Physical Properties to 3D Gaussians with LMMs](https://doi.org/10.1109/iccv51701.2025.00679). ICCV 2025. `passive` `material class` `other property`
- [GraspCoT: Integrating Physical Property Reasoning for 6-DoF Grasping Under Flexible Language Instructions](https://doi.org/10.1109/iccv51701.2025.00944). ICCV 2025. `passive` `other property`
- [Inferring Dynamic Physical Properties from Video Foundation Models](https://arxiv.org/abs/2510.02311). arXiv 2025. `passive` `viscosity` `friction` `other property`
- [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://arxiv.org/abs/2501.16411). ICLR 2025. `other property` `mass`
- [PhysGS: Bayesian-Inferred Gaussian Splatting for Physical Property Estimation](https://arxiv.org/abs/2511.18570). CVPR 2025. `passive` `mass` `stiffness` `friction` `material class` `reports uncertainty`
- [Robotic Perception with a Large Tactile-Vision-Language Model for Physical Property Inference](https://doi.org/10.1007/978-3-032-09427-8_14). AI Enabled Robotic Loco-Manipulation 2025. `interactive+passive` `other property`
- [A Touch, Vision, and Language Dataset for Multimodal Alignment](https://arxiv.org/abs/2402.13232). ICML 2024. `interactive+passive` `material class` `other property`
- [ContPhy: Continuum Physical Concept Learning and Reasoning from Videos](https://arxiv.org/abs/2402.06119). ICML 2024. `passive` `mass` `other property`
- [DeliGrasp: Inferring Object Properties with LLMs for Adaptive Grasp Policies](https://arxiv.org/abs/2403.07832). CoRL 2024. `passive` `mass` `friction` `stiffness`
- [LLMPhy: Parameter-Identifiable Physical Reasoning Combining Large Language Models and Physics Engines](https://arxiv.org/abs/2411.08027). arXiv 2024. `passive` `mass` `friction`
- [Octopi: Object Property Reasoning with Large Tactile-Language Models](https://doi.org/10.15607/rss.2024.xx.066). RSS 2024. `interactive+passive` `stiffness` `other property`
- [Physically Grounded Vision-Language Models for Robotic Manipulation](https://doi.org/10.1109/icra57147.2024.10610090). ICRA 2024. `passive` `material class` `other property`
- [Large Language Models for Robotics: A Survey](https://arxiv.org/abs/2311.07226). arXiv 2023.

### Q3: Are digital twins physically faithful?

- [DLO-Lab: Benchmarking Deformable Linear Object Manipulations with Differentiable Physics](https://arxiv.org/abs/2606.04206). arXiv 2026.
- [Force–Vision Multimodal Measurement of Model-Equivalent Elastic Parameters for Soft Tissue Modeling](https://doi.org/10.3390/biomimetics11100691). Biomimetics 2026. `interactive+passive` `stiffness`
- [MonoPhysics: Estimating Geometry, Appearance, and Physical Parameters from Monocular Videos](https://arxiv.org/abs/2605.30320). arXiv 2026. `passive` `stiffness`
- [PhysReal: Learning Real-World Deformable Object Physics via Hybrid Constitutive Modeling](https://arxiv.org/abs/2609.07532). arXiv 2026. `interactive+passive` `stiffness` `other property`
- [RFW-S: Everyday Deformable Objects with Independent Simulation Verification](https://arxiv.org/abs/2611.23056). arXiv 2026. `stiffness` `other property`
- [Sling2Sim2Real: One-Shot Elastic System Identification for Non-Destructive Slingshot Policy Learning](https://doi.org/10.1109/iros61738.2026.11776593). IROS 2026. `interactive` `stiffness` `reports uncertainty`
- [A Survey: Learning Embodied Intelligence from Physical Simulators and World Models](https://arxiv.org/abs/2507.00917). arXiv 2025.
- [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575). arXiv 2025. `passive` `other property`
- [Differentiable Simulation of Soft Robots with Frictional Contacts](https://doi.org/10.1109/robosoft63089.2025.11020844). RoboSoft 2025. `passive` `stiffness` `friction`
- [Estimating Deformable-Rigid Contact Interactions for a Deformable Tool via Learning and Model-Based Optimization](https://doi.org/10.1109/lra.2025.3573573). IEEE Robotics and Automation Letters 2025. `interactive` `friction` `other property`
- [Learning Object Properties Using Robot Proprioception via Differentiable Robot-Object Interaction](https://doi.org/10.1109/icra55743.2025.11127955). ICRA 2025. `interactive` `mass` `stiffness`
- [Particle-Grid Neural Dynamics for Learning Deformable Object Models from RGB-D Videos](https://doi.org/10.15607/rss.2025.xxi.036). RSS 2025. `interactive+passive` `other property`
- [PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos](https://doi.org/10.1109/iccv51701.2025.00678). ICCV 2025. `interactive+passive` `stiffness` `other property`
- [Real-to-Sim Parameter Learning for Deformable Packages Using High-Fidelity Simulators for Robotic Manipulation](https://doi.org/10.1115/detc2025-168666). CIE 2025. `interactive+passive` `stiffness` `friction` `other property`
- [RoboScape: Physics-informed Embodied World Model](https://doi.org/10.52202/085713-2138). NeurIPS 2025. `passive` `other property`
- [TacSL: A Library for Visuotactile Sensor Simulation and Learning](https://doi.org/10.1109/tro.2025.3547267). IEEE Transactions on Robotics 2025.
- [Vibration-Based Signal Regression for Estimating Tumour Stiffness Using a Capsule Robot](https://doi.org/10.1109/icac65379.2025.11196738). ICAC 2025. `interactive` `stiffness` `instrument ground truth`
- [World Simulation with Video Foundation Models for Physical AI](https://arxiv.org/abs/2511.00062). arXiv 2025.
- [LLMPhy: Parameter-Identifiable Physical Reasoning Combining Large Language Models and Physics Engines](https://arxiv.org/abs/2411.08027). arXiv 2024. `passive` `mass` `friction`
- [PhysDreamer: Physics-Based Interaction with 3D Objects via Video Generation](https://doi.org/10.1007/978-3-031-72627-9_22). ECCV 2024. `passive` `stiffness`
- [PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics](https://doi.org/10.1109/cvpr52733.2024.00420). CVPR 2024. `passive` `stiffness` `viscosity` `other property`
- [PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation](https://doi.org/10.1007/978-3-031-73007-8_21). ECCV 2024. `passive` `mass` `friction` `other property`
- [Reconciling Reality through Simulation: A Real-to-Sim-to-Real Approach for Robust Manipulation](https://doi.org/10.15607/rss.2024.xx.015). RSS 2024.
- [VR-GS: A Physical Dynamics-Aware Interactive Gaussian Splatting System in Virtual Reality](https://doi.org/10.1145/3641519.3657448). SIGGRAPH 2024. `passive` `stiffness`
- [PAC-NeRF: Physics Augmented Continuum Neural Radiance Fields for Geometry-Agnostic System Identification](https://arxiv.org/abs/2303.05512). ICLR 2023. `passive` `stiffness` `viscosity` `other property`
- [A Bayesian Treatment of Real-to-Sim for Deformable Object Manipulation](https://doi.org/10.1109/lra.2022.3157377). IEEE Robotics and Automation Letters 2022. `interactive+passive` `stiffness` `friction` `other property` `reports uncertainty`
- [DiffCloth: Differentiable Cloth Simulation with Dry Frictional Contact](https://doi.org/10.1145/3527660). ACM Transactions on Graphics 2022. `passive` `friction` `stiffness`
- [gradSim: Differentiable simulation for system identification and visuomotor control](https://arxiv.org/abs/2104.02646). arXiv 2021. `passive` `mass` `friction` `stiffness`
- [Learning Material Parameters and Hydrodynamics of Soft Robotic Fish via Differentiable Simulation](https://doi.org/10.48550/arxiv.2109.14855). arXiv 2021. `interactive` `stiffness`
- [Inferring the Material Properties of Granular Media for Robotic Tasks](https://doi.org/10.1109/icra40945.2020.9197063). ICRA 2020. `interactive+passive` `friction` `other property` `reports uncertainty`
- [Physics-as-Inverse-Graphics: Unsupervised Physical Parameter Estimation from Video](https://arxiv.org/abs/1905.11169). ICLR 2020. `passive` `other property`

### Q4: Do vision-language-action models need touch?

- [Explorative Grasping Referred Objects With Weak Stiffness via Vision-Language-Tactile Fusion](https://doi.org/10.1109/tie.2026.3658641). IEEE Transactions on Industrial Electronics 2026. `interactive+passive` `stiffness`
- [FTP-1: A Generalist Foundation Tactile Policy Across Tactile Sensors for Contact-Rich Manipulation](https://arxiv.org/abs/2606.13102). arXiv 2026.
- [Multi-Modal Non-Prehensile Estimation of Physical Parameters via Press-and-Pull Tipping](https://arxiv.org/abs/2609.33138). arXiv 2026. `interactive` `mass` `friction` `other property`
- [OmniVTLA: Vision-Tactile-Language-Action Models With Semantic-Aligned Tactile Sensing](https://doi.org/10.1109/lra.2026.3710060). IEEE Robotics and Automation Letters 2026. `interactive` `material class` `other property`
- [PhyPush: One Push is All You Need for Sensorless Physical Property Estimation with Physics-Guided Transformers](https://doi.org/10.1109/iros61738.2026.11777608). IROS 2026. `interactive` `mass` `friction`
- [TacVLA: Contact-Aware Tactile Fusion for Robust Vision-Language-Action Manipulation](https://doi.org/10.1109/iros61738.2026.11776873). IROS 2026.
- [TouchBench: Can Vision-Language Models Feel Invisible Physical Properties?](https://arxiv.org/abs/2611.26883). arXiv 2026. `interactive+passive` `stiffness` `other property`
- [Visuo-tactile physical-state fusion and stage-aware closed-loop control for manipulating containers with unknown internal payloads in resource-recovery scenarios](https://doi.org/10.1007/s44443-026-01376-0). Journal of King Saud University Computer and Information Sciences 2026. `interactive+passive` `mass` `reports uncertainty`
- [VTLA: Vision-Tactile-Language-Action Model with Preference Learning for Insertion Manipulation](https://doi.org/10.1016/j.birob.2026.100333). Biomimetic Intelligence and Robotics 2026.
- [Aligning Cyber Space With Physical World: A Comprehensive Survey on Embodied AI](https://doi.org/10.1109/tmech.2025.3574943). IEEE/ASME Transactions on Mechatronics 2025.
- [Beyond Sight: Finetuning Generalist Robot Policies with Heterogeneous Sensors via Language Grounding](https://doi.org/10.1109/icra55743.2025.11127987). ICRA 2025.
- [DartBot: Overhand Throwing of Deformable Objects With Tactile Sensing and Reinforcement Learning](https://doi.org/10.1109/tase.2025.3556875). IEEE Transactions on Automation Science and Engineering 2025. `interactive` `mass` `other property`
- [ForceVLA: Enhancing VLA Models with a Force-aware MoE for Contact-rich Manipulation](https://doi.org/10.52202/085713-3124). NeurIPS 2025.
- [Robotic Perception with a Large Tactile-Vision-Language Model for Physical Property Inference](https://doi.org/10.1007/978-3-032-09427-8_14). AI Enabled Robotic Loco-Manipulation 2025. `interactive+passive` `other property`
- [T-TD3: A Reinforcement Learning Framework for Stable Grasping of Deformable Objects Using Tactile Prior](https://doi.org/10.1109/tase.2024.3440047). IEEE Transactions on Automation Science and Engineering 2025. `interactive` `other property`
- [TA-VLA: Elucidating the Design Space of Torque-aware Vision-Language-Action Models](https://arxiv.org/abs/2509.07962). arXiv 2025.
- [Tactile-VLA: Unlocking Vision-Language-Action Model's Physical Knowledge for Tactile Generalization](https://doi.org/10.48550/arxiv.2507.09160). arXiv 2025.
- [Universal Visuo-Tactile Video Understanding for Embodied Interaction](https://doi.org/10.52202/085713-4259). NeurIPS 2025. `interactive+passive` `stiffness` `friction` `other property`
- [VLA-Touch: Enhancing Vision-Language-Action Models with Dual-Level Tactile Feedback](https://arxiv.org/abs/2507.17294). arXiv 2025.
- [A comprehensive review of robot intelligent grasping based on tactile perception](https://doi.org/10.1016/j.rcim.2024.102792). Robotics and Computer-Integrated Manufacturing 2024.
- [SPEVA: Stiffness Prediction from Environmental Visual Variation for Autonomous Robot-Assisted Soft Tissue Manipulation](https://doi.org/10.1109/isbi56570.2024.10635411). ISBI 2024. `interactive+passive` `stiffness`
- [Tactile Feedback in Robot‐Assisted Minimally Invasive Surgery: A Systematic Review](https://doi.org/10.1002/rcs.70019). The International Journal of Medical Robotics and Computer Assisted Surgery 2024.
- [Dexterity from Touch: Self-Supervised Pre-Training of Tactile Representations with Robotic Play](https://arxiv.org/abs/2303.12076). CoRL 2023.
- [Visual–tactile fusion object classification method based on adaptive feature weighting](https://doi.org/10.1177/17298806231191947). International Journal of Advanced Robotic Systems 2023. `interactive+passive` `material class` `other property`
- [A Review of Tactile Information: Perception and Action Through Touch](https://doi.org/10.1109/tro.2020.3003230). IEEE Transactions on Robotics 2020.
- [Active Clothing Material Perception Using Tactile Sensing and Deep Learning](https://doi.org/10.1109/icra.2018.8461164). ICRA 2018. `interactive+passive` `stiffness` `other property` `material class`
- [Inferring Object Properties from Incidental Contact with a Tactile Sensing Forearm](https://doi.org/10.1142/s0219843617500244). International Journal of Humanoid Robotics 2018. `interactive` `stiffness` `other property`
- [Multimodal Material identification through recursive tactile sensing](https://doi.org/10.1016/j.robot.2018.05.003). Robotics and Autonomous Systems 2018. `interactive` `material class`
- [Robotic Tactile Perception of Object Properties: A Review](https://doi.org/10.1016/j.mechatronics.2017.11.002). Mechatronics 2017.
- [Shape-independent hardness estimation using deep learning and a GelSight tactile sensor](https://doi.org/10.1109/icra.2017.7989116). ICRA 2017. `interactive` `stiffness` `instrument ground truth`
- [Tactile-based manipulation of deformable objects with dynamic center of mass](https://doi.org/10.1109/humanoids.2016.7803358). Humanoids 2016. `interactive` `mass` `stiffness` `other property`
- [Tactile sensing in dexterous robot hands - Review](https://doi.org/10.1016/j.robot.2015.07.015). Robotics and Autonomous Systems 2015.
- [Object texture recognition by dynamic tactile sensing using active exploration](https://doi.org/10.1109/roman.2012.6343766). IEEE RO-MAN: The 21st IEEE International Symposium on Robot and Human Interactive Communication 2012. `interactive` `other property`
- [Surface material recognition through haptic exploration using an intelligent contact sensing finger](https://doi.org/10.1109/iros.2012.6385815). IROS 2012. `interactive` `friction` `material class`

### Q5: How certain are robots about physical parameters?

- [Autonomous Robotic Tissue Palpation and Abnormalities Characterisation via Ergodic Exploration](https://doi.org/10.1109/lra.2026.3673907). IEEE Robotics and Automation Letters 2026. `interactive` `stiffness` `viscosity` `reports uncertainty`
- [Before the Tipping Point: Force-Guided Active Perception for Shape-Agnostic Estimation of 3D Centers of Mass](https://arxiv.org/abs/2609.12894). arXiv 2026. `interactive` `mass`
- [Posterior-Driven Heuristic Support Adaptation in a Probabilistic Treatment of Real2Sim2Real for Vision-Driven Deformable Linear Object Manipulation](https://doi.org/10.1109/tase.2026.3732923). IEEE Transactions on Automation Science and Engineering 2026. `interactive+passive` `stiffness` `reports uncertainty`
- [SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction](https://arxiv.org/abs/2611.26994). arXiv 2026. `passive` `other property` `reports uncertainty`
- [Investigating Active Sampling for Hardness Classification with Vision-Based Tactile Sensors](https://arxiv.org/abs/2505.13231). arXiv 2025. `interactive` `stiffness` `reports uncertainty`
- [Learning Active Tactile Perception Through Belief-Space Control](https://doi.org/10.1109/icra55743.2025.11127425). ICRA 2025. `interactive` `mass` `other property` `reports uncertainty`
- [Learning to Double Guess: An Active Perception Approach for Estimating the Center of Mass of Arbitrary Objects](https://doi.org/10.1109/icra55743.2025.11127607). ICRA 2025. `interactive` `mass` `reports uncertainty`
- [PhysGS: Bayesian-Inferred Gaussian Splatting for Physical Property Estimation](https://arxiv.org/abs/2511.18570). CVPR 2025. `passive` `mass` `stiffness` `friction` `material class` `reports uncertainty`
- [Predictive Visuo-Tactile Interactive Perception Framework for Object Properties Inference](https://doi.org/10.1109/tro.2025.3531816). IEEE Transactions on Robotics 2025. `interactive+passive` `stiffness` `mass` `friction` `other property` `reports uncertainty`
- [A geometric characterization of observability in inertial parameter identification](https://doi.org/10.1177/02783649241258215). The International Journal of Robotics Research 2024. `mass`
- [Interactive Learning of Physical Object Properties Through Robot Manipulation and Database of Object Measurements](https://doi.org/10.1109/iros58592.2024.10802249). IROS 2024. `interactive` `material class` `mass` `stiffness` `other property` `reports uncertainty`
- [Learning-based object's stiffness and shape estimation with confidence level in multi-fingered hand grasping](https://doi.org/10.3389/fnbot.2024.1466630). Frontiers in Neurorobotics 2024. `interactive` `stiffness` `other property` `reports uncertainty`
- [What Matters for Active Texture Recognition With Vision-Based Tactile Sensors](https://doi.org/10.1109/icra57147.2024.10610274). ICRA 2024. `interactive` `other property` `reports uncertainty`
- [Online Information-Aware Motion Planning with Inertial Parameter Learning for Robotic Free-Flyers](https://doi.org/10.1109/iros51168.2021.9636325). IROS 2021. `interactive` `mass` `reports uncertainty`
- [Probabilistic Surface Friction Estimation Based on Visual and Haptic Measurements](https://doi.org/10.1109/lra.2021.3062585). IEEE Robotics and Automation Letters 2021. `interactive+passive` `friction` `reports uncertainty`
- [Trajectory-Optimized Sensing for Active Search of Tissue Abnormalities in Robotic Surgery](https://doi.org/10.1109/icra.2018.8460936). ICRA 2018. `interactive` `stiffness` `reports uncertainty`
- [Simultaneous Compliance and Registration Estimation for Robotic Surgery](https://doi.org/10.15607/rss.2014.x.051). RSS 2014. `interactive` `stiffness` `reports uncertainty`
- [Bayesian Exploration for Intelligent Identification of Textures](https://doi.org/10.3389/fnbot.2012.00004). Frontiers in Neurorobotics 2012. `interactive` `other property` `reports uncertainty`
- [Estimation of Inertial Parameters of Manipulator Loads and Links](https://doi.org/10.1177/027836498600500306). The International Journal of Robotics Research 1986. `interactive` `mass` `instrument ground truth`

## Papers by method

### Passive estimation

#### Passive priors and natural excitation

- [The Sound of Water: Inferring Physical Properties From Pouring Liquids](https://doi.org/10.1109/tpami.2026.3690989). IEEE Transactions on Pattern Analysis and Machine Intelligence 2026. `passive` `other property`
- [Estimating Object Physical Properties from RGB-D Vision and Depth Robot Sensors Using Deep Learning](https://doi.org/10.1007/978-3-031-99565-1_8). Pattern Recognition and Image Analysis 2025. `passive` `mass`
- [Inferring Dynamic Physical Properties from Video Foundation Models](https://arxiv.org/abs/2510.02311). arXiv 2025. `passive` `viscosity` `friction` `other property`
- [PhysGS: Bayesian-Inferred Gaussian Splatting for Physical Property Estimation](https://arxiv.org/abs/2511.18570). CVPR 2025. `passive` `mass` `stiffness` `friction` `material class` `reports uncertainty`
- [Robotic Harvesting Systems with Real-Time Fruit Ripeness Detection](https://www.semanticscholar.org/paper/db1e6d9dd3b83e929b564f3f0ac1f4961fc2da2b). Southern Journal of Engineering & Technology 2025. `passive` `other property`
- [Tomato ripeness detection and fruit segmentation based on instance segmentation](https://doi.org/10.3389/fpls.2025.1503256). Frontiers in Plant Science 2025. `passive` `other property`
- [Multi-view gripper internal sensing for the regression of strawberry ripeness using a mini-convolutional neural network for robotic harvesting](https://doi.org/10.1016/j.compag.2023.108474). Computers and Electronics in Agriculture 2024. `passive` `other property`
- [Non-Destructive Estimation of Physicochemical Properties and Detection of Ripeness Level of Apples Using Machine Vision](https://doi.org/10.1080/15538362.2022.2092580). International Journal of Fruit Science 2022. `passive` `stiffness` `other property` `instrument ground truth`
- [A Vision-Based Two-Stage Framework for Inferring Physical Properties of the Terrain](https://doi.org/10.3390/app10186473). Applied Sciences 2020. `passive` `friction` `stiffness`
- [Deep Learning and Computer Vision for Estimating Date Fruits Type, Maturity Level, and Weight](https://doi.org/10.1109/access.2020.3037948). IEEE Access 2020. `passive` `mass` `other property`
- [Fruit Quantity and Ripeness Estimation Using a Robotic Vision System](https://doi.org/10.1109/lra.2018.2849514). IEEE Robotics and Automation Letters 2018. `passive` `other property`
- [Visual vibrometry: Estimating material properties from small motions in video](https://doi.org/10.1109/cvpr.2015.7299171). CVPR 2015. `passive` `stiffness` `viscosity`
- [Effects of Visual Cues of Object Density on Perception and Anticipatory Control of Dexterous Manipulation](https://doi.org/10.1371/journal.pone.0076855). PLoS ONE 2013. `passive` `mass` `other property`

#### Benchmarks

- [DLO-Lab: Benchmarking Deformable Linear Object Manipulations with Differentiable Physics](https://arxiv.org/abs/2606.04206). arXiv 2026.
- [Do generative video models understand physical principles?](https://doi.org/10.1109/wacv61042.2026.00099). WACV 2026.
- [RFW-S: Everyday Deformable Objects with Independent Simulation Verification](https://arxiv.org/abs/2611.23056). arXiv 2026. `stiffness` `other property`
- [Compositional Physical Reasoning of Objects and Events From Videos](https://doi.org/10.1109/tpami.2025.3574322). IEEE Transactions on Pattern Analysis and Machine Intelligence 2025. `passive` `mass` `other property`
- [Data: WireFishing-M: A multimodal dataset for deformable cable insertion using tactile, visual, and proprioceptive sensing](https://doi.org/10.1016/j.dib.2025.112136). Data in Brief 2025.
- [VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness](https://arxiv.org/abs/2503.21755). arXiv 2025.
- [VideoPhy: Evaluating Physical Commonsense for Video Generation](https://arxiv.org/abs/2406.03520). ICLR 2025.
- [ContPhy: Continuum Physical Concept Learning and Reasoning from Videos](https://arxiv.org/abs/2402.06119). ICML 2024. `passive` `mass` `other property`
- [Towards World Simulator: Crafting Physical Commonsense-Based Benchmark for Video Generation](https://arxiv.org/abs/2410.05363). arXiv 2024.
- [Physion++: Evaluating Physical Scene Understanding that Requires Online Inference of Different Physical Properties](https://doi.org/10.52202/075280-2929). NeurIPS 2023. `mass` `friction` `stiffness` `other property`
- [A Comparison of Firmness Assessment Instruments for Fresh Blueberry Fruit](https://doi.org/10.21273/horttech04960-21). HortTechnology 2022. `interactive` `stiffness`
- [ComPhy: Compositional Physical Reasoning of Objects and Events from Videos](https://arxiv.org/abs/2205.01089). ICLR 2022. `passive` `mass` `other property`
- [ObjectFolder 2.0: A Multisensory Object Dataset for Sim2Real Transfer](https://doi.org/10.1109/cvpr52688.2022.01034). CVPR 2022. `other property`
- [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656). NeurIPS 2019. `other property`

### World models, VLMs and digital twins

#### Video world models

- [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949). arXiv 2026.
- [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575). arXiv 2025. `passive` `other property`
- [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983). ICML 2025. `interactive+passive` `other property`
- [How Far is Video Generation from World Model: A Physical Law Perspective](https://arxiv.org/abs/2411.02385). ICML 2025. `passive` `other property`
- [IntPhys 2: Benchmarking Intuitive Physics Understanding In Complex Synthetic Environments](https://arxiv.org/abs/2506.09849). arXiv 2025. `other property`
- [Particle-Grid Neural Dynamics for Learning Deformable Object Models from RGB-D Videos](https://doi.org/10.15607/rss.2025.xxi.036). RSS 2025. `interactive+passive` `other property`
- [RoboScape: Physics-informed Embodied World Model](https://doi.org/10.52202/085713-2138). NeurIPS 2025. `passive` `other property`
- [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985). arXiv 2025. `passive` `other property`
- [Video models are zero-shot learners and reasoners](https://arxiv.org/abs/2509.20328). arXiv 2025. `passive` `other property`
- [World Simulation with Video Foundation Models for Physical AI](https://arxiv.org/abs/2511.00062). arXiv 2025.
- [ManiGaussian: Dynamic Gaussian Splatting for Multi-task Robotic Manipulation](https://doi.org/10.1007/978-3-031-72761-0_20). ECCV 2024.
- [PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics](https://doi.org/10.1109/cvpr52733.2024.00420). CVPR 2024. `passive` `stiffness` `viscosity` `other property`
- [VR-GS: A Physical Dynamics-Aware Interactive Gaussian Splatting System in Virtual Reality](https://doi.org/10.1145/3641519.3657448). SIGGRAPH 2024. `passive` `stiffness`
- [Physion: Evaluating Physical Prediction from Vision in Humans and Machines](https://arxiv.org/abs/2106.08261). NeurIPS 2021. `other property`

#### VLM and LLM reasoning

- [SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction](https://arxiv.org/abs/2611.26994). arXiv 2026. `passive` `other property` `reports uncertainty`
- [SiPhy: Single-Image Physical Property Reasoning](https://doi.org/10.1007/978-3-032-37520-9_1). ECCV 2026. `passive` `mass` `stiffness` `other property`
- [TouchBench: Can Vision-Language Models Feel Invisible Physical Properties?](https://arxiv.org/abs/2611.26883). arXiv 2026. `interactive+passive` `stiffness` `other property`
- [A Shortcut-aware Video-QA Benchmark for Physical Understanding via Minimal Video Pairs](https://arxiv.org/abs/2506.09987). Transactions on Machine Learning Research 2025. `other property`
- [CausalVQA: A Physically Grounded Causal Reasoning Benchmark for Video Models](https://arxiv.org/abs/2506.09943). arXiv 2025. `other property`
- [Cosmos-Reason1: From Physical Common Sense To Embodied Reasoning](https://arxiv.org/abs/2503.15558). arXiv 2025. `passive` `other property`
- [GaussianProperty: Integrating Physical Properties to 3D Gaussians with LMMs](https://doi.org/10.1109/iccv51701.2025.00679). ICCV 2025. `passive` `material class` `other property`
- [GraspCoT: Integrating Physical Property Reasoning for 6-DoF Grasping Under Flexible Language Instructions](https://doi.org/10.1109/iccv51701.2025.00944). ICCV 2025. `passive` `other property`
- [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://arxiv.org/abs/2501.16411). ICLR 2025. `other property` `mass`
- [Robotic Perception with a Large Tactile-Vision-Language Model for Physical Property Inference](https://doi.org/10.1007/978-3-032-09427-8_14). AI Enabled Robotic Loco-Manipulation 2025. `interactive+passive` `other property`
- [DeliGrasp: Inferring Object Properties with LLMs for Adaptive Grasp Policies](https://arxiv.org/abs/2403.07832). CoRL 2024. `passive` `mass` `friction` `stiffness`
- [LLMPhy: Parameter-Identifiable Physical Reasoning Combining Large Language Models and Physics Engines](https://arxiv.org/abs/2411.08027). arXiv 2024. `passive` `mass` `friction`
- [Physically Grounded Vision-Language Models for Robotic Manipulation](https://doi.org/10.1109/icra57147.2024.10610090). ICRA 2024. `passive` `material class` `other property`

#### Differentiable physics, 3DGS, twins

- [MonoPhysics: Estimating Geometry, Appearance, and Physical Parameters from Monocular Videos](https://arxiv.org/abs/2605.30320). arXiv 2026. `passive` `stiffness`
- [PhyPush: One Push is All You Need for Sensorless Physical Property Estimation with Physics-Guided Transformers](https://doi.org/10.1109/iros61738.2026.11777608). IROS 2026. `interactive` `mass` `friction`
- [PhysReal: Learning Real-World Deformable Object Physics via Hybrid Constitutive Modeling](https://arxiv.org/abs/2609.07532). arXiv 2026. `interactive+passive` `stiffness` `other property`
- [Sling2Sim2Real: One-Shot Elastic System Identification for Non-Destructive Slingshot Policy Learning](https://doi.org/10.1109/iros61738.2026.11776593). IROS 2026. `interactive` `stiffness` `reports uncertainty`
- [Differentiable Simulation of Soft Robots with Frictional Contacts](https://doi.org/10.1109/robosoft63089.2025.11020844). RoboSoft 2025. `passive` `stiffness` `friction`
- [Learning Object Properties Using Robot Proprioception via Differentiable Robot-Object Interaction](https://doi.org/10.1109/icra55743.2025.11127955). ICRA 2025. `interactive` `mass` `stiffness`
- [PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos](https://doi.org/10.1109/iccv51701.2025.00678). ICCV 2025. `interactive+passive` `stiffness` `other property`
- [Real-to-Sim Parameter Learning for Deformable Packages Using High-Fidelity Simulators for Robotic Manipulation](https://doi.org/10.1115/detc2025-168666). CIE 2025. `interactive+passive` `stiffness` `friction` `other property`
- [PhysDreamer: Physics-Based Interaction with 3D Objects via Video Generation](https://doi.org/10.1007/978-3-031-72627-9_22). ECCV 2024. `passive` `stiffness`
- [PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation](https://doi.org/10.1007/978-3-031-73007-8_21). ECCV 2024. `passive` `mass` `friction` `other property`
- [PAC-NeRF: Physics Augmented Continuum Neural Radiance Fields for Geometry-Agnostic System Identification](https://arxiv.org/abs/2303.05512). ICLR 2023. `passive` `stiffness` `viscosity` `other property`
- [DiffCloth: Differentiable Cloth Simulation with Dry Frictional Contact](https://doi.org/10.1145/3527660). ACM Transactions on Graphics 2022. `passive` `friction` `stiffness`
- [gradSim: Differentiable simulation for system identification and visuomotor control](https://arxiv.org/abs/2104.02646). arXiv 2021. `passive` `mass` `friction` `stiffness`
- [Learning Material Parameters and Hydrodynamics of Soft Robotic Fish via Differentiable Simulation](https://doi.org/10.48550/arxiv.2109.14855). arXiv 2021. `interactive` `stiffness`
- [Learning to Identify Physical Parameters from Video Using Differentiable Physics](https://doi.org/10.1007/978-3-030-71278-5_4). Pattern Recognition 2021. `interactive+passive` `mass` `friction`
- [Physics-as-Inverse-Graphics: Unsupervised Physical Parameter Estimation from Video](https://arxiv.org/abs/1905.11169). ICLR 2020. `passive` `other property`
- [Learning the elasticity parameters of deformable objects with a manipulation robot](https://doi.org/10.1109/iros.2010.5653949). IROS 2010. `interactive` `stiffness`

### Tactile VLAs and tactile foundation models

#### Tactile and force VLAs

- [FTP-1: A Generalist Foundation Tactile Policy Across Tactile Sensors for Contact-Rich Manipulation](https://arxiv.org/abs/2606.13102). arXiv 2026.
- [OmniVTLA: Vision-Tactile-Language-Action Models With Semantic-Aligned Tactile Sensing](https://doi.org/10.1109/lra.2026.3710060). IEEE Robotics and Automation Letters 2026. `interactive` `material class` `other property`
- [TacVLA: Contact-Aware Tactile Fusion for Robust Vision-Language-Action Manipulation](https://doi.org/10.1109/iros61738.2026.11776873). IROS 2026.
- [VTLA: Vision-Tactile-Language-Action Model with Preference Learning for Insertion Manipulation](https://doi.org/10.1016/j.birob.2026.100333). Biomimetic Intelligence and Robotics 2026.
- [Beyond Sight: Finetuning Generalist Robot Policies with Heterogeneous Sensors via Language Grounding](https://doi.org/10.1109/icra55743.2025.11127987). ICRA 2025.
- [DartBot: Overhand Throwing of Deformable Objects With Tactile Sensing and Reinforcement Learning](https://doi.org/10.1109/tase.2025.3556875). IEEE Transactions on Automation Science and Engineering 2025. `interactive` `mass` `other property`
- [ForceVLA: Enhancing VLA Models with a Force-aware MoE for Contact-rich Manipulation](https://doi.org/10.52202/085713-3124). NeurIPS 2025.
- [T-TD3: A Reinforcement Learning Framework for Stable Grasping of Deformable Objects Using Tactile Prior](https://doi.org/10.1109/tase.2024.3440047). IEEE Transactions on Automation Science and Engineering 2025. `interactive` `other property`
- [TA-VLA: Elucidating the Design Space of Torque-aware Vision-Language-Action Models](https://arxiv.org/abs/2509.07962). arXiv 2025.
- [Tactile-VLA: Unlocking Vision-Language-Action Model's Physical Knowledge for Tactile Generalization](https://doi.org/10.48550/arxiv.2507.09160). arXiv 2025.
- [VLA-Touch: Enhancing Vision-Language-Action Models with Dual-Level Tactile Feedback](https://arxiv.org/abs/2507.17294). arXiv 2025.
- [Octopi: Object Property Reasoning with Large Tactile-Language Models](https://doi.org/10.15607/rss.2024.xx.066). RSS 2024. `interactive+passive` `stiffness` `other property`

#### Tactile foundation models

- [AnyTouch: Learning Unified Static-Dynamic Representation across Multiple Visuo-tactile Sensors](https://arxiv.org/abs/2502.12191). ICLR 2025. `interactive` `other property`
- [Universal Visuo-Tactile Video Understanding for Embodied Interaction](https://doi.org/10.52202/085713-4259). NeurIPS 2025. `interactive+passive` `stiffness` `friction` `other property`
- [A Touch, Vision, and Language Dataset for Multimodal Alignment](https://arxiv.org/abs/2402.13232). ICML 2024. `interactive+passive` `material class` `other property`
- [Binding Touch to Everything: Learning Unified Multimodal Tactile Representations](https://doi.org/10.1109/cvpr52733.2024.02488). CVPR 2024. `interactive` `material class` `other property`
- [MOSAIC: Learning Unified Multi-Sensory Object Property Representations for Robot Learning via Interactive Perception](https://doi.org/10.1109/icra57147.2024.10609998). ICRA 2024. `interactive+passive` `material class` `other property`
- [Sparsh: Self-supervised touch representations for vision-based tactile sensing](https://arxiv.org/abs/2410.24090). CoRL 2024. `interactive` `other property`
- [Transferable Tactile Transformers for Representation Learning Across Diverse Sensors and Tasks](https://arxiv.org/abs/2406.13640). CoRL 2024. `interactive` `other property`
- [Dexterity from Touch: Self-Supervised Pre-Training of Tactile Representations with Robotic Play](https://arxiv.org/abs/2303.12076). CoRL 2023.

### Interactive estimation

#### Press and fit a model

- [Force–Vision Multimodal Measurement of Model-Equivalent Elastic Parameters for Soft Tissue Modeling](https://doi.org/10.3390/biomimetics11100691). Biomimetics 2026. `interactive+passive` `stiffness`
- [Robotic Needle–Tissue Interaction: Real-Time Friction and Preoperative Stiffness Estimation](https://doi.org/10.1109/tmrb.2026.3699236). IEEE Transactions on Medical Robotics and Bionics 2026. `interactive` `friction` `stiffness`
- [Tactile Sensing-Based Measurement and Correlation Analysis for Peach Ripeness Assessment](https://doi.org/10.1109/tim.2026.3687311). IEEE Transactions on Instrumentation and Measurement 2026. `interactive` `stiffness` `instrument ground truth`
- [A Study on the Establishment of a Variable Stiffness Physical Model of Abdominal Soft Tissue and an Interactive Massage Force Prediction Algorithm](https://doi.org/10.3390/machines13060441). Machines 2025. `interactive` `stiffness` `instrument ground truth`
- [Force-Based Viscosity and Elasticity Measurements for Material Biomechanical Characterization With a Collaborative Robotic Arm](https://doi.org/10.1109/tim.2025.3581663). IEEE Transactions on Instrumentation and Measurement 2025. `interactive` `stiffness` `viscosity` `instrument ground truth`
- [A Calibration Approach for Elasticity Estimation with Medical Tools](https://doi.org/10.1515/cdbme-2024-1077). Current Directions in Biomedical Engineering 2024. `interactive` `stiffness` `instrument ground truth`
- [Online elasticity estimation and material sorting using standard robot grippers](https://doi.org/10.1007/s00170-024-13678-6). The International Journal of Advanced Manufacturing Technology 2024. `interactive` `stiffness` `viscosity` `material class` `instrument ground truth`
- [Soft-Tipped Sensor With Compliance Control for Elasticity Sensing and Palpation](https://doi.org/10.1109/tro.2024.3371691). IEEE Transactions on Robotics 2024. `interactive` `stiffness`
- [SPEVA: Stiffness Prediction from Environmental Visual Variation for Autonomous Robot-Assisted Soft Tissue Manipulation](https://doi.org/10.1109/isbi56570.2024.10635411). ISBI 2024. `interactive+passive` `stiffness`
- [Advanced Stiffness Sensing through the Pincer Grasping of Soft Pneumatic Grippers](https://doi.org/10.3390/s23136094). Sensors 2023. `interactive` `stiffness` `instrument ground truth`
- [Exploring Robot-Assisted Optical Coherence Elastography for Surgical Palpation](https://doi.org/10.1109/icra48891.2023.10160456). ICRA 2023. `interactive` `stiffness`
- [In-situ Mechanical Calibration for Vision-based Tactile Sensors](https://doi.org/10.1109/icra48891.2023.10161153). ICRA 2023. `interactive` `stiffness`
- [Study on Mechanical Properties of Tomatoes for the End-Effector Design of the Harvesting Robot](https://doi.org/10.3390/agriculture13122201). Agriculture 2023. `interactive` `stiffness` `viscosity` `instrument ground truth`
- [Design and experimental testing of a tactile sensor for self-compensation of contact error in soft tissue stiffness measurement](https://doi.org/10.1007/s12206-022-0943-7). Journal of Mechanical Science and Technology 2022. `interactive` `stiffness` `viscosity` `instrument ground truth`
- [Force-Sensorless Identification and Classification of Tissue Biomechanical Parameters for Robot-Assisted Palpation](https://doi.org/10.3390/s22228670). Sensors 2022. `interactive` `stiffness` `viscosity` `reports uncertainty`
- [Stiffness Assessment and Lump Detection in Minimally Invasive Surgery Using In-House Developed Smart Laparoscopic Forceps](https://doi.org/10.1109/jtehm.2022.3180937). IEEE Journal of Translational Engineering in Health and Medicine 2022. `interactive` `stiffness`
- [Evaluation of stiffness feedback for hard nodule identification on a phantom silicone model](https://doi.org/10.1371/journal.pone.0172703). PLOS ONE 2017. `interactive` `stiffness`
- [Video-tactile pneumatic sensor for soft tissue elastic modulus estimation](https://doi.org/10.1186/s12938-017-0390-3). BioMedical Engineering OnLine 2017. `interactive` `stiffness` `instrument ground truth`
- [Estimating object hardness with a GelSight touch sensor](https://doi.org/10.1109/iros.2016.7759057). IROS 2016. `interactive` `stiffness` `instrument ground truth`
- [Endoscopic add-on stiffness probe for real-time soft surface characterisation in MIS](https://doi.org/10.1109/embc.2014.6945121). 36th Annual International Conference of the IEEE Engineering in Medicine and Biology Society 2014. `interactive` `stiffness`
- [Simultaneous Compliance and Registration Estimation for Robotic Surgery](https://doi.org/10.15607/rss.2014.x.051). RSS 2014. `interactive` `stiffness` `reports uncertainty`
- [Micromachined Tactile Sensor for Soft-Tissue Compliance Detection](https://doi.org/10.1016/j.proche.2009.07.021). Procedia Chemistry 2009. `interactive` `stiffness`

#### Learned tactile regression

- [Efficient Force and Stiffness Prediction in Robotic Produce Handling with a Piezoresistive Pressure Sensor](https://doi.org/10.1016/j.compag.2025.111391). Computers and Electronics in Agriculture 2026. `interactive` `stiffness` `other property`
- [Visuo-tactile physical-state fusion and stage-aware closed-loop control for manipulating containers with unknown internal payloads in resource-recovery scenarios](https://doi.org/10.1007/s44443-026-01376-0). Journal of King Saud University Computer and Information Sciences 2026. `interactive+passive` `mass` `reports uncertainty`
- [Development of a visuo-tactile sensor for non-destructive peach firmness and contact force measurement suitable for robotic arm applications](https://doi.org/10.1016/j.foodchem.2024.142282). Food Chemistry 2025. `interactive` `stiffness` `instrument ground truth`
- [Estimating Deformable-Rigid Contact Interactions for a Deformable Tool via Learning and Model-Based Optimization](https://doi.org/10.1109/lra.2025.3573573). IEEE Robotics and Automation Letters 2025. `interactive` `friction` `other property`
- [In Vivo Study on the Safe Use of a Novel Intraoperative Sensing Tool for Tissue Stiffness Assessment in Endoscopic Surgery](https://doi.org/10.3390/bios15090581). Biosensors 2025. `interactive` `stiffness`
- [Quantitative Hardness Assessment with Vision-based Tactile Sensing for Fruit Classification and Grasping](https://arxiv.org/abs/2505.05725). arXiv 2025. `interactive` `stiffness`
- [SwishFormer for robust firmness and ripeness recognition of fruits using visual tactile imagery](https://doi.org/10.1016/j.postharvbio.2025.113487). Postharvest Biology and Technology 2025. `interactive` `stiffness` `other property`
- [Vibration-Based Signal Regression for Estimating Tumour Stiffness Using a Capsule Robot](https://doi.org/10.1109/icac65379.2025.11196738). ICAC 2025. `interactive` `stiffness` `instrument ground truth`
- [Learning-based object's stiffness and shape estimation with confidence level in multi-fingered hand grasping](https://doi.org/10.3389/fnbot.2024.1466630). Frontiers in Neurorobotics 2024. `interactive` `stiffness` `other property` `reports uncertainty`
- [Visuo-tactile sensor development and its application for non-destructive measurement of peach firmness](https://doi.org/10.1016/j.compag.2024.108709). Computers and Electronics in Agriculture 2024. `interactive` `stiffness`
- [Non-destructive fruit firmness evaluation using a soft gripper and vision-based tactile sensing](https://doi.org/10.1016/j.compag.2023.108256). Computers and Electronics in Agriculture 2023. `interactive+passive` `stiffness`
- [TactONet: Tactile Ordinal Network Based on Unimodal Probability for Object Hardness Classification](https://doi.org/10.1109/tase.2022.3200073). IEEE Transactions on Automation Science and Engineering 2023. `interactive` `stiffness` `instrument ground truth`
- [Estimating the stiffness of kiwifruit based on the fusion of instantaneous tactile sensor data and machine learning schemes](https://doi.org/10.1016/j.compag.2022.107289). Computers and Electronics in Agriculture 2022. `interactive` `stiffness`
- [Non-destructive Fruit Firmness Evaluation Using Vision-Based Tactile Information](https://doi.org/10.1109/icra46639.2022.9811920). ICRA 2022. `interactive` `stiffness`
- [Palpation Robot System - Reproduction Method by Deep Neural Network of Skin Palpation Judgment Focusing on Softness Classification-](https://doi.org/10.1109/ismcr56534.2022.9950593). ISMCR 2022. `interactive` `stiffness` `other property`
- [Towards Estimating the Stiffness of Soft Fruits using a Piezoresistive Tactile Sensor and Neural Network Schemes](https://doi.org/10.1109/aim52237.2022.9863245). AIM 2022. `interactive` `stiffness`
- [Gaining a Sense of Touch Object Stiffness Estimation Using a Soft Gripper and Neural Networks](https://doi.org/10.3390/electronics10010096). Electronics 2021. `interactive` `stiffness`
- [Shape-independent hardness estimation using deep learning and a GelSight tactile sensor](https://doi.org/10.1109/icra.2017.7989116). ICRA 2017. `interactive` `stiffness` `instrument ground truth`
- [Tactile-based manipulation of deformable objects with dynamic center of mass](https://doi.org/10.1109/humanoids.2016.7803358). Humanoids 2016. `interactive` `mass` `stiffness` `other property`
- [Assessment of elasticity of colorectal cancer tissue, clinical utility, pathological and phenotypical relevance](https://doi.org/10.1111/cas.12720). Cancer Science 2015. `interactive` `stiffness`

#### Property classification

- [MVP-Tac: A Miniaturized Dual-Modal Vision and Photoelastic Tactile Sensor for Robot-Assisted Minimally Invasive Surgery](https://doi.org/10.1109/iros61738.2026.11777625). IROS 2026. `interactive` `stiffness`
- [A hand-like gripper embedded with flexible gel sensor for tomato harvesting: soft contact and intelligent ripeness sensing](https://doi.org/10.1007/s11694-025-03168-y). Journal of Food Measurement and Characterization 2025. `interactive` `stiffness` `other property`
- [Mechanoreceptor-Inspired Tactile Sensor Topological Configurations for Hardness Classification in Robotic Grippers](https://doi.org/10.3390/electronics14040674). Electronics 2025. `interactive` `stiffness` `instrument ground truth`
- [Hardness Classification Using Cost-Effective Off-the-Shelf Tactile Sensors Inspired by Mechanoreceptors](https://doi.org/10.3390/electronics13132450). Electronics 2024. `interactive` `stiffness` `instrument ground truth`
- [Manipulator with Integrated Flexible Tactile Sensing Arrays for Kiwifruit Ripeness and Size Classification](https://doi.org/10.1021/acsami.4c12158). ACS Applied Materials & Interfaces 2024. `interactive` `stiffness`
- [Material Recognition Using Robotic Hand With Capacitive Tactile Sensor Array and Machine Learning](https://doi.org/10.1109/tim.2024.3383886). IEEE Transactions on Instrumentation and Measurement 2024. `interactive` `material class`
- [Non-destructive Ripeness Detection of Avocados (Persea Americana Mill) using Vision and Tactile Perception Information Fusion Method](https://doi.org/10.1007/s11947-024-03505-x). Food and Bioprocess Technology 2024. `interactive+passive` `stiffness` `other property`
- [Quantitative softness and texture bimodal haptic sensors for robotic clinical feature identification and intelligent picking](https://doi.org/10.1126/sciadv.adp0348). Science Advances 2024. `interactive` `stiffness` `friction`
- [Intelligent Flexible Manipulator System based on Flexible Tactile Sensing (IFMSFTS) for Kiwifruit Ripeness Classification](https://doi.org/10.1002/jsfa.12916). Journal of the Science of Food and Agriculture 2023. `interactive` `stiffness`
- [Visual–tactile fusion object classification method based on adaptive feature weighting](https://doi.org/10.1177/17298806231191947). International Journal of Advanced Robotic Systems 2023. `interactive+passive` `material class` `other property`
- [Analyzing Material Recognition Performance of Thermal Tactile Sensing using a Large Materials Database and a Real Robot](https://doi.org/10.1109/robio55434.2022.10011756). ROBIO 2022. `interactive` `material class`
- [Freestanding and Scalable Force‐Softness Bimodal Sensor Arrays for Haptic Body‐Feature Identification](https://doi.org/10.1002/adma.202207016). Advanced Materials 2022. `interactive` `stiffness` `material class`
- [Weight Imprinting Classification-Based Force Grasping With a Variable-Stiffness Robotic Gripper](https://doi.org/10.1109/tase.2021.3054655). IEEE Transactions on Automation Science and Engineering 2022. `interactive+passive` `material class` `other property`
- [Hardness recognition of fruits and vegetables based on tactile array information of manipulator](https://doi.org/10.1016/j.compag.2020.105959). Computers and Electronics in Agriculture 2021. `interactive` `stiffness`
- [Multifunctional Soft Robotic Finger Based on a Nanoscale Flexible Temperature-Pressure Tactile Sensor for Material Recognition](https://doi.org/10.1021/acsami.1c17923). ACS Applied Materials & Interfaces 2021. `interactive` `material class`
- [A Piezoelectric Tactile Sensor for Tissue Stiffness Detection with Arbitrary Contact Angle](https://doi.org/10.3390/s20226607). Sensors 2020. `interactive` `stiffness`
- [Deep GRU-ensembles for active tactile texture recognition with soft, distributed skin sensors in dynamic contact scenarios](https://doi.org/10.1109/sii46433.2020.9025993). SII 2020. `interactive` `other property`
- [Recognizing Material Properties from Images](https://doi.org/10.1109/tpami.2019.2907850). IEEE Transactions on Pattern Analysis and Machine Intelligence 2020. `passive` `material class` `other property`
- [Teaching Cameras to Feel: Estimating Tactile Physical Properties of Surfaces From Images](https://doi.org/10.1007/978-3-030-58583-9_1). ECCV 2020. `passive` `friction` `stiffness` `other property`
- [Inferring Object Properties from Incidental Contact with a Tactile Sensing Forearm](https://doi.org/10.1142/s0219843617500244). International Journal of Humanoid Robotics 2018. `interactive` `stiffness` `other property`
- [Multimodal Material identification through recursive tactile sensing](https://doi.org/10.1016/j.robot.2018.05.003). Robotics and Autonomous Systems 2018. `interactive` `material class`
- [Deep Learning for Surface Material Classification Using Haptic and Visual Information](https://doi.org/10.1109/tmm.2016.2598140). IEEE Transactions on Multimedia 2016. `interactive` `material class`
- [Object texture recognition by dynamic tactile sensing using active exploration](https://doi.org/10.1109/roman.2012.6343766). IEEE RO-MAN: The 21st IEEE International Symposium on Robot and Human Interactive Communication 2012. `interactive` `other property`
- [Surface material recognition through haptic exploration using an intelligent contact sensing finger](https://doi.org/10.1109/iros.2012.6385815). IROS 2012. `interactive` `friction` `material class`

#### Inertial identification

- [Dual-arm box manipulation via online inertial estimation and convex wrench optimization](https://doi.org/10.1016/j.robot.2026.105867). Robotics and Autonomous Systems 2027. `interactive` `mass` `friction`
- [Before the Tipping Point: Force-Guided Active Perception for Shape-Agnostic Estimation of 3D Centers of Mass](https://arxiv.org/abs/2609.12894). arXiv 2026. `interactive` `mass`
- [Multi-Modal Non-Prehensile Estimation of Physical Parameters via Press-and-Pull Tipping](https://arxiv.org/abs/2609.33138). arXiv 2026. `interactive` `mass` `friction` `other property`
- [Identifying Current Dynamics of Robot Payload Based on Iterative Weighting Estimation](https://doi.org/10.1109/tim.2025.3554883). IEEE Transactions on Instrumentation and Measurement 2025. `interactive` `mass`
- [A geometric characterization of observability in inertial parameter identification](https://doi.org/10.1177/02783649241258215). The International Journal of Robotics Research 2024. `mass`
- [Object Re-Orientation via Two-Edge-Contact Pushing Along a Circular Path Based on Friction Estimation](https://doi.org/10.1109/irc63610.2024.00009). IRC 2024. `interactive` `friction`
- [Online Identification of Payload Inertial Parameters Using Ensemble Learning for Collaborative Robots](https://doi.org/10.1109/lra.2023.3346268). IEEE Robotics and Automation Letters 2024. `interactive` `mass` `other property`
- [Payload Parameters Identification Using Incremental Ensemble Learning](https://doi.org/10.1109/icccr61138.2024.10585532). ICCCR 2024. `interactive` `mass`
- [The Sum of Its Parts: Visual Part Segmentation for Inertial Parameter Identification of Manipulated Objects](https://doi.org/10.1109/icra48891.2023.10160394). ICRA 2023. `interactive+passive` `mass`
- [Estimating the Center of Mass of an Unknown Object for Nonprehensile Manipulation](https://doi.org/10.1109/icma54519.2022.9855972). ICMA 2022. `interactive` `mass` `friction`
- [Fast Object Inertial Parameter Identification for Collaborative Robots](https://doi.org/10.1109/icra46639.2022.9916213). ICRA 2022. `interactive` `mass` `other property`
- [Payload Identification and Gravity/Inertial Compensation for Six-Dimensional Force/Torque Sensor with a Fast and Robust Trajectory Design Approach](https://doi.org/10.3390/s22020439). Sensors 2022. `interactive` `mass`
- [Linear Matrix Inequalities for Physically Consistent Inertial Parameter Identification: A Statistical Perspective on the Mass Distribution](https://doi.org/10.1109/lra.2017.2729659). IEEE Robotics and Automation Letters 2018. `interactive` `mass`
- [Estimation of Inertial Parameters of Manipulator Loads and Links](https://doi.org/10.1177/027836498600500306). The International Journal of Robotics Research 1986. `interactive` `mass` `instrument ground truth`

#### New tactile sensors

- [Quantitative decoupling of texture and material properties with a fingertip-inspired multidimensional haptic sensor](https://doi.org/10.1126/sciadv.aej3404). Science Advances 2026. `interactive` `friction` `other property`
- [A Multifunctional Flexible Tactile Sensor for Simultaneous Pressure, Temperature, and Material Recognition](https://doi.org/10.1002/adfm.202521585). Advanced Functional Materials 2025. `interactive` `material class` `other property`
- [Design of Piezoelectric Tactile Sensors for Elastic Detection of Tumor Tissues](https://doi.org/10.1109/led.2024.3496085). IEEE Electron Device Letters 2025. `interactive` `stiffness`
- [Elasticity-Independent Angle Detection for Directional Palpation Using a Microfinger by Integrated Design of Flexible Strain Sensors](https://doi.org/10.1109/transducers61432.2025.11109623). Transducers 2025. `interactive` `stiffness`
- [Multimodal Finger‐Shaped Tactile Sensor for Multi‐Directional Force and Material Identification](https://doi.org/10.1002/adma.202414096). Advanced Materials 2025. `material class`
- [Off-the-Jaw Tactile Sensing System for Tissue Stiffness and Thickness Assessment in Minimally Invasive Surgery](https://doi.org/10.1109/access.2025.3550948). IEEE Access 2025. `interactive` `stiffness` `other property` `instrument ground truth`
- [TacSL: A Library for Visuotactile Sensor Simulation and Learning](https://doi.org/10.1109/tro.2025.3547267). IEEE Transactions on Robotics 2025.
- [Improving the Force Reconstruction Performance of Vision-Based Tactile Sensors by Optimizing the Elastic Body](https://doi.org/10.1109/lra.2023.3235679). IEEE Robotics and Automation Letters 2023. `other property`
- [Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing for Blackberry Harvesting](https://doi.org/10.1109/icra48891.2023.10160893). ICRA 2023. `interactive` `other property`
- [Design of a Biomimetic Tactile Sensor for Material Classification](https://doi.org/10.1109/icra46639.2022.9811543). ICRA 2022. `interactive` `material class` `other property`
- [Magneto-Active Elastomer Filter for Tactile Sensing Augmentation Through Online Adaptive Stiffening](https://doi.org/10.1109/lra.2022.3160590). IEEE Robotics and Automation Letters 2022. `interactive` `stiffness`
- [Fast Model-Based Contact Patch and Pose Estimation for Highly Deformable Dense-Geometry Tactile Sensors](https://doi.org/10.1109/lra.2019.2961050). IEEE Robotics and Automation Letters 2020.
- [Hybrid piezoresistive-optical tactile sensor for simultaneous measurement of tissue stiffness and detection of tissue discontinuity in robot-assisted minimally invasive surgery](https://doi.org/10.1117/1.jbo.22.7.077002). Journal of Biomedical Optics 2017. `interactive` `stiffness`
- [Modeling and experimental testing of three-tip configuration tactile sensor for compensating the error due to soft tissue surface irregularities during stiffness detection](https://doi.org/10.1016/j.measurement.2016.11.032). Measurement 2017. `interactive` `stiffness`
- [Toward Standardized Acoustic Radiation Force (ARF)-Based Ultrasound Elasticity Measurements With Robotic Force Control](https://doi.org/10.1109/tbme.2015.2497245). IEEE Transactions on Biomedical Engineering 2016. `interactive` `stiffness` `reports uncertainty`
- [Design and modeling of micro tactile sensor with three contact tips for self‐compensation of contact error in soft tissue elasticity measurement](https://doi.org/10.1002/tee.22175). IEEJ Transactions on Electrical and Electronic Engineering 2015. `interactive` `stiffness`
- [Detection of stiff nodules embedded in soft tissue phantoms, mimicking cancer tumours, using a tactile resonance sensor](https://doi.org/10.4236/jbise.2014.74022). Journal of Biomedical Science and Engineering 2014. `interactive` `stiffness`
- [Tissue Quality Assessment Using a Novel Direct Elasticity Assessment Device (The E-Finger): A Cadaveric Study of Prostatectomy Dissection](https://doi.org/10.1371/journal.pone.0112872). PLoS ONE 2014. `interactive` `stiffness`
- [A Novel Tactile Force Probe for Tissue Stiffness Classification](https://doi.org/10.3844/ajassp.2009.512.517). American Journal of Applied Sciences 2009. `interactive` `stiffness`
- [Active tactile sensing of stiffness and surface condition using balloon expansion](https://doi.org/10.1109/hsi.2009.5090953). 2nd Conference on Human System Interactions 2009. `interactive` `stiffness` `other property`
- [Impact Resilience Measurement of Elastic Materials by using Active Tactile Sensor](https://doi.org/10.1109/mhs.2006.320270). IEEE International Symposium on MicroNanoMechanical and Human Science 2006. `interactive` `stiffness` `viscosity` `instrument ground truth`

### Uncertainty and active probing

#### Identification with a posterior

- [Autonomous Robotic Tissue Palpation and Abnormalities Characterisation via Ergodic Exploration](https://doi.org/10.1109/lra.2026.3673907). IEEE Robotics and Automation Letters 2026. `interactive` `stiffness` `viscosity` `reports uncertainty`
- [Posterior-Driven Heuristic Support Adaptation in a Probabilistic Treatment of Real2Sim2Real for Vision-Driven Deformable Linear Object Manipulation](https://doi.org/10.1109/tase.2026.3732923). IEEE Transactions on Automation Science and Engineering 2026. `interactive+passive` `stiffness` `reports uncertainty`
- [Learning Active Tactile Perception Through Belief-Space Control](https://doi.org/10.1109/icra55743.2025.11127425). ICRA 2025. `interactive` `mass` `other property` `reports uncertainty`
- [Predictive Visuo-Tactile Interactive Perception Framework for Object Properties Inference](https://doi.org/10.1109/tro.2025.3531816). IEEE Transactions on Robotics 2025. `interactive+passive` `stiffness` `mass` `friction` `other property` `reports uncertainty`
- [Interactive Learning of Physical Object Properties Through Robot Manipulation and Database of Object Measurements](https://doi.org/10.1109/iros58592.2024.10802249). IROS 2024. `interactive` `material class` `mass` `stiffness` `other property` `reports uncertainty`
- [A Bayesian Treatment of Real-to-Sim for Deformable Object Manipulation](https://doi.org/10.1109/lra.2022.3157377). IEEE Robotics and Automation Letters 2022. `interactive+passive` `stiffness` `friction` `other property` `reports uncertainty`
- [Probabilistic Surface Friction Estimation Based on Visual and Haptic Measurements](https://doi.org/10.1109/lra.2021.3062585). IEEE Robotics and Automation Letters 2021. `interactive+passive` `friction` `reports uncertainty`
- [Inferring the Material Properties of Granular Media for Robotic Tasks](https://doi.org/10.1109/icra40945.2020.9197063). ICRA 2020. `interactive+passive` `friction` `other property` `reports uncertainty`
- [Learning physical parameters from dynamic scenes](https://doi.org/10.1016/j.cogpsych.2017.05.006). Cognitive Psychology 2018. `passive` `other property` `reports uncertainty`
- [Galileo: Perceiving Physical Object Properties by Integrating a Physics Engine with Deep Learning](https://www.semanticscholar.org/paper/74a6c2b6408fb1a14664b08c018fefa6aee22dc7). NeurIPS 2015. `passive` `mass` `friction` `reports uncertainty`

#### Active exploration

- [Explorative Grasping Referred Objects With Weak Stiffness via Vision-Language-Tactile Fusion](https://doi.org/10.1109/tie.2026.3658641). IEEE Transactions on Industrial Electronics 2026. `interactive+passive` `stiffness`
- [Investigating Active Sampling for Hardness Classification with Vision-Based Tactile Sensors](https://arxiv.org/abs/2505.13231). arXiv 2025. `interactive` `stiffness` `reports uncertainty`
- [Learning to Double Guess: An Active Perception Approach for Estimating the Center of Mass of Arbitrary Objects](https://doi.org/10.1109/icra55743.2025.11127607). ICRA 2025. `interactive` `mass` `reports uncertainty`
- [SeeBelow: Sub-dermal 3D Reconstruction of Tumors with Surgical Robotic Palpation and Tactile Exploration](https://doi.org/10.1109/iros58592.2024.10801574). IROS 2024. `interactive+passive` `stiffness` `other property`
- [What Matters for Active Texture Recognition With Vision-Based Tactile Sensors](https://doi.org/10.1109/icra57147.2024.10610274). ICRA 2024. `interactive` `other property` `reports uncertainty`
- [Learning to See Physical Properties with Active Sensing Motor Policies](https://arxiv.org/abs/2311.01405). CoRL 2023. `interactive+passive` `friction` `other property`
- [Zero Moment Two Edge Pushing of Novel Objects With Center of Mass Estimation](https://doi.org/10.1109/tase.2022.3208739). IEEE Transactions on Automation Science and Engineering 2023. `interactive` `mass` `friction` `reports uncertainty`
- [Deformable Elasto-Plastic Object Shaping using an Elastic Hand and Model-Based Reinforcement Learning](https://doi.org/10.1109/iros51168.2021.9636808). IROS 2021. `interactive` `stiffness` `viscosity`
- [Online Information-Aware Motion Planning with Inertial Parameter Learning for Robotic Free-Flyers](https://doi.org/10.1109/iros51168.2021.9636325). IROS 2021. `interactive` `mass` `reports uncertainty`
- [Task and Material Properties Interactively Affect Softness Explorations Along Different Dimensions](https://doi.org/10.1109/toh.2021.3069626). IEEE Transactions on Haptics 2021. `interactive` `stiffness` `other property`
- [Active Clothing Material Perception Using Tactile Sensing and Deep Learning](https://doi.org/10.1109/icra.2018.8461164). ICRA 2018. `interactive+passive` `stiffness` `other property` `material class`
- [Active Haptic Exploration of Softness: Indentation Force Is Systematically Related to Prediction, Sensation and Motivation](https://doi.org/10.3389/fnint.2018.00059). Frontiers in Integrative Neuroscience 2018. `interactive` `stiffness`
- [Trajectory-Optimized Sensing for Active Search of Tissue Abnormalities in Robotic Surgery](https://doi.org/10.1109/icra.2018.8460936). ICRA 2018. `interactive` `stiffness` `reports uncertainty`
- [Bayesian Exploration for Intelligent Identification of Textures](https://doi.org/10.3389/fnbot.2012.00004). Frontiers in Neurorobotics 2012. `interactive` `other property` `reports uncertainty`
- [Use of tactile feedback to control exploratory movements to characterize object compliance](https://doi.org/10.3389/fnbot.2012.00007). Frontiers in Neurorobotics 2012. `interactive` `stiffness`
- [Hand movements: a window into haptic object recognition](https://doi.org/10.1016/0010-0285(87)90008-9). Cognitive Psychology 1987. `interactive` `material class` `other property`

## Surveys

- [A Survey on Robotic Manipulation of Deformable Objects: Recent Advances, Open Challenges and New Frontiers](https://doi.org/10.1016/j.neucom.2026.134058). Neurocomputing 2026.
- [A Survey on Vision--Language--Action Models for Embodied AI](https://doi.org/10.1109/tnnls.2025.3650584). IEEE Transactions on Neural Networks and Learning Systems 2026.
- [Aligning Perception, Reasoning, Modeling and Interaction: A Survey on Physical AI](https://doi.org/10.1109/tpami.2026.3703038). IEEE Transactions on Pattern Analysis and Machine Intelligence 2026.
- [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732). arXiv 2025.
- [A Survey on World Models Grounded in Acoustic Physical Information](https://arxiv.org/abs/2506.13833). arXiv 2025.
- [A Survey: Learning Embodied Intelligence from Physical Simulators and World Models](https://arxiv.org/abs/2507.00917). arXiv 2025.
- [Aligning Cyber Space With Physical World: A Comprehensive Survey on Embodied AI](https://doi.org/10.1109/tmech.2025.3574943). IEEE/ASME Transactions on Mechatronics 2025.
- [Embodied Intelligence: A Synergy of Morphology, Action, Perception and Learning](https://doi.org/10.1145/3717059). ACM Computing Surveys 2025.
- [A comprehensive review of robot intelligent grasping based on tactile perception](https://doi.org/10.1016/j.rcim.2024.102792). Robotics and Computer-Integrated Manufacturing 2024.
- [Tactile Feedback in Robot‐Assisted Minimally Invasive Surgery: A Systematic Review](https://doi.org/10.1002/rcs.70019). The International Journal of Medical Robotics and Computer Assisted Surgery 2024.
- [Large Language Models for Robotics: A Survey](https://arxiv.org/abs/2311.07226). arXiv 2023.
- [Tactile-Sensing Technologies: Trends, Challenges and Outlook in Agri-Food Manipulation](https://doi.org/10.3390/s23177362). Sensors 2023. `stiffness` `other property`
- [Skin and Mechanoreceptor Contribution to Tactile Input for Perception: A Review of Simulation Models](https://doi.org/10.3389/fnhum.2022.862344). Frontiers in Human Neuroscience 2022.
- [Fusing Dexterity and Perception for Soft Robot-Assisted Minimally Invasive Surgery: What We Learnt from STIFF-FLOP](https://doi.org/10.3390/app11146586). Applied Sciences 2021.
- [Soft Biomimetic Optical Tactile Sensing With the TacTip: A Review](https://doi.org/10.1109/jsen.2021.3100645). IEEE Sensors Journal 2021.
- [A Review of Tactile Information: Perception and Action Through Touch](https://doi.org/10.1109/tro.2020.3003230). IEEE Transactions on Robotics 2020.
- [Estimation and Exploitation of Objects' Inertial Parameters in Robotic Grasping and Manipulation: A Survey](https://doi.org/10.1016/j.robot.2019.103374). Robotics and Autonomous Systems 2020. `mass` `other property`
- [Robotic manipulation and sensing of deformable objects in domestic and industrial applications: a survey](https://doi.org/10.1177/0278364918779698). The International Journal of Robotics Research 2018.
- [Tactile Sensors for Friction Estimation and Incipient Slip Detection—Toward Dexterous Robotic Manipulation: A Review](https://doi.org/10.1109/jsen.2018.2868340). IEEE Sensors Journal 2018. `friction`
- [Robotic Tactile Perception of Object Properties: A Review](https://doi.org/10.1016/j.mechatronics.2017.11.002). Mechatronics 2017.
- [Artificial skin and tactile sensing for socially interactive robots: A review](https://doi.org/10.1016/j.robot.2014.09.008). Robotics and Autonomous Systems 2015.
- [Tactile sensing in dexterous robot hands - Review](https://doi.org/10.1016/j.robot.2015.07.015). Robotics and Autonomous Systems 2015.
- [A review of tactile sensing technologies with applications in biomedical engineering](https://doi.org/10.1016/j.sna.2012.02.051). Sensors and Actuators A: Physical 2012.
- [Tactile sensing for dexterous in-hand manipulation in robotics-A review](https://doi.org/10.1016/j.sna.2011.02.038). Sensors and Actuators A: Physical 2011.

## Other related work

- [Frictional instabilities as an alternative to friction coefficient in fine touch perception](https://doi.org/10.7554/elife.104543). eLife 2026. `interactive` `friction`
- [Planning and Control for Deformable Linear Object Manipulation](https://doi.org/10.1109/tase.2025.3635685). IEEE Transactions on Automation Science and Engineering 2026. `interactive+passive` `stiffness` `other property`
- [ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills](https://doi.org/10.15607/rss.2025.xxi.066). RSS 2025.
- [Impact of Static Friction on Sim2Real in Robotic Reinforcement Learning](https://doi.org/10.1109/iros60139.2025.11246554). IROS 2025. `friction`
- [Jade: A Differentiable Physics Engine for Articulated Rigid Bodies with Intersection-Free Frictional Contact](https://doi.org/10.1109/icra57147.2024.10610750). ICRA 2024.
- [NeuralFeels with neural fields: Visuotactile perception for in-hand manipulation](https://doi.org/10.1126/scirobotics.adl0628). Science Robotics 2024. `interactive+passive` `other property`
- [Reconciling Reality through Simulation: A Real-to-Sim-to-Real Approach for Robust Manipulation](https://doi.org/10.15607/rss.2024.xx.015). RSS 2024.
- [Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners](https://arxiv.org/abs/2307.01928). CoRL 2023. `reports uncertainty`
- [Self-Supervised Learning of State Estimation for Manipulating Deformable Linear Objects](https://doi.org/10.1109/lra.2020.2969931). IEEE Robotics and Automation Letters 2020. `passive` `other property`
- [Visuo-Haptic Discrimination of Viscoelastic Materials](https://doi.org/10.1109/toh.2019.2924212). IEEE Transactions on Haptics 2019. `interactive` `viscosity`
- [Contact geometry and mechanics predict friction forces during tactile surface exploration](https://doi.org/10.1038/s41598-018-23150-7). Scientific Reports 2018. `interactive` `friction`

## Data and code

The coded table behind this list and the scripts that reproduce the survey's statistics and figures.

| Path | What it is |
|---|---|
| `data/papers.csv` | One row per paper: coded fields and derived flags |
| `data/coding_scheme.md` | Definition of every column and how the coding was done |
| `data/search_protocol.md` | Search queries, hit counts, selection rules and exclusions |
| `code/stats.py` | Reproduces the statistics quoted in the survey |
| `code/make_figs.py` | Regenerates the pgfplots and TikZ code of the data figures |
| `code/check_propositions.py` | Numerical checks of the three propositions (needs NumPy) |
| `code/search.py`, `code/screen.py` | Semantic Scholar search queries and candidate scoring |
| `code/make_readme.py` | Builds this README from `data/papers.csv` |

```bash
python3 code/stats.py data/papers.csv
python3 code/make_figs.py data/papers.csv figures
python3 code/check_propositions.py
python3 code/make_readme.py data/papers.csv > README.md
```

The coding is at the level of abstracts, not full texts. It was produced with a large language model and checked by the author, as described in `data/coding_scheme.md`. Rerunning the search gives different results because the Semantic Scholar index changes; `data/search_protocol.md` lists the manual steps.

## Citation

If this list or the data help your work, please cite the survey:

```bibtex
@misc{{Lee2026Seeing,
  title  = {{Seeing Is Not Feeling: Identifiability and Uncertainty of Physical Properties for World Models and Embodied AI}},
  author = {{Lee, Yangming}},
  year   = {{2026}},
  note   = {{Under review}}
}}
```

## License

Code: MIT (`LICENSE`). Data in `data/`: CC BY 4.0 (`data/LICENSE`).
