"""Rescore prediction files on the 2,102-item sample of Korean Jev Decision Index v0.2.

Run it inside a copy of the benchmark repository (the folder that holds score.py and data/):

    python rescore_sample.py sample_ids.json ../predictions/topft_adjudex_212223_mixavg_t26w.jsonl.gz

Rows and predictions are filtered by the sample IDs. NOLLI puzzles and FunctionChat dialogs (cases) are kept
only when every request of the case is in the sample; a partly sampled case stops the script. The filtered data
then goes through the same official function, score.expanded_index_score, as the full scoring.
"""
import gzip
import json
import sys
from pathlib import Path


def load_score_module():
    saved = sys.argv
    sys.argv = ["score.py"]
    sys.path.insert(0, str(Path.cwd()))
    import score
    sys.argv = saved
    return score


def sample_ids(path):
    sample = json.loads(Path(path).read_text(encoding="utf-8"))
    return {identifier for values in sample["strata"].values() for identifier in values}


def subset(rows, cases, ids):
    sub_rows = [row for row in rows if row["id"] in ids]
    sub_cases = {}
    for name, values in cases.items():
        kept = []
        for case in values:
            inside = sum(identifier in ids for identifier in case["request_ids"])
            if inside == len(case["request_ids"]):
                kept.append(case)
            elif inside:
                raise ValueError(f"partial case in sample: {case['id']} {inside}/{len(case['request_ids'])}")
        sub_cases[name] = kept
    return sub_rows, sub_cases


def read_records(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def main():
    if len(sys.argv) < 3:
        raise SystemExit("usage: python rescore_sample.py sample_ids.json predictions.jsonl[.gz] ...")
    score = load_score_module()
    ids = sample_ids(sys.argv[1])
    rows = [json.loads(row["sample"]) for row in score.read_selected("data/test.parquet", "test.parquet")]
    cases = {"nolli": [], "dialog": []}
    for case in score.read_selected("data/cases.parquet", "cases.parquet"):
        cases[case["component"]].append(json.loads(case["sample"]))
    sample_rows, sample_cases = subset(rows, cases, ids)
    print(f"sample rows {len(sample_rows)}, NOLLI cases {len(sample_cases['nolli'])}, dialogs {len(sample_cases['dialog'])}")
    for path in sys.argv[2:]:
        records = [record for record in read_records(path) if record["id"] in ids]
        report = score.expanded_index_score(sample_rows, sample_cases, records)
        areas = ", ".join(f"{name} {value:.2f}" for name, value in report["areas"].items())
        print(f"{Path(path).name}: index {report['korean_jev_index']:.4f} ({areas}), answered {report['answered']}/{report['requested']}")


if __name__ == "__main__":
    main()
