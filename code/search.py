import argparse, csv, json, sys, time, urllib.parse, urllib.request
from pathlib import Path

UA = {"User-Agent": "survey-lit-search/0.1"}
CAP = 2000
FIELDS = "title,abstract,year,venue,publicationVenue,citationCount,externalIds,openAccessPdf,publicationTypes,authors"
ROB = '(robot | robotic | robots | gripper | manipulator | manipulation | "robot hand")'
EST = "(estimation | estimate | estimating | identification | identify | perception | inference | infer | recognition | classification | prediction)"
STIFF = '(stiffness | elasticity | "Young\'s modulus" | compliance | hardness | softness | elastic | "elastic modulus")'
QUERIES = [
    ("A", "stiffness_robot", 2000, f"{ROB} + {STIFF} + {EST} + (object | objects | material | materials)"),
    ("A", "friction_robot", 2000, f'{ROB} + (friction | "friction coefficient" | slip) + {EST} + (object | objects | surface | grasp)'),
    ("A", "inertia_robot", 2000, f'{ROB} + ("inertial parameters" | mass | "center of mass" | "centre of mass" | inertia) + (estimation | identification) + (object | payload | load)'),
    ("A", "tactile_props", 2005, '(tactile | haptic | "force sensing" | "force/torque") + ("object properties" | "material properties" | "physical properties" | "material recognition" | "physical parameters" | "mechanical properties")'),
    ("A", "viscous_robot", 2005, f'{ROB} + (viscosity | viscoelastic | viscoelasticity | damping | "liquid properties" | granular) + {EST}'),
    ("A", "interactive_perc", 2005, '("interactive perception" | "exploratory procedures" | "exploratory procedure" | "exploratory actions" | "haptic exploration") + (properties | property | physical | stiffness | friction | mass)'),
    ("B", "vision_props", 2015, '("physical properties" | "physical parameters" | "material properties" | "physical attributes" | "material parameters") + (video | visual | vision | image | images) + (estimation | inference | infer | estimating | predict | prediction)'),
    ("B", "diffsim_sysid", 2015, '("differentiable physics" | "differentiable simulation" | "differentiable simulator" | "system identification" | "real-to-sim" | real2sim | "inverse physics") + (stiffness | friction | mass | elasticity | "physical parameters" | "material parameters" | "physical properties") + (robot | robotic | vision | video | visual)'),
    ("B", "audio_props", 2015, '(audio | acoustic | sound | sounds | "impact sound") + (material | materials | "physical properties" | stiffness | mass) + (robot | robotic | inference | estimation | perception | recognition)'),
    ("B", "intuitive_phys", 2015, '("intuitive physics" | "physical reasoning" | "physical understanding" | "physical scene understanding" | "physical commonsense") + (mass | friction | "physical properties" | elasticity | stiffness | parameters)'),
    ("B", "fm_phys", 2021, '("vision-language" | VLM | VLMs | "large language model" | LLM | "world model" | "world models" | "foundation model") + ("physical properties" | "physical parameters" | "material properties" | "physical concepts" | "physical attributes" | mass | friction | stiffness)'),
    ("C", "palpation", 2005, '(palpation | palpate) + (robot | robotic | teleoperated | teleoperation | tactile | haptic | "force feedback" | autonomous)'),
    ("C", "tissue_props", 2005, f'(tissue | tissues | organ | organs) + ("stiffness" | elasticity | "mechanical properties" | "material properties" | viscoelastic | "tissue parameters") + (robot | robotic | "minimally invasive" | tactile | "force sensing" | indentation) + {EST}'),
    ("C", "tumor_tactile", 2005, '(tumor | tumour | nodule | lump | "hard inclusion" | inclusion) + (tactile | haptic | palpation | stiffness) + (robot | robotic | sensor | "minimally invasive")'),
    ("D", "fruit_firmness", 2008, '(fruit | fruits | produce | vegetable | vegetables | tomato | strawberry | apple | kiwifruit | kiwi | avocado | peach | mango | food) + (firmness | ripeness | softness | stiffness | hardness | maturity) + (tactile | robot | robotic | gripper | grasp | grasping | "soft gripper")'),
    ("D", "agri_tactile", 2010, '(agricultural | agriculture | harvesting | harvest | "food handling" | food) + (tactile | haptic | "force sensing" | "force feedback") + (grasp | grasping | gripper | manipulation | robot | robotic)'),
    ("E", "identifiability", 2000, f'(identifiability | identifiable | observability | "persistent excitation" | "excitation trajectory" | "exciting trajectories") + (inertial | friction | stiffness | "physical parameters" | "dynamic parameters" | mass) + {ROB}'),
    ("E", "uq_est", 2005, f'(uncertainty | "error analysis" | "error propagation" | "estimation error" | bias | "confidence interval" | Bayesian | "Cramer-Rao" | "Cramér-Rao") + (stiffness | friction | "physical properties" | "inertial parameters" | "material properties" | mass) + (estimation | identification) + {ROB}'),
    ("E", "active_explore", 2005, '("active perception" | "active exploration" | "active touch" | "active learning" | "Bayesian exploration" | "information gain" | "optimal experiment design" | "experimental design") + (tactile | haptic | "physical properties" | stiffness | friction | mass | "object properties")'),
    ("E", "tactile_calib", 2010, '("tactile sensor" | "tactile sensors" | "vision-based tactile" | GelSight | DIGIT) + (calibration | "force estimation" | accuracy | error | drift | hysteresis | "sim-to-real")'),
    ("F", "surveys", 2010, '(survey | review | overview | tutorial) + ("tactile perception" | "haptic perception" | "physical properties" | "object properties" | "deformable objects" | "deformable object" | "physical AI" | "world models" | "intuitive physics" | palpation | "tactile sensing" | "physical reasoning") + (robot | robotic | robotics | embodied | "embodied AI")'),
    ("F", "datasets", 2015, '(dataset | benchmark | "data set") + ("physical properties" | "material properties" | "object properties" | "physical parameters" | "physical reasoning" | "physical understanding" | visuo-tactile | visuotactile | "tactile dataset" | "multisensory")'),
]

