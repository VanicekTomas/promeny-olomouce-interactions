#!/usr/bin/env python3
"""
Re-generate data.json from the original Excel file.

Usage (in the repository root):
  python make_data.py Logy_Promeny_Olomouce_v_case_2.xlsx

If you omit the Excel path, the script tries to use the default filename in the current folder.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SHEET_NAME = "Promeny_Olomouce_v_case_Tobii_P"


def std_pid(x: str) -> str:
    m = re.search(r"(\d+)", str(x))
    if not m:
        return str(x).upper()
    n = int(m.group(1))
    return f"P0{n}" if n < 10 else f"P{n}"


def main():
    excel_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("Logy_Promeny_Olomouce_v_case_2.xlsx")
    if not excel_path.exists():
        raise SystemExit(f"Excel file not found: {excel_path}")

    df = pd.read_excel(excel_path, sheet_name=SHEET_NAME)

    df["TaskID"] = df["Task"].astype(str).str.extract(r"^(Task\\d+)", expand=False)
    df["__row"] = np.arange(len(df))
    df = df[~df["TaskID"].isna()].copy()

    df["Participant"] = df["Participant"].map(std_pid)
    df.sort_values(["TaskID", "Participant", "__row"], inplace=True)

    df["Duration"] = pd.to_numeric(df["Duration"], errors="coerce").fillna(0).astype(int)
    df["start_ms"] = df.groupby(["TaskID", "Participant"])["Duration"].cumsum() - df["Duration"]
    df["end_ms"] = df["start_ms"] + df["Duration"]
    df["start_ms"] = df["start_ms"].astype(int)
    df["end_ms"] = df["end_ms"].astype(int)

    for col in ["Type", "Left", "Right"]:
        if col in df.columns:
            df[col] = df[col].astype("string")

    df["Type"] = df.get("Type", pd.Series(["unknown"] * len(df))).fillna("unknown")
    df["Left"] = df.get("Left", pd.Series(["(none)"] * len(df))).fillna("(none)")
    df["Right"] = df.get("Right", pd.Series([""] * len(df))).fillna("")
    df["Zoom"] = pd.to_numeric(df.get("Zoom", np.nan), errors="coerce")
    df["Lat"] = pd.to_numeric(df.get("Lat", np.nan), errors="coerce")
    df["Lon"] = pd.to_numeric(df.get("Lon", np.nan), errors="coerce")

    tasks = sorted(df["TaskID"].unique().tolist(), key=lambda x: int(re.findall(r"\\d+", x)[0]))
    participants = sorted(df["Participant"].unique().tolist(), key=lambda x: int(re.findall(r"\\d+", x)[0]) if re.findall(r"\\d+", x) else 999)
    maps = set(df["Left"].astype(str).tolist())
    maps.update([m for m in df["Right"].astype(str).tolist() if m])
    maps = sorted(maps)

    records = []
    for r in df.itertuples(index=False):
        right_val = r.Right if isinstance(r.Right, str) else ""
        right_val = right_val.strip()
        records.append({
            "participant": r.Participant,
            "task": r.TaskID,
            "start_ms": int(r.start_ms),
            "duration_ms": int(r.Duration),
            "end_ms": int(r.end_ms),
            "zoom": None if pd.isna(r.Zoom) else float(r.Zoom),
            "type": str(r.Type) if r.Type is not None else "unknown",
            "left": str(r.Left) if r.Left is not None else "(none)",
            "right": None if right_val == "" else right_val,
            "lat": None if pd.isna(r.Lat) else float(r.Lat),
            "lon": None if pd.isna(r.Lon) else float(r.Lon),
        })

    task_max_ms = {t: int(df[df["TaskID"] == t]["end_ms"].max()) for t in tasks}

    meta = {
        "title": "Proměny Olomouce v čase – interaction logs (URL state changes)",
        "source_file": excel_path.name,
        "sheet": SHEET_NAME,
        "n_records": len(records),
        "n_participants": len(participants),
        "tasks": tasks,
        "participants": participants,
        "maps": maps,
        "task_max_ms": task_max_ms,
        "duration_unit": "ms",
    }

    out = {"meta": meta, "records": records}
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)

    print("Wrote data.json")
    print(f"Records: {len(records)} | Participants: {len(participants)} | Maps: {len(maps)}")


if __name__ == "__main__":
    main()
