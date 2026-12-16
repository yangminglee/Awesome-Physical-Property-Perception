# Coding scheme for `papers.csv`

Each of the 253 papers was coded from its abstract (or, when the abstract was missing, from the first two pages of the PDF; see `source`). Coding used only that text: anything not stated there is recorded as "not reported" or "not mentioned". Numbers are copied as written, with units and metric names. Coding was done with a large language model (Claude, Anthropic) under the rules below and then checked by the author: every number in `result` was found in the abstract, every paper coded as reporting uncertainty was verified, papers coded as not reporting it whose abstracts contained related keywords were rechecked, and about 35 entries the model flagged as uncertain were reviewed by hand. The nine tactile and force VLA papers were checked against their full-text evaluations. Statistics are therefore abstract-level, not full-text.

Framework: Intervene-to-Identify (I2I) treats physical-property estimation as identification of latent physical parameters θ. Passive observation (P) means looking without touching; without a known force, stiffness and similar parameters are identifiable only up to scale or from category priors. Pressing, squeezing, pushing, shaking or tapping is an intervention (I); watching the deformation one's own press causes is intervention plus passive observation (IP).

| Column | Values |
|---|---|
| key | BibTeX key |
| block | Search block: A tactile and interactive, B passive observation, C medical, D agriculture and food, E error, uncertainty and identifiability, F surveys and datasets, H recent high-profile anchors |
| year, title, venue, doi, arxiv | Bibliographic data |
| obs | P / I / IP / NA (reviews, datasets, sensor designs and benchmarks that estimate no parameter are NA) |
| sensing | Any of vision, depth, video, tactile, force, proprio, audio, language, other (semicolon-separated) |
| params | Any of K (stiffness, hardness, elastic modulus, compliance), M (mass, inertia, center of mass), F (friction), V (viscosity, damping, viscoelasticity), C (material category), O (other: ripeness, density, texture, physical commonsense) |
| params_note | The specific quantity |
| output_type | continuous / classification / generative / benchmark / review / dataset / sensor / control |
| method | Method in a few words |
| model | Physical model or prior (Hertz, linear spring, FEM, MPM, rigid-body simulation, differentiable simulation, learned latent, category prior, LLM prior, not stated, ...) |
| result | Reported performance (metric and value), or "not reported in abstract" |
| ground_truth | How ground truth was measured (instrument, nominal value, human labels, categories), or "not reported" |
| uncertainty | "yes: <how>" (interval, variance, posterior, Bayesian, confidence, conformal prediction, ...) or "none" |
| error_sources | Error sources named in the text, each as a code plus a short reason: G geometry (curvature, thickness, contact angle, shape), S sensing (calibration, drift, noise, hysteresis), T timing (synchronization, sampling), A action (probing strategy, speed, stopping threshold), M model mismatch (linearity, Hertz, inhomogeneity), D data (out of distribution, labels, ground truth), U unidentifiability (coupled parameters); "not mentioned" if none |
| objects | Number and kind of objects, if stated |
| scene | household / industrial / medical / agri-food / general / simulation / multiple |
| limitation | One sentence; "(stated)" if the paper says it, "(inferred)" if inferred from the text |
| i2i | Position in I2I (passive prior, passive natural excitation, differentiable-physics point estimate, identification with posterior, learned tactile regression, press-and-fit model, classification, inertial identification, active exploration, tactile/force VLA, tactile foundation model, world model, VLM reasoning, benchmark, review, sensor, other, human comparison) plus the questions it bears on: Q1 can world models learn physics from video; Q2 can large models reason about physical properties; Q3 are digital twins physically faithful; Q4 do VLAs need touch; Q5 how certain are robots about physical parameters |
| source | abstract, pdf_p1-2 (first two PDF pages) or pdf_eval (evaluation section) |

Derived columns (computed from the coded columns; `code/stats.py` uses only these):

| Column | Rule |
|---|---|
| family | Method family used in Figures 1 and 3; empty for reviews and untagged papers |
| estimation | 1 if obs is P, I or IP (the 192 estimation papers) |
| reports_uncertainty | 1 if uncertainty is "yes" |
| ground_truth_stated | 1 if the abstract says how ground truth was obtained |
| instrument_ground_truth | 1 if that ground truth is an instrument measurement (durometer, testing machine, penetrometer, texture analyzer, force sensor, scale, rheometer, nominal modulus) |
| label_ground_truth | 1 if it is a category label, human rating or simulation value instead |
| result_reported | 1 if the abstract gives a performance number |
| error_codes | The error-source codes named (semicolon-separated) |
