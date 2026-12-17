#!/usr/bin/env python3
"""Struktur biaya: Act bulan laporan, Est Des, OL YTD setahun (Rp juta) per estate + Region -> WORKDIR/r_olst.json
usage: python3 ol_struct.py WORKDIR [infra_pct=80 rawat_turun=15]
Asumsi Des (permintaan Janri, 17 Des 2026): panen & transport = Rp/Kg bulan laporan x ton Des; rawat = (1-15%) x rawat bulan laporan (Ha TM sama);
umum (di luar Sewa AMP) dan Sewa AMP = rata-rata bulanan YTD; penyusutan = rata-rata bulanan YTD; infra = 80% x budget Des; pupuk = aktual + sisa kg sampai 100% rekomendasi x tarif aktual."""
import json, os, sys
wd = sys.argv[1]; ip = float(sys.argv[2]) / 100 if len(sys.argv) > 2 else .8; rt = float(sys.argv[3]) / 100 if len(sys.argv) > 3 else .15
L = lambda f: json.load(open(os.path.join(wd, f)))
D, amp = L('r_sd.json'), L('r_amp.json'); n = D['m']
nov = {}
for l in open(os.path.join(wd, 'ec_mon.txt')):
    p = l.split()
    if int(p[1]) == n: nov[p[0]] = ([float(x) for x in p[2:9]], float(p[16]), float(p[17]))
ROWS = ['Perawatan', 'Infra', 'Pemupukan', 'Panen', 'Transport Panen', 'Penyusutan', 'Sewa AMP', 'Umum (di luar Sewa AMP)']
out = {'m': n, 'rows': ROWS, 'es': {}}
for ba, d in D['ba'].items():
    a = d['a']; nc, nt, nb = nov[ba]; tonD = d['q4ol']; kgA, kgR = d['kg']; rp = a[2] / kgA
    am = amp[ba][n - 1] / 1000; amy = d['amp9']
    # komponen: indeks ESTATE_COST 0 rawat,1 infra,2 pupuk,3 panen,4 transport,6 penyusutan,5 umum (termasuk AMP)
    N = [nc[0], nc[1], nc[2], nc[3], nc[4], nc[6], am, nc[5] - am]
    A = [a[0], a[1], a[2], a[3], a[4], a[6], amy, a[5] - amy]
    E = [(1 - rt) * nc[0], ip * d['bq4'][1], max(0, kgR - kgA) * rp, nc[3] / nt * tonD, nc[4] / nt * tonD, a[6] / n, amy / n, (a[5] - amy) / n]
    out['es'][ba] = {'ha': d['ha'], 'ton': [nt, tonD, d['ton9'] + tonD], 'tonb': [nb, d['tgt'] - d['tgt9'], d['tgt']], 'nov': N, 'dec': E, 'ol': [x + y for x, y in zip(A, E)], 'ytd': A}
json.dump(out, open(os.path.join(wd, 'r_olst.json'), 'w'), separators=(',', ':'))
for ba, v in out['es'].items(): print(ba, 'ton', [round(x, 1) for x in v['ton']], 'OL', [round(x) for x in v['ol']], 'total', round(sum(v['ol'])))
