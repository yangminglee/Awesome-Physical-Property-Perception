import csv, collections, sys
from pathlib import Path

FAM = ["Identification with a posterior", "Tactile and force VLAs", "Tactile foundation models", "Video world models",
       "VLM and LLM reasoning", "Differentiable physics, 3DGS, twins", "Active exploration", "Inertial identification",
       "Press and fit a model", "Learned tactile regression", "Property classification",
       "Passive priors and natural excitation", "Benchmarks", "New tactile sensors"]
GROUP = dict(zip(FAM, "UTTHHHUCCCCPPC"))
GROUPS = [("C", "Interactive estimation"), ("P", "Passive estimation, benchmarks"),
          ("H", "World models, VLMs, twins"), ("T", "Tactile VLAs and foundation models")]


def load(path):
    rows = []
    for r in csv.DictReader(open(path, encoding="utf-8")):
        if r["family"]:
            rows.append(dict(f=FAM.index(r["family"]), year=int(r["year"]), cont=r["output_type"] == "continuous",
                             instr=r["instrument_ground_truth"] == "1", unc=r["reports_uncertainty"] == "1"))
    return rows


def blue(p):

    lo, hi = (0xcc, 0xe3, 0xfd), (0x17, 0x57, 0xac)
    return "{rgb,255:red,%d;green,%d;blue,%d}" % tuple(round(a + (b - a) * p) for a, b in zip(lo, hi))


def fig_map(rows):
    by = collections.defaultdict(list)
    for r in rows:
        by[r["f"]].append(r)
    order = [i for g in "PHTCU" for i, x in enumerate(FAM) if GROUP[x] == g and by[i]]
    W, H, x0 = 1.5, 0.42, 0.0
    out = ["\\begin{tikzpicture}[font=\\footnotesize]"]
    heads = ["Papers", "Continuous\\\\estimate", "Instrument\\\\ground truth", "Reports\\\\uncertainty"]
    for j, h in enumerate(heads):
        out.append(f"\\node[align=center,anchor=south,font=\\scriptsize,text width={W - .1:.2f}cm] at ({x0 + (j + .5) * W:.2f},0.05) {{{h}}};")
    for i, f in enumerate(order):
        rs = by[f]; n = len(rs); y = -(i + 1) * H
        out.append(f"\\node[anchor=east] at ({x0 - .08:.2f},{y + H / 2:.2f}) {{{FAM[f]}}};")
        out.append(f"\\node at ({x0 + .5 * W:.2f},{y + H / 2:.2f}) {{{n}}};")
        for j, key in enumerate(["cont", "instr", "unc"], start=1):
            p = sum(r[key] for r in rs) / n
            txt = "white" if p > .55 else "black"
            out.append(f"\\fill[fill={blue(p)}] ({x0 + j * W + .02:.2f},{y + .02:.2f}) rectangle ({x0 + (j + 1) * W - .02:.2f},{y + H - .02:.2f});")
            out.append(f"\\node[text={txt}] at ({x0 + (j + .5) * W:.2f},{y + H / 2:.2f}) {{{round(100 * p)}\\%}};")
    out.append("\\end{tikzpicture}")
    return "\n".join(out) + "\n"


def fig_years_clean(rows):

    bins = [("$\\le$2016", lambda y: y <= 2016)] + [(str(y), (lambda yy: lambda y: y == yy)(y)) for y in range(2017, 2027)]
    grp = {i: GROUP[x] for i, x in enumerate(FAM)}
    cols = ["257DE0", "F47230", "00B894", "F2A600"]
    xs = ",".join(b for b, _ in bins)
    out = []
    out += ["\\definecolor{fy%s}{HTML}{%s}" % (g, c) for (g, _), c in zip(GROUPS, cols)]
    out += ["\\begin{tikzpicture}",
            "\\begin{axis}[ybar stacked, bar width=8pt, width=0.75\\textwidth, height=5.4cm,",
            f" symbolic x coords={{{xs}}}, xtick=data, x tick label style={{rotate=45,anchor=east}},",
            " ylabel={Papers per year}, ymin=0, ymax=__YMAX__, enlarge x limits=0.06, axis lines*=left, ymajorgrids, grid style={gray!25},",
            " legend style={font=\\footnotesize, draw=none, fill=none, at={(0.02,0.98)}, anchor=north west, cells={anchor=west}},",
            " tick label style={font=\\footnotesize}, label style={font=\\footnotesize}, legend cell align=left]"]
    for g, name in GROUPS:
        pts = " ".join(f"({b},{sum(1 for r in rows if grp[r['f']] == g and t(r['year']))})" for b, t in bins)
        out += [f"\\addplot[fill=fy{g}, draw=white, line width=0.6pt] coordinates {{{pts}}};", f"\\addlegendentry{{{name}}}"]
    out += ["\\addlegendimage{thick, black, mark=*, mark size=1.6pt, sharp plot}", "\\addlegendentry{Reports uncertainty (all groups)}", "\\end{axis}"]
    pts = " ".join(f"({b},{sum(1 for r in rows if r['unc'] and t(r['year']))})" for b, t in bins)
    out += ["\\begin{axis}[width=0.75\\textwidth, height=5.4cm, ymin=0, ymax=__YMAX__, enlarge x limits=0.06,",
            f" symbolic x coords={{{xs}}}, axis lines=none, xtick=\\empty, ytick=\\empty]",
            f"\\addplot[thick, black, mark=*, mark size=1.6pt] coordinates {{{pts}}};",
            "\\end{axis}", "\\end{tikzpicture}"]
    tot = max(sum(1 for r in rows if t(r["year"])) for _, t in bins)
    tot = int(tot * 1.1) + 1
    return "\n".join(out).replace("__YMAX__", str(tot)) + "\n", tot


if __name__ == "__main__":
    rows = load(sys.argv[1]); od = Path(sys.argv[2])
    od.mkdir(parents=True, exist_ok=True)
    (od / "fig_map.tex").write_text(fig_map(rows), encoding="utf-8")
    t, tot = fig_years_clean(rows)
    (od / "fig_years.tex").write_text(t, encoding="utf-8")
    print(len(rows), "papers;", dict(collections.Counter(FAM[r["f"]] for r in rows)))
