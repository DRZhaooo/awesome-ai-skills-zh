"""Run the data-quality checks on the fictional signup sheet. Python 3, no packages."""
from collections import Counter
from pathlib import Path
from csv import DictReader

def profile(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(DictReader(file))
    fields = list(rows[0])
    counts = Counter(r["报名号"] for r in rows if r["报名号"])
    print(f"{len(rows)} 条记录，{len(fields)} 列，{len(counts)} 个不同的非空报名号")
    for field in fields:
        blank = [i for i, r in enumerate(rows, 2) if not r[field].strip()]
        print(f"{field} 缺失 {len(blank)} / {len(rows)}，含表头行号 {blank}")
    repeated = {k: v for k, v in counts.items() if v > 1}
    print("重复报名号及次数", repeated)
    print("负数金额行", [i for i,r in enumerate(rows,2) if r["金额"] and float(r["金额"])<0])
    print("零金额行", [i for i,r in enumerate(rows,2) if r["金额"] and float(r["金额"])==0])
    print("完全重复的额外行数",len(rows)-len({tuple(r.values()) for r in rows}))

if __name__ == "__main__":
    profile(Path(__file__).resolve().parents[1] / "docs" / "signups.csv")
