#!/usr/bin/env python3
"""Descriptive audit of the screening log workbook.
Run: python analysis.py [workbook.xlsx] [--outdir results]
Counts each screening round independently; rounds overlap and must not be summed.
"""
from pathlib import Path
import argparse
import pandas as pd

SHEETS = ['Database_records', 'Round2_records', 'Round3_records', 'Round4_records']
SUPERSEDED = 'Round4_superseded'

def clean(s):
    return s.fillna('(blank)').astype(str).str.strip().replace('', '(blank)')

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('workbook', nargs='?', default='screening-log_final.xlsx')
    ap.add_argument('--outdir', default='analysis-output')
    args = ap.parse_args()
    book = Path(args.workbook)
    if not book.exists(): raise SystemExit(f'Workbook not found: {book}')
    out = Path(args.outdir); out.mkdir(parents=True, exist_ok=True)
    xls = pd.ExcelFile(book)
    summaries=[]
    for sheet in SHEETS:
        if sheet not in xls.sheet_names: continue
        df = pd.read_excel(book, sheet_name=sheet)
        print(f'\n## {sheet}: {len(df):,} rows; columns={list(df.columns)}')
        for col in ('Database','Year','Decision','Layer','Directness','DocType'):
            if col in df.columns:
                vals=clean(df[col])
                counts=vals.value_counts(dropna=False).rename_axis('value').reset_index(name='count')
                counts.insert(0,'sheet',sheet); counts.insert(1,'variable',col)
                summaries.append(counts)
                print(f'\n{col}\n{counts["value"].to_string(index=False)}')
                counts.to_csv(out/f'{sheet}_{col.lower()}_distribution.csv',index=False,encoding='utf-8-sig')
    if summaries:
        pd.concat(summaries,ignore_index=True).to_csv(out/'all_distributions.csv',index=False,encoding='utf-8-sig')
    if SUPERSEDED in xls.sheet_names:
        old=pd.read_excel(book,sheet_name=SUPERSEDED,header=1)
        print(f'\n## {SUPERSEDED}: {len(old.dropna(how="all"))} superseded records, excluded from current-round counts')
    print('\nNote: sheets represent overlapping screening rounds / database pools; do not aggregate their row counts as unique studies.')
if __name__=='__main__': main()
