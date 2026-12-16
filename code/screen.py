import argparse, csv, json, math, re, sys, time, urllib.parse, urllib.request
from collections import Counter

QUOTA = {"A": 80, "B": 50, "C": 30, "D": 25, "E": 30, "F": 25}
PROP = (r"stiff|elastic|young.?s modulus|compliance|hardness|softness|friction|\bmass\b|inertia|cent(er|re) of mass|viscos|damping|density|"
        r"material propert|physical propert|object propert|physical parameter|mechanical propert|material parameter|firmness|ripeness|weight|"
        r"deformab|physical attribute|physical (properties|quantities)|intrinsic propert|material (recognition|classification|identification)")
EST = r"estimat|identif|percei|percept|infer|recogni|classif|predict|measur|learn|characteri[sz]|discriminat|sens(e|ing|or)|assess|detect|reason|understand|explor|probe|probing"
ROBOTW = r"robot|gripper|manipulat|\bhand\b|grasp|tactile|haptic|finger|touch|interactive|interaction|press|squeez|poke|push"
SCENE = {
    "A": ROBOTW,
    "B": r"video|visual|vision|image|camera|audio|sound|acoustic|language|VLM|LLM|physics|simulat|world model|neural|NeRF|gaussian|observ|watching|scene",
    "C": r"palpat|tissue|tumou?r|nodule|organ|surg|medical|lump|inclusion|breast|prostate|liver|clinical|patient|abdominal|lesion|minimally invasive",
    "D": r"fruit|produce|tomato|strawberr|apple|kiwi|avocado|peach|mango|food|agri|harvest|crop|vegetable|berry|pear|plum|grape|citrus|banana|meat",
    "E": r"identifiab|observab|excitation|uncertaint|error|bias|calibrat|active|information gain|bayesian|cram[eé]r|confidence|probabilistic|accuracy|optimal (experiment|design)|exploration|drift",
    "F": r"survey|review|overview|tutorial|dataset|benchmark|data set",
}
OFF = (r"variable stiffness actuator|stiffness (control|modell?ing|identification) of (the )?(industrial|serial|parallel|machining)|joint stiffness|impedance control|"
       r"machining|milling|\bcable[- ]driven\b|exoskeleton|prosthe|wheel|vehicle|legged|locomotion|walking|quadruped|humanoid gait|tire|road|"
       r"stiffness of (the )?(robot|manipulator)|robot stiffness|cartesian stiffness|stiffness matrix of|antenna|thermal conductivity|"
       r"bone mineral|osteopor|cartilage|arterial|blood pressure|rheolog|polymer|composite laminate|concrete|soil|asphalt|battery|textile fabric|"
       r"COVID|cancer cells?|cell stiffness|atomic force|AFM|nanoindent|magnetic resonance elastography|shear wave elastography|ultrasound elastography|"
       r"design of (a|an) (soft )?(gripper|hand|actuator)|actuator design|fabrication of|3D[- ]print")
CONTEXT = (r"robot|manipulat|grasp|gripper|tactile|haptic|embodied|palpat|surg|harvest|intuitive physics|physical (reasoning|understanding|scene|commonsense)|"
           r"world model|interactive perception|end[- ]effector|finger|in-hand|deformable object|real-to-sim|real2sim|differentiable (physics|simulat)")
NOISE = (r"galax|stellar|cosmic|solar|astro|rock mass|volcan|eruption|alloy|nanotube|atomistic|crystal|composite|spectromet|chromatograph|isotop|"
         r"greenhouse gas|climate|mammogra|\bCT\b|MRI|X-ray|proton therapy|knowledge conflict|probability mass|policy optimi|battery|bridge|"
         r"visual[- ]inertial|odometry|\bIMU\b|inertial measurement|navigation|localization|SLAM|bone|gene|protein|mice|clinical trial|"
         r"virtual reality|\bVR\b|pseudo-haptic|myoelectric|electrotactile|nerve stimulation|fMRI|brain|pleasantness|wetness|affective|"
         r"sensory substitution|oral|gustatory|mechanobiology|extracellular matrix|microenvironment|elastic band|path planning|"
         r"wear|collision detection|vibration prediction|space manipulator|aerial|SCARA|serial robots?|industrial robots?|joint friction|"
         r"variable stiffness (joint|gripper|continuum|actuator|robotic probe|adaptive)|stiffness tuning|soft robotic manipulators")
