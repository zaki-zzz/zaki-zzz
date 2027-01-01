"""Check three public data sets offline, using only Python's standard library."""
import argparse
import hashlib
import json
import sys
from fractions import Fraction
from functools import lru_cache
from math import comb
from pathlib import Path
from zipfile import BadZipFile, ZipFile

if __name__ == "__main__":  # Allow a direct invocation with Python's -I flag.
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import payload


MANIFEST = "ce75c9aa32c0cb3a81d5834f40cfafbf31d29a3285487d5396c7de9a129a2745"


def inputs(root):
    """A checkout needs five tables. A ZIP or extracted kit also needs all demos."""
    if isinstance(root, ZipFile):
        names = root.namelist()
        if len(set(names)) != len(names):
            raise ValueError("duplicate ZIP entry")
        read = root.read
        demos = True
    else:
        read = lambda name: (root / name).read_bytes()
        demos = (root / "demo").exists()
    manifest = read("sources.json")
    if hashlib.sha256(manifest).hexdigest() != MANIFEST:
        raise ValueError("sources.json digest mismatch")
    tables, checked = {}, 0
    for name, info in json.loads(manifest).items():
        page = name.endswith(".html")
        if page and not demos:
            continue
        raw = read(("demo/" if page else "data/") + name)
        if hashlib.sha256(raw).hexdigest() != info["sha256"]:
            raise ValueError(f"{name} digest mismatch")
        if not page:
            tables[name] = raw
        checked += 1
    return tables, checked


def pairings(labels):
    """Pair the first free label in each step. Indices are zero-based."""
    if not labels:
        yield ()
        return
    for i in range(1, len(labels)):
        for tail in pairings(labels[1:i] + labels[i + 1:]):
            yield (labels[0] + labels[i],) + tail


@lru_cache(maxsize=2048)
def tails(b, c):
    """Exact directional and two-sided conditional probabilities, including ties."""
    n = b + c
    upper = Fraction(sum(comb(n, k) for k in range(b, n + 1)), 2**n)
    lower = 1 - upper + Fraction(comb(n, b), 2**n)
    return upper, min(Fraction(1), 2 * min(upper, lower))


def veritas(data):
    """One subject changes two pairs. FP32 outcomes are fixed in the source data."""
    layouts = list(pairings("ABCDEFGHIJ"))
    edges = list(map(set, layouts))
    slots = [{pair[0] for pair in layout} for layout in layouts]
    cells = data["cells"]
    biology = data["subjects"].index("biology")
    fp = sum(data["fp"])
    examples = []
    starts_one, starts_two = set(), set()
    moves = same_slots = fixed = one = two = overlap = 0
    for i, pairs in enumerate(edges):
        b, c = (sum(values) for values in zip(*(row[i] for row in cells)))
        before = tails(b, c)
        for j, other in enumerate(edges):
            # Sharing three of five pairs leaves exactly four labels to reconnect.
            if len(pairs & other) != 3:
                continue
            moves += len(cells)
            if slots[i] != slots[j]:
                continue
            same_slots += len(cells)
            for subject, row in enumerate(cells):
                db, dc = row[j][0] - row[i][0], row[j][1] - row[i][1]
                if db != dc:  # b - c is the difference in total correct answers.
                    continue
                fixed += 1
                after = tails(b + db, c + dc)
                x, y = [(20 * p < 1) != (20 * q < 1) for p, q in zip(before, after)]
                one += x
                two += y
                overlap += x and y
                if x:
                    starts_one.add(i)
                if y:
                    starts_two.add(i)
                if subject == biology and (i, j) in {(150, 123), (284, 277)}:
                    examples.append(dict(
                        change=[i, j], pairs=[layouts[i], layouts[j]],
                        correct=[fp, fp - b + c], discordant=[[b, c], [b + db, c + dc]],
                        one_sided=[float(before[0]), float(after[0])],
                        two_sided=[float(before[1]), float(after[1])],
                    ))
    return dict(items=sum(data["sizes"]), layouts=len(layouts), directed=moves,
                same_slots=same_slots, fixed=fixed, one_sided=one, two_sided=two,
                both=overlap, starts_one=len(starts_one), starts_two=len(starts_two),
                biology=examples)


def counts(n, percent, inclusive=False):
    """Enumerate integer successes at the precision of a displayed percentage."""
    whole, _, digits = percent.partition(".")
    units, scale = int(whole + digits), 100 * 10**len(digits)
    low = n * (2 * units - 1)
    # On a half-up tie at the top of the interval, the next display wins.
    high = n * (2 * units + 1) - int(not inclusive)
    return [k for k in range(n + 1) if low <= 2 * scale * k <= high]


def byline(data, inclusive=False):
    """Check item-weighted pooling of the same binary tasks, omitting absent tasks."""
    rows = []
    for row in data["rows"]:
        active = [(n, pct) for n, pct in zip(data["sizes"], row["task_pct"]) if pct is not None]
        n = sum(size for size, _ in active)
        sums = {0}
        for size, pct in active:
            possible = counts(size, pct, inclusive)
            sums = {total + x for total in sums for x in possible}
        pct = row["summary"][0]
        pooled = counts(n, pct, inclusive)
        distance = min(abs(a - b) for a in sums for b in pooled)
        record = dict(table=row["table"], name=row["name"], items=n, displayed=pct,
                      task_sums=sorted(sums), pooled=pooled, gap=distance)
        if row["table"] == 6 and row["name"] == "transformers":
            record["hypothetical_42_54"] = counts(n, "42.54", inclusive)
        rows.append(record)
    return rows


