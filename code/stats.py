import csv, re, sys
from collections import Counter


def pct(a, b):
    return f"{a}/{b} ({100 * a / b:.0f}%)"


def main(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    est = [r for r in rows if r["estimation"] == "1"]
    print(f"papers: {len(rows)}; estimation papers: {len(est)}")
    print("report uncertainty:", pct(sum(r["reports_uncertainty"] == "1" for r in est), len(est)))
    print("state how ground truth was measured:", pct(sum(r["ground_truth_stated"] == "1" for r in est), len(est)))
    print("instrument ground truth:", pct(sum(r["instrument_ground_truth"] == "1" for r in est), len(est)))
    print("label, rating or simulation ground truth:", pct(sum(r["label_ground_truth"] == "1" for r in est), len(est)))
    print("report a result number:", pct(sum(r["result_reported"] == "1" for r in est), len(est)))
    print("mention an error source:", pct(sum(bool(r["error_codes"]) for r in est), len(est)))
    print("classification only:", pct(sum(r["output_type"] == "classification" for r in est), len(est)))
    for name, f in (("observation", "obs"), ("output type", "output_type"), ("scene", "scene")):
        print(f"{name}:", dict(Counter(r[f] for r in rows).most_common()))
    print("parameters (estimation):", dict(Counter(p for r in est for p in r["params"].split(";") if p).most_common()))
    print("sensing (estimation):", dict(Counter(p for r in est for p in r["sensing"].split(";") if p).most_common()))
    print("error sources (estimation):", dict(Counter(c for r in est for c in r["error_codes"].split(";") if c).most_common()))
    print("timing (T) named:", sum("T" in r["error_codes"].split(";") for r in est))
    print("family:", dict(Counter(r["family"] for r in rows if r["family"]).most_common()))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/papers.csv")
