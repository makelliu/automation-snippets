#!/usr/bin/env python3
"""Dedupe CSV rows by column index or header name. Usage: dedupe.py file.csv column > out.csv"""
import csv
import sys

if len(sys.argv) < 3:
    sys.exit("Usage: dedupe.py input.csv column_name_or_index")

path, col = sys.argv[1], sys.argv[2]
with open(path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    if not reader.fieldnames:
        sys.exit("empty csv")
    key = col if col in reader.fieldnames else reader.fieldnames[int(col)]
    seen = set()
    w = csv.DictWriter(sys.stdout, fieldnames=reader.fieldnames)
    w.writeheader()
    for row in reader:
        k = row.get(key, "")
        if k in seen:
            continue
        seen.add(k)
        w.writerow(row)
