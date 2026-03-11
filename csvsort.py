#!/usr/bin/env python3
"""csvsort - Sort CSV by column. Zero deps."""
import sys,csv
def main():
    col=sys.argv[1] if len(sys.argv)>1 else None
    reverse='-r' in sys.argv
    numeric='-n' in sys.argv
    files=[a for a in sys.argv[1:] if not a.startswith('-') and a!=col]
    src=open(files[0]) if files else sys.stdin
    reader=csv.DictReader(src);rows=list(reader)
    if col is None:col=reader.fieldnames[0]
    key=(lambda r:float(r.get(col,0))) if numeric else (lambda r:r.get(col,''))
    rows.sort(key=key,reverse=reverse)
    w=csv.DictWriter(sys.stdout,fieldnames=reader.fieldnames)
    w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
