"""Cross-check published T027 aggregates without images, NumPy or training code."""
import csv
import math
import statistics
from collections import defaultdict


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def close(value, expected, label):
    if not math.isclose(float(value), expected, rel_tol=0, abs_tol=1.1e-6):
        raise ValueError(f"{label} 记录 {value} 与重算 {expected} 不一致")


def key(row):
    return tuple(row[k] for k in ("src", "dst", "shots", "head", "model"))


def audit(folder):
    per_class = defaultdict(dict)
    for row in read(folder / "denominators.csv"):
        trial = (key(row), row["seed"])
        true, pred, inter, union = (float(row[k]) for k in ("gt", "pred", "intersection", "union"))
        close(union, true + pred - inter, trial)
        if row["cls"] in per_class[trial] or not 0 <= inter <= min(true, pred):
            raise ValueError(trial)
        if union:
            per_class[trial][row["cls"]] = (100 * inter / union, 200 * inter / (pred + true))

    trials = defaultdict(dict)
    for row in read(folder / "seeds.csv"):
        case, seed = key(row), row["seed"]
        classes = per_class.pop((case, seed))
        for label, (iou, _) in classes.items():
            close(row["IoU_" + label], iou, (case, seed, label))
        values = tuple(statistics.mean(col) for col in zip(*classes.values()))
        for metric, value in zip(("mIoU", "Dice"), values):
            close(row[metric], value, (case, seed, metric))
        trials[case][seed] = values
    if per_class:
        raise ValueError("存在缺少逐种子记录的汇总计数")

    counts = {}
    for name in ("scores", "paired", "change"):
        file = folder / (name + ".csv")
        if name == "change" and not file.exists():
            continue
        seen = set()
        for row in read(file):
            case = key(row)
            rid = case + (row.get("ref"),)
            if rid in seen or len(trials[case]) != int(row["n_seeds"]):
                raise ValueError(rid)
            seen.add(rid)
            for i, metric in enumerate(("mIoU", "Dice")):
                values = []
                for seed, scores in trials[case].items():
                    value = scores[i]
                    if name != "scores":
                        value -= trials[case[:-1] + (row["ref"],)][seed][i]
                    if name == "change":
                        ref = case[:3] + ("last",)
                        value -= (trials[ref + (row["model"],)][seed][i]
                                  - trials[ref + (row["ref"],)][seed][i])
                    values.append(value)
                close(row[metric], statistics.mean(values), rid)
                close(row[metric + "_sd"], statistics.stdev(values), rid)
        if name == "scores" and len(seen) != len(trials):
            raise ValueError("汇总表未覆盖所有条件")
        counts[name] = len(seen)
    return counts
