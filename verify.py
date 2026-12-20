#!/usr/bin/env python3
"""シミュレーターの出力を cases/ の .trace と比べ、一致率を result/NNNN/result.md に書く。

使い方: ./verify.py <シミュレーターの実行ファイル> [-o 結果のファイル]
出力が .trace とバイト単位で同じで、終了コードが 0 なら一致とする。
-o がなければ、result/ の次の番号のディレクトリを作って書く。
"""
import argparse
import datetime
import os
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = ROOT / "cases"
RESULTS = ROOT / "result"
TIMEOUT = 10


def show(line):
    return "(なし)" if line is None else line.decode("utf-8", "replace")


def check(sim, case):
    """一致なら None、不一致なら (種類, 説明) を返す。"""
    expected = case.with_suffix(".trace").read_bytes()
    try:
        p = subprocess.run([sim, case], stdin=subprocess.DEVNULL,
                           capture_output=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return "時間切れ", f"{TIMEOUT} 秒以内に終わらない"
    if p.returncode != 0:
        err = p.stderr.decode("utf-8", "replace").strip().replace("\n", " / ")
        return "エラー", f"終了コード {p.returncode}: {err}"
    if p.stdout == expected:
        return None
    a, b = expected.split(b"\n"), p.stdout.split(b"\n")
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x != y:
            return "出力の違い", f"{i + 1} 行目: 正解 `{show(x)}` / 出力 `{show(y)}`"


def commit_of(path):
    def git(*args):
        return subprocess.run(["git", "-C", path, *args], capture_output=True,
                              text=True).stdout.strip()
    head = git("rev-parse", "--short", "HEAD")
    if not head:
        return "不明"
    return head + ("（未コミットの変更あり）" if git("status", "--porcelain", "-uno") else "")


def next_output():
    used = [int(d.name) for d in RESULTS.glob("*") if d.name.isdigit()]
    return RESULTS / f"{max(used, default=-1) + 1:04}" / "result.md"


def rate(ok, n):
    # 切り捨て。全部一致したときだけ 100.00% になる
    return f"{ok * 10000 // n / 100:.2f}%"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("simulator", type=Path)
    ap.add_argument("-o", "--output", type=Path)
    args = ap.parse_args()
    sim = args.simulator.resolve()
    if not (sim.is_file() and os.access(sim, os.X_OK)):
        ap.error(f"実行ファイルではありません: {sim}")
    cases = sorted(CASES.rglob("*.case"))
    if not cases:
        ap.error("ケースがありません")

    with ThreadPoolExecutor(os.cpu_count()) as ex:
        results = list(ex.map(lambda c: check(sim, c), cases))

    total, ok = Counter(), Counter()
    for c, r in zip(cases, results):
        d = c.parent.relative_to(CASES).as_posix()
        total[d] += 1
        ok[d] += r is None
    failures = [(c.relative_to(ROOT).as_posix(), *r)
                for c, r in zip(cases, results) if r]
    n, k = len(cases), len(cases) - len(failures)

    name = sim.relative_to(ROOT) if sim.is_relative_to(ROOT) else sim.name
    out = ["# 検証の結果", "",
           f"- 日時: {datetime.datetime.now().astimezone():%Y-%m-%d %H:%M %z}",
           f"- 実行ファイル: `{name}`",
           f"- 実行ファイルのあるリポジトリのコミット: {commit_of(sim.parent)}",
           f"- 一致率: **{rate(k, n)}**（{k} / {n}）", "",
           "| ディレクトリ | 一致 | ケース | 一致率 |", "|---|--:|--:|--:|"]
    out += [f"| `{d}/` | {ok[d]} | {total[d]} | {rate(ok[d], total[d])} |"
            for d in sorted(total)]
    out += ["", "## 一致しなかったケース", ""]
    out += [f"- `{c}` — {kind}。{detail}" for c, kind, detail in failures] or ["なし"]
    output = args.output or next_output()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:9 + len(total)]))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