SENSORMAT = r"triboelectric|iontronic|nanofiber|nanosheet|liquid metal|e-?skin|electronic skin|hydrogel|magnetoelastic|self-powered|bionic|skin-inspired|piezoelectric spiral"
HUMAN = (r"perception of|perceived|perceptual|psychophys|\bhumans?\b|\busers?\b|aging|gender|neural substrates|sound symbolism|augmented reality|"
         r"bouba|elderly|bed bathing|service robot|olympiad|text-to-image|multiplayer|racing|gouge|dyes|molecular|space robotics|fiber optic|"
         r"rehabilitation|orthosis|gait|lidar|navigator|ground robots|tracking control|\bBIM\b|chromatic|coffee|visualization")
MANUAL_EXCLUDE = ["rockfall", "geoscientific", "seldi", "spacecraft", "lightweight optimization", "ankle torque", "soft matter",
                  "moisture content", "sliding mode", "disturbance observer", "magnetometer", "special orthogonal group",
                  "visual–inertial rigs", "inertial sensors on robotic manipulators", "temperature on tactile softness",
                  "age-related changes", "veterinarians", "adaptive control of robot manipulators", "flawed mental model",
                  "ensemble physics", "nuclear lamin", "consensus control", "end-effector force estimation", "external force estimation", "causal action effect", "postoperative en", "third-grade fluid", "self-supervised depth estimation based on camera",
                  "fault-tolerant control of anthropomorphic", "madness of the crowd", "neutrino", "collider-bench", "omnicrawler",
                  "multi-channel eeg", "smart stiffness of soft robotic gripper"]
VISION_DET = r"YOLO|RT-DETR|detection algorithm|counting|lightweight"
NONRESEARCH = r"^(editorial|preface|correction|erratum|retraction|guest editorial|introduction to the special)"
SEEDS = [("F", "ARXIV:2510.04978"), ("F", "ARXIV:2510.16732"), ("F", "ARXIV:2506.13833"), ("D", "PMCID:10490130"),
         ("F", "ARXIV:1711.03810"), ("F", "ARXIV:2312.10419"), ("C", "PMCID:11268415"), ("C", "PMCID:9694668")]
SEED_TITLES = [("C", "Soft-Tipped Sensor With Compliance Control for Elasticity Sensing and Palpation"),
               ("A", "Hand movements: a window into haptic object recognition"),
               ("A", "Estimation of inertial parameters of manipulator loads and links"),
               ("B", "Galileo: Perceiving physical object properties by integrating a physics engine with deep learning"),
               ("F", "ObjectFolder 2.0: A Multisensory Object Dataset for Sim2Real Transfer"),
               ("F", "Physion: Evaluating Physical Prediction from Vision in Humans and Machines"),
               ("D", "Tactile-Sensing Technologies: Trends, Challenges and Outlook in Agri-Food Manipulation")]
PROPE = (r"stiff|elastic|young.?s modulus|compliance(?! control)|hardness|softness|friction|\bmass\b|inertial param|cent(er|re) of mass|viscos|damping|"
         r"material propert|physical propert|object propert|physical parameter|mechanical propert|material parameter|firmness|ripeness|"
         r"material (recognition|classification|identification|perception)|payload|texture")
UQ = (r"uncertaint|confiden|bayesian|probabilist|posterior|gaussian process|\berror|\bbias|identifiab|observab|ambigu|ill-posed|excitation|"
      r"active (percep|explor|touch|haptic|tactile|learning|search|sensing|inference)|information gain|explor|next[- ]best|calibrat|"
      r"varian|likelihood|repeatab|cram[eé]r|interactive percep")
OFFE = (r"variable stiffness|stiffness (control|model)|compliance control|actuator|shape memory|dielectric|biped|humanoid|state estimation|"
        r"formation|gesture|joint axis|visual cortex|primate|rockwell|indenters?\b.*calibrat|orbit|spine|\bcells?\b|fetal|ultrasound|"
        r"motion planning|routing|registration|template|interrater|parsing|encoder|industrial|time-delay control|payload (variation|adaptation)|energy harvesting|"
        r"perception limits|feedback improves|force closure|large load|joint torque sensors|EEG|electroencephal|forearm|neural correlates|"
        r"hedonic|participant|metamaterial|pendulum|stiffness perception|perception relies|ionic skin|magnetostrictive|mechanoreceptor|"
        r"contact force estimation|curious|singularity")
