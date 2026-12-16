import csv, re, sys
from collections import defaultdict

QUESTIONS = [
    ("Q1", "Can world models learn physics from video?"),
    ("Q2", "Can large models reason about physical properties?"),
    ("Q3", "Are digital twins physically faithful?"),
    ("Q4", "Do vision-language-action models need touch?"),
    ("Q5", "How certain are robots about physical parameters?"),
]
GROUPS = [
    ("Passive estimation", ["Passive priors and natural excitation", "Benchmarks"]),
    ("World models, VLMs and digital twins", ["Video world models", "VLM and LLM reasoning", "Differentiable physics, 3DGS, twins"]),
    ("Tactile VLAs and tactile foundation models", ["Tactile and force VLAs", "Tactile foundation models"]),
    ("Interactive estimation", ["Press and fit a model", "Learned tactile regression", "Property classification",
                                "Inertial identification", "New tactile sensors"]),
    ("Uncertainty and active probing", ["Identification with a posterior", "Active exploration"]),
]
OBS = {"P": "passive", "I": "interactive", "IP": "interactive+passive"}
PARAMS = {"K": "stiffness", "M": "mass", "F": "friction", "V": "viscosity", "C": "material class", "O": "other property"}
SHORT = [(r"Neural Information Processing Systems", "NeurIPS"), (r"ECCV", "ECCV"), (r"Robotics: Science and Systems", "RSS"),
         (r"Computer Vision and Pattern Recognition", "CVPR"), (r"arXiv", "arXiv"), (r"Computer Graphics and Interactive Techniques", "SIGGRAPH"),
         (r"Intelligent Robots and Systems", "IROS"), (r"International Conference on Robotics and Automation", "ICRA")]


def slug(s):
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")


def venue(v):
    for pat, short in SHORT:
        if re.search(pat, v):
            return short
    m = re.search(r"\(([A-Z][A-Za-z/-]+)\)\s*$", v)
    if m and re.search(r"Conference|Proceedings|Workshop|Symposium", v):
        return m.group(1)
    return re.sub(r"^\d{4}\s+", "", v)


def line(r):
    tags = []
    if r["obs"] in OBS:
        tags.append(OBS[r["obs"]])
    tags += [PARAMS[p] for p in r["params"].split(";") if p in PARAMS]
    if r["reports_uncertainty"] == "1":
        tags.append("reports uncertainty")
    if r["instrument_ground_truth"] == "1":
        tags.append("instrument ground truth")
    v = venue(r["venue"])
    where = f"{v} {r['pub_year']}" if v else r["pub_year"]
    t = " ".join(f"`{x}`" for x in tags)
    return f"- [{r['title'].rstrip('.')}]({r['url']}). {where}. {t}".rstrip()


def block(rows):
    return "\n".join(line(r) for r in sorted(rows, key=lambda r: (-int(r["pub_year"]), r["title"].lower())))


HEAD = """# Awesome Physical Property Perception [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of {n} papers on how robots and AI models perceive stiffness, mass, friction and other physical properties, from tactile sensing and interactive perception to video world models, vision-language models, digital twins and tactile vision-language-action (VLA) models. Each paper is coded for how it observes the object, what it estimates, how it checks the estimate and whether it reports uncertainty.

The list accompanies the survey **Seeing Is Not Feeling: Identifiability and Uncertainty of Physical Properties for World Models and Embodied AI** (Yangming Lee, Rochester Institute of Technology; under review, preprint link coming soon).

## The argument in one figure

<p align="center"><img src="assets/i2i_framework.png" width="520" alt="Intervene-to-Identify causal graph"></p>

**Intervene-to-Identify (I2I)** treats every method on this list as identifying latent physical parameters from data.

- **Looking is not enough.** From passive video, stiffness, damping and mass are fixed only up to a common scale. More pixels or more text cannot remove the ambiguity; only a prior can hide it.
- **One known force fixes the scale.** Pressing, pushing or weighing makes the parameters identifiable, and the chosen action sets the best achievable error.
- **Some errors never average out.** Contact geometry, force and position timing, calibration and model mismatch bias the estimate in ways more data does not shrink. A 5 ms delay between force and position can halve an estimated damping.

What the field reports today, from the abstracts of the {est} papers that estimate a property:

- {unc} report any uncertainty.
- {instr} check the estimate against a reference instrument such as a durometer, testing machine or force sensor.
- {cls} only classify the property instead of measuring it.

<p align="center"><img src="assets/what_each_family_reports.png" width="640" alt="What each method family reports"></p>

## Contents

- [Five open questions](#five-open-questions)
{toc_q}
- [Papers by method](#papers-by-method)
{toc_g}
- [Surveys](#surveys)
- [Other related work](#other-related-work)
- [Data and code](#data-and-code)
- [Citation](#citation)

Tags after each paper: how it observes the object (`passive`, `interactive`, `interactive+passive`), which properties it targets, and whether its abstract reports uncertainty or an instrument ground truth. Contributions are welcome: open an issue or pull request with the paper and its tags.
"""

TAIL = """## Data and code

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
"""


def main(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    est = [r for r in rows if r["estimation"] == "1"]
    pct = lambda k, v="1": f"{sum(r[k] == v for r in est)} of {len(est)} ({100 * sum(r[k] == v for r in est) / len(est):.0f}%)"
    toc_q = "\n".join(f"  - [{q}: {t}](#{slug(q + ' ' + t)})" for q, t in QUESTIONS)
    toc_g = "\n".join(f"  - [{g}](#{slug(g)})" for g, _ in GROUPS)
    out = [HEAD.format(n=len(rows), est=len(est), unc=pct("reports_uncertainty"), instr=pct("instrument_ground_truth"),
                       cls=pct("output_type", "classification"), toc_q=toc_q, toc_g=toc_g)]
    out.append("## Five open questions\n")
    for q, t in QUESTIONS:
        sel = [r for r in rows if re.search(rf"\b{q}\b", r["i2i"])]
        out.append(f"### {q}: {t}\n\n{block(sel)}\n")
    out.append("## Papers by method\n")
    fam = defaultdict(list)
    for r in rows:
        fam[r["family"]].append(r)
    for g, fams in GROUPS:
        out.append(f"### {g}\n")
        for f in fams:
            out.append(f"#### {f}\n\n{block(fam[f])}\n")
    reviews = [r for r in rows if not r["family"] and "review" in r["i2i"]]
    other = [r for r in rows if not r["family"] and "review" not in r["i2i"]]
    out.append(f"## Surveys\n\n{block(reviews)}\n")
    out.append(f"## Other related work\n\n{block(other)}\n")
    out.append(TAIL)
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/papers.csv")
