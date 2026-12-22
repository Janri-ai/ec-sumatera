#!/usr/bin/env python3
"""Anchor USTP/TAP untuk correlation chart dari file 'Summary Cost 2026 <bulan>.html' (tab Cost vs Yield, mode Total / Total).
usage: python3 anchor_file.py FILE.html WORKDIR   -> menambah WORKDIR/r_anchor.json['file']
TAP = semua BA di ds-cost/ds-prod (4 region); USTP = ds-ustp. Rp/Kg = sum biaya kumulatif / sum kg; yield = ton kumulatif / rata-rata Ha bulanan.
Mode 5 komponen (PANEN, PUPUK, RAWAT, TRANSPORT, UMUM; dipakai EC5 report) dan 4 komponen (tanpa PUPUK; default tampilan file).
Cek: Jul 5 komp = 1.272,37 / 14,41 (TAP) dan 1.227,93 / 15,11 (USTP) = anchor pbix lama; Nov 4 komp = 927 / 22,28 dan 991 / 22,07 (kartu di file)."""
import re, csv, io, json, sys, os
from collections import defaultdict
s = open(sys.argv[1], encoding='utf-8').read(); wd = sys.argv[2]
def ds(i):
    m = re.search(r'<script[^>]*id="%s"[^>]*>(.*?)</script>' % i, s, re.S); return list(csv.DictReader(io.StringIO(m.group(1).strip())))
cost, prod, ust = ds('ds-cost'), ds('ds-prod'), ds('ds-ustp')
per = sorted({r['period'] for r in prod}); N = len(per)
G4 = ['PANEN', 'RAWAT', 'TRANSPORT', 'UMUM']; G5 = G4 + ['PUPUK']; gm = {'PANEN': 'panen', 'PUPUK': 'pupuk', 'RAWAT': 'rawat', 'TRANSPORT': 'transport', 'UMUM': 'umum'}
F = {}
for m in range(1, N + 1):
    p = per[:m]; kg = sum(float(r['kg_actual']) for r in prod if r['period'] in p)
    ha = defaultdict(float)
    for r in prod:
        if r['period'] in p: ha[r['period']] += float(r['ha_actual'])
    yt = kg / 1000 / (sum(ha.values()) / m)
    rows = ust[:m]; ku = sum(float(r['kg']) for r in rows); yu = ku / 1000 / (sum(float(r['ha']) for r in rows) / m)
    d = {}
    for nm, g in (('5', G5), ('4', G4)):
        ct = sum(float(r['rp_actual']) for r in cost if r['period'] in p and r['grp'] in g)
        cu = sum(float(r[gm[x]]) for r in rows for x in g)
        d['tap' + nm] = [ct / kg, yt]; d['ustp' + nm] = [cu / ku, yu]
    F[m] = d
an = json.load(open(os.path.join(wd, 'r_anchor.json')))
an['file'] = {'src': os.path.basename(sys.argv[1]), 'm': N, 'v': F}
json.dump(an, open(os.path.join(wd, 'r_anchor.json'), 'w'))
for m in (7, N): print(m, {k: [round(x, 2) for x in v] for k, v in F[m].items()})