def replay(root):
    tables, checked = inputs(root)
    v = veritas(json.loads(tables.pop("veritas.json")))
    study = json.loads(tables.pop("byline.json"))
    b = dict(half_up=byline(study), inclusive=byline(study, inclusive=True))
    return dict(verified_files=checked, veritas=v, bylinescope=b, lanmend=payload.replay(tables))


def show(report, zh):
    def say(en, cn):
        print(cn if zh else en)

    n = report["verified_files"]
    say(f"Verified {n} offline files against pinned SHA-256 digests.",
        f"已按固定的 SHA-256 摘要核对 {n} 个离线文件。")
    v = report["veritas"]
    print("\nVeritas")
    say(f"Of {v['directed']:,} directed changes, {v['same_slots']:,} kept every batch row.",
        f"{v['directed']:,} 次有方向的调整中，{v['same_slots']:,} 次保持所有选项的批次行号。")
    say(f"{v['fixed']:,} also preserved both scores in each subject. At the nominal 5% cutoff,",
        f"其中 {v['fixed']:,} 次还保持两模型各科得分。在名义 5% 阈值下，")
    say(f"{v['one_sided']} crossed one-sided, {v['two_sided']} two-sided, {v['both']} both.",
        f"单侧判定改变 {v['one_sided']} 次，双侧改变 {v['two_sided']} 次，两者同时改变 {v['both']} 次。")
    say("Biology only. Correct answers out of 1,000 (FP32, INT8) and exact McNemar tails",
        "仅调整生物学。以下为 1,000 题中答对的题数（FP32、INT8）和精确 McNemar 检验结果")
    for ex in v["biology"]:
        i, j = ex["change"]
        print(f"  #{i} -> #{j}   {ex['correct']}   (b,c) {ex['discordant'][0]} -> {ex['discordant'][1]}")
        for key, label in [("one_sided", "单侧"), ("two_sided", "双侧")]:
            p, q = ex[key]
            print(f"    {label if zh else key.replace('_', '-')}  {p:.8f} -> {q:.8f}")
    say("Post hoc sensitivity check. Changes reuse the same items.",
        "这是事后敏感性检查，各次调整重复使用同一批题目。")

    print("\nBylineScope")
    say("Assume identical binary items with equal weights.", "假定各项使用相同的二元计分样本，每题等权。")
    for key, label in [("half_up", "四舍五入"), ("inclusive", "两端都含")]:
        rows = report["bylinescope"][key]
        compatible = sum(r["gap"] == 0 for r in rows)
        say(f"{key.replace('_', ' ')}    {compatible}/{len(rows)} rows compatible",
            f"{label}    {compatible}/{len(rows)} 行相容")
        for r in rows:
            if r["gap"]:
                print(f"  {r['name']}    n={r['items']:,}")
                say(f"  Task sums {r['task_sums']} vs {r['displayed']}% {r['pooled']}. Minimum gap {r['gap']}.",
                    f"  各任务合计 {r['task_sums']}，{r['displayed']}% 对应 {r['pooled']}，最小差距 {r['gap']}。")
            if "hypothetical_42_54" in r:
                alt = r["hypothetical_42_54"]
                say(f"  Hypothetical 42.54% for transformers would allow {alt}.",
                    f"  假设 transformers 汇总值为 42.54%，允许的计数为 {alt}。")

    print("\nLanMend")
    l = report["lanmend"]
    say(f"Ubuntu loopback. {l['cases']} trials across three 4 MiB archive prefixes.",
        f"Ubuntu 回环。三个 4 MiB 压缩包前缀，共 {l['cases']} 组条件。")
    say("zsync 4 KiB file bytes with four damaged pages per copy",
        "每份副本损坏四页，zsync 4 KiB 模式下载的文件内容字节数")
    print(f"  0123   {l['zsync_4k_0123_bytes']:,}       0246   {l['zsync_4k_0246_bytes']:,}")
    say("Method          Cases fetching data     File bytes   Map or control bytes",
        "方法                下载内容的组数      文件字节数   页表或控制文件字节数")
    for label, key, meta in [("LanMend fine", "lanmend", "map"),
                             ("zsync 4 KiB", "zsync_4k", "control"),
                             ("zsync 1 KiB", "zsync_1k", "control")]:
        print(f"{label:16}{l[key + '_cases']:20,}{l[key + '_bytes']:15,}{l[key + '_' + meta + '_bytes']:22,}")
    say("Metadata totals serve different purposes. Protocol overhead is excluded.",
        "各类元数据的用途不同。这里分别合计，未计入协议开销。")


def main():
    cmd = argparse.ArgumentParser(description=__doc__)
    cmd.add_argument("--zh", action="store_true", help="print the Chinese summary")
    cmd.add_argument("--json", action="store_true", help="print the full machine-readable results")
    args = cmd.parse_args()
    if args.zh and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        archive = getattr(__loader__, "archive", None)
        if archive:
            with ZipFile(archive) as z:
                report = replay(z)
        else:
            report = replay(Path(__file__).resolve().parent)
    except (BadZipFile, KeyError, OSError, ValueError) as exc:
        print("输入核对失败" if args.zh else "Input verification failed", exc, file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(report, sort_keys=True, indent=2))
    else:
        show(report, args.zh)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