OBJ = r"object|grasp|in-hand|payload|\bload\b|tissue|fruit|material|deformable|contact|tactile|haptic|palpat|push|probe|indent"
SELF = (r"robot'?s? (own )?dynamic|manipulator dynamic|dynamic (model|parameter)s? (identification|estimation) (of|for) (a|an|the)? ?(\d+-dof |lightweight |industrial |serial |collaborative )?(robot|manipulator)|"
        r"robot (dynamic|inertial) (parameter|model)|joint friction|friction compensation|\blinks?\b|humanoid|base ?link|motor|gearbox|servo|kinematic calibration|"
        r"robot calibration|industrial robot|\d-dof|lugre|tendon-driven|space robot|legged|quadruped|accelerometer|kinematic chain|teleoperat|dyadic|impedance")
E_EXCLUDE = ["real-time haptic training", "vibration isolator", "touchroller", "rigid body pose", "exploratory action selection to learn object properties"]
QUOTA_E2 = 31


def s2(path, data=None):
    for i in range(6):
        try:
            req = urllib.request.Request("https://api.semanticscholar.org/graph/v1/" + path, data=data,
                                         headers={"User-Agent": "survey-lit/0.1", "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:
            time.sleep(4 * (i + 1))
    return None


def to_row(x, block):
    ext = x.get("externalIds") or {}
    doi = (ext.get("DOI") or "").lower()
    return {"s2id": x["paperId"], "block": block, "queries": "seed", "title": " ".join((x.get("title") or "").split()),
            "authors": ", ".join(a.get("name", "") for a in (x.get("authors") or [])[:8]), "year": x.get("year") or "",
            "venue": x.get("venue") or "", "doi": "" if doi.startswith("10.48550") else doi, "arxiv": ext.get("ArXiv", ""),
            "dblp": ext.get("DBLP", ""), "pmcid": ("PMC" + str(ext["PubMedCentral"])) if ext.get("PubMedCentral") else "",
            "oa_pdf": (x.get("openAccessPdf") or {}).get("url") or "", "pubtype": ";".join(x.get("publicationTypes") or []),
            "cited_by": x.get("citationCount") or 0, "abstract": " ".join((x.get("abstract") or "").split())}


def score(r):
    ti, ab, b = r["title"], r["abstract"], r["block"]
    has_prop = bool(re.search(PROP, ti, re.I))
    has_scene = bool(re.search(SCENE[b], ti, re.I))
    has_est = bool(re.search(EST, ti, re.I))
    rel = 0.0
    if b == "F":
        rel = 3 * has_scene + 2 * bool(re.search(PROP + r"|tactile|haptic|physic|palpat|deformable", ti, re.I))
    else:
        rel = 3 * has_prop + 2 * has_scene + 1 * has_est
        if b in ("C", "D"):
            rel += 1 * bool(re.search(ROBOTW, ti, re.I))
        if b == "E" and not has_prop:
            rel -= 4
        rel += 0.3 * min(len(re.findall(PROP, ab, re.I)), 4)
    if re.search(OFF, ti, re.I):
        rel -= 6
    if not re.search(CONTEXT, ti + " " + ab, re.I):
        rel -= 8
    if re.search(NOISE, ti, re.I):
        rel -= 8
    if re.search(HUMAN, ti, re.I):
        rel -= 6
    if re.search(SENSORMAT, ti, re.I):
        rel -= 2.5
    if b == "D" and re.search(VISION_DET, ti, re.I):
        rel -= 4
    if re.search(NONRESEARCH, ti.strip(), re.I) or not ti.strip():
        rel -= 20
    y = int(r["year"] or 0)
    rec = 1.5 if y >= 2024 else (0.7 if y >= 2022 else 0)
    return round(2 * rel + 0.7 * math.log1p(int(r["cited_by"] or 0)) + rec, 2)


def score_e(r):
    ti, ab = r["title"], r["abstract"]
    prop_t, prop_a = bool(re.search(PROPE, ti, re.I)), len(re.findall(PROPE, ab, re.I))
    uq_t, uq_a = bool(re.search(UQ, ti, re.I)), len(re.findall(UQ, ab, re.I))
    obj_t = bool(re.search(OBJ, ti, re.I))
    rel = 3 * prop_t + 3 * uq_t + 1.5 * obj_t + 0.4 * min(prop_a, 4) + 0.4 * min(uq_a, 4)
    if not prop_t and prop_a == 0:
        rel -= 6
    if re.search(SELF, ti, re.I) and not re.search(r"object|payload|\bload\b", ti, re.I):
        rel -= 8
    if re.search(OFFE, ti, re.I):
        rel -= 8
    if re.search(OFF, ti, re.I):
        rel -= 6
    if not re.search(CONTEXT, ti + " " + ab, re.I):
        rel -= 8
    if re.search(NOISE, ti, re.I):
        rel -= 8
    if re.search(HUMAN, ti, re.I):
        rel -= 6
    if re.search(SENSORMAT, ti, re.I):
        rel -= 2.5
    if re.search(NONRESEARCH, ti.strip(), re.I) or not ti.strip():
        rel -= 20
    y = int(r["year"] or 0)
    rec = 1.5 if y >= 2024 else (0.7 if y >= 2022 else 0)
    return round(2 * rel + 0.7 * math.log1p(int(r["cited_by"] or 0)) + rec, 2)


def tkey(t):
    return re.sub(r"\W+", "", t.lower())[:90]


def seeds():
    f = "title,abstract,year,venue,citationCount,externalIds,openAccessPdf,publicationTypes,authors"
    out = []
    res = s2(f"paper/batch?fields={f}", json.dumps({"ids": [i for _, i in SEEDS]}).encode()) or []
    for (b, _), x in zip(SEEDS, res):
        if x:
            out.append(to_row(x, b))
    for b, q in SEED_TITLES:
        d = s2(f"paper/search/bulk?fields={f}&query=" + urllib.parse.quote('"' + q + '"'))
        hit = [x for x in (d or {}).get("data") or [] if x.get("title")]
        if hit:
            out.append(to_row(max(hit, key=lambda x: x.get("citationCount") or 0), b))
        time.sleep(3)
    return out


def select_main(cands):
    rows = list(csv.DictReader(open(cands)))
    sd = seeds()
    seed_ids = {r["s2id"] for r in sd}
    byid = {r["s2id"]: r for r in rows}
    for r in sd:
        if r["s2id"] in byid:
            byid[r["s2id"]]["block"] = r["block"]
        else:
            rows.append(r)
    seen, pool = set(), []
    for r in sorted(rows, key=lambda r: -int(r["cited_by"] or 0)):
        k = tkey(r["title"])
        if k in seen or any(x in r["title"].lower() for x in MANUAL_EXCLUDE):
            continue
        seen.add(k)
        r["score"] = score(r) + (100 if r["s2id"] in seed_ids else 0)
        pool.append(r)
    sel = []
    for b, q in QUOTA.items():
        pick = sorted([r for r in pool if r["block"] == b], key=lambda r: -r["score"])[:q]
        for i, r in enumerate(pick, 1):
            r["rank"] = i
        sel += pick
    return sel


def select_e2(cands_main, cands_e2, taken_rows):
    old_e = {"identifiability", "uq_est", "active_explore", "tactile_calib"}
    taken = {r["s2id"] for r in taken_rows} | {tkey(r["title"]) for r in taken_rows}
    cand = list(csv.DictReader(open(cands_e2)))
    cand += [r for r in csv.DictReader(open(cands_main)) if set(r["queries"].split(";")) & old_e]
    pool, seen = [], set()
    for r in sorted(cand, key=lambda r: -int(r["cited_by"] or 0)):
        k = tkey(r["title"])
        if k in seen or k in taken or r["s2id"] in taken or any(x in r["title"].lower() for x in MANUAL_EXCLUDE + E_EXCLUDE):
            continue
        seen.add(k)
        r["score"] = score_e(r)
        pool.append(r)
    pick = sorted(pool, key=lambda r: -r["score"])[:QUOTA_E2]
    for i, r in enumerate(pick, 1):
        r.update(block="E", rank=i)
    return pick


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("candidates")
    ap.add_argument("candidates_e2")
    ap.add_argument("out")
    a = ap.parse_args()
    sel = select_main(a.candidates)
    rest = [r for r in sel if r["block"] != "E"]
    sel = rest + select_e2(a.candidates, a.candidates_e2, rest)
    fields = ["block", "rank", "score", "year", "title", "authors", "venue", "doi", "arxiv", "s2id"]
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(sel)
    print(dict(Counter(r["block"] for r in sel)), file=sys.stderr)