OBJPROP = ('(stiffness | elasticity | compliance | hardness | softness | friction | mass | "inertial parameters" | "physical properties" | '
           '"material properties" | "object properties" | "physical parameters" | "mechanical properties" | viscoelastic | firmness)')
ROBT = '(robot | robotic | robots | gripper | manipulator | "robot hand" | "tactile sensor" | "tactile sensing" | palpation | "in-hand")'
QUERIES_E2 = [
    ("obj_uq", 2005, '(uncertainty | confidence | Bayesian | probabilistic | "Gaussian process" | posterior | "error analysis" | "estimation error" | '
                     f'"measurement error" | "Cramer-Rao" | variance) + {OBJPROP} + {ROBT}'),
    ("active_obj", 2005, '("active perception" | "active exploration" | "active touch" | "active haptic" | "active tactile" | "information gain" | '
                         '"exploration strategy" | "exploratory action" | "action selection" | "Bayesian exploration" | "experimental design" | "next best touch") + '
                         f'({OBJPROP[1:-1]} | texture | "object recognition" | "material recognition") + {ROBT}'),
    ("ident_obj", 2000, '(identifiability | identifiable | observability | unobservable | ambiguity | "ill-posed" | "persistently exciting" | excitation) + '
                        '(stiffness | friction | mass | "inertial parameters" | "physical parameters" | "object parameters" | elasticity | "contact parameters") + '
                        '(object | objects | payload | grasped | "in-hand" | tactile | pushing | push | contact | manipulation) + ' + ROBT),
    ("sim_uq", 2015, '("domain randomization" | "system identification" | "real-to-sim" | real2sim | "parameter estimation" | "differentiable simulation" | "simulation-based inference") + '
                     '(uncertainty | posterior | Bayesian | "likelihood-free" | distribution | distributions) + '
                     '(friction | mass | stiffness | "physical parameters" | "dynamics parameters" | "object properties")'),
    ("probe_error", 2005, '(palpation | indentation | indenter | durometer | "tissue stiffness" | firmness | "stiffness estimation" | "stiffness measurement") + '
                          '(accuracy | error | errors | uncertainty | repeatability | curvature | "contact geometry" | "boundary conditions" | calibration | "contact angle") + '
                          '(robot | robotic | tactile | gripper | palpation)'),
]

HOT_PICKS = {
    "wm_video_phys": ('("world model" | "world models" | "video generation" | "video diffusion" | "video prediction") + (physics | physical | "physical laws" | "physical plausibility" | "physical commonsense")',
                      ["V-JEPA 2", "Cosmos World Foundation Model", "World Simulation with Video Foundation Models", "How Far is Video Generation from World Model",
                       "VideoPhy:", "Do generative video models understand physical", "PhysGen:", "PhysDreamer", "Towards World Simulator", "VBench-2.0",
                       "DINO-WM", "DreamDojo"]),
    "gs_physics": ('("Gaussian splatting" | "3D Gaussians" | NeRF | "neural radiance") + (physics | physical | "material properties" | elastic | dynamics | simulation)',
                   ["PhysGaussian", "VR-GS", "ManiGaussian"]),
    "vla_tactile": ('("vision-language-action" | VLA | "robot foundation model" | "generalist robot policy" | "robot policies") + (tactile | touch | force | haptic | "physical properties")',
                    ["ForceVLA:", "Tactile-VLA", "VTLA:", "VLA-Touch: Enhancing Vision-Language-Action Models with Dual", "OmniVTLA", "TA-VLA", "Beyond Sight",
                     "FTP-1", "TacVLA", "RoboScape"]),
    "tactile_fm": ('(tactile | touch | GelSight | "visuo-tactile") + ("foundation model" | "self-supervised" | "pretrained" | "representation learning" | "large language model" | "multimodal") + (representation | model | models)',
                   ["Binding Touch to Everything", "Sparsh", "A Touch, Vision, and Language Dataset", "Transferable Tactile Transformers", "AnyTouch",
                    "NeuralFeels", "Dexterity from Touch", "TacSL"]),
    "vlm_phys": ('("vision-language model" | VLM | VLMs | "multimodal large language" | MLLM | "large language model") + ("physical reasoning" | "physical understanding" | "physical properties" | "intuitive physics" | "physical commonsense" | "physics")',
                 ["Physically Grounded Vision-Language Models", "Cosmos-Reason1"]),
    "uq_vlm_robot": ('(uncertainty | calibration | "conformal prediction" | "know when they don\'t know" | hallucination) + (robot | robotic | embodied | "vision-language" | VLM | "language model") + (physical | manipulation | planning)',
                     ["Robots That Ask For Help"]),
    "real2sim_twin": ('("digital twin" | "real-to-sim" | real2sim | "real-to-sim-to-real" | "sim-to-real") + (physical | physics | "physical parameters" | "material" | deformable | identification)',
                      ["Reconciling Reality through Simulation", "ASAP: Aligning Simulation and Real-World Physics"]),
    "physical_ai": ('("physical AI" | "physical intelligence" | "embodied intelligence" | "embodied AI") + (survey | review | perspective | roadmap | benchmark)',
                    ["A Survey on Vision--Language--Action Models", "Large Language Models for Robotics: A Survey", "Embodied Intelligence: A Synergy"]),
}


def get(url, tries=8):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return json.load(r)
        except Exception as e:
            if i == tries - 1:
                raise
            time.sleep(min(4 * (i + 1) ** 2, 90))


def s2_bulk(query, y0):
    out, token, total = [], None, None
    while True:
        p = {"query": query, "fields": FIELDS, "year": f"{y0}-", "sort": "citationCount:desc"}
        if token:
            p["token"] = token
        d = get("https://api.semanticscholar.org/graph/v1/paper/search/bulk?" + urllib.parse.urlencode(p))
        total = d.get("total", 0)
        for x in d.get("data") or []:
            ext = x.get("externalIds") or {}
            doi = (ext.get("DOI") or "").lower()
            out.append({
                "s2id": x["paperId"], "title": " ".join((x.get("title") or "").split()),
                "authors": ", ".join(a.get("name", "") for a in (x.get("authors") or [])[:8]),
                "year": x.get("year") or "", "venue": x.get("venue") or ((x.get("publicationVenue") or {}).get("name") or ""),
                "doi": "" if doi.startswith("10.48550") else doi, "arxiv": ext.get("ArXiv", ""), "dblp": ext.get("DBLP", ""),
                "pmcid": ("PMC" + str(ext["PubMedCentral"])) if ext.get("PubMedCentral") else "",
                "oa_pdf": (x.get("openAccessPdf") or {}).get("url") or "",
                "pubtype": ";".join(x.get("publicationTypes") or []), "cited_by": x.get("citationCount") or 0,
                "abstract": " ".join((x.get("abstract") or "").split()),
            })
        token = d.get("token")
        if not token or len(out) >= CAP:
            return out[:CAP], total
        time.sleep(1.5)


FIELDS_OUT = ["block", "queries", "s2id", "year", "title", "authors", "venue", "doi", "arxiv", "dblp", "pmcid", "oa_pdf",
              "pubtype", "cited_by", "abstract"]


def run(queries, out):
    recs, log = {}, []
    for block, name, y0, q in queries:
        rows, n = s2_bulk(q, y0)
        log.append((block, name, y0, n, len(rows)))
        print(f"{block} {name:18s} {n:6d} kept {len(rows)}", file=sys.stderr)
        for r in rows:
            if r["s2id"] in recs:
                old = recs[r["s2id"]]
                old["queries"] = ";".join(sorted(set(old["queries"].split(";")) | {name}))
                old["block"] = min(old["block"], block)
            else:
                r.update(queries=name, block=block)
                recs[r["s2id"]] = r
        time.sleep(1.5)
    rows = sorted(recs.values(), key=lambda r: (r["block"], -int(r["cited_by"] or 0)))
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS_OUT, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"unique: {len(rows)}", file=sys.stderr)


def hot(out):
    global CAP
    CAP = 60
    new = []
    for sub, (q, wants) in HOT_PICKS.items():
        rows, _ = s2_bulk(q, 2023)
        for w in wants:
            hit = [r for r in rows if r["title"].lower().startswith(w.lower())]
            if hit:
                r = max(hit, key=lambda r: int(r["cited_by"] or 0))
                r.update(block="H", queries=sub)
                new.append(r)
            else:
                print("not found:", w, file=sys.stderr)
        time.sleep(1.5)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS_OUT, extrasaction="ignore")
        w.writeheader()
        w.writerows(new)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("round", choices=["main", "e2", "hot"])
    ap.add_argument("out")
    a = ap.parse_args()
    if a.round == "main":
        run(QUERIES, a.out)
    elif a.round == "e2":
        run([("E", n, y, q) for n, y, q in QUERIES_E2], a.out)
    else:
        hot(a.out)
