#!/usr/bin/env python3
"""Data tab 'Report KPI Reg Sumatera' -> WORKDIR/r_kpi.json (token __KPI__).
usage: python3 kpi_load.py w11
Sumber: ec_mon.txt, r_amp/r_ampb, sd_bud, r_sd, r_olst, r_hstm, r_capex, r_g25, r_dano (+ konstanta dari file KPI VP Sumatera: baris Plasma, Mill, kolom 2025, OER implisit).
Kolom nilai per baris: [2025, tFY, tMar, tJun, tSep, tNov, tFY2, aMar, aJun, aSep, aNov, OL] -> disimpan sbg dict."""
import json, os, sys, collections
wd = sys.argv[1]; L = lambda f: json.load(open(os.path.join(wd, f)))
M = [3, 6, 9, 11]; n = 11
sd, amp, ampb, olst, hstm, cx, g25, dano = L('r_sd.json'), L('r_amp.json'), L('r_ampb.json'), L('r_olst.json'), L('r_hstm.json'), L('r_capex.json'), L('r_g25.json'), L('r_dano.json')
KK = json.load(open(os.path.join(wd, 'kk_outlook.json')))   # dari kk_extract.py (Kertas Kerja Outlook Sumatera Nov 2026)
sb = collections.defaultdict(dict)
for ba, k, y, d in json.load(open(os.path.join(wd, 'sd_bud.json'))): sb[ba][int(k)] = (float(y), float(d))
ec = collections.defaultdict(list)
for l in open(os.path.join(wd, 'ec_mon.txt')):
    p = l.split()
    if p: ec[p[0]].append([int(p[1])] + [float(x) for x in p[2:18]])
BAS = ['2121', '2124', '2131']; NM = {'2121': 'SEK', '2124': 'SBR', '2131': 'PMY'}
# ---- file KPI VP Sumatera (sheet VP-SUM), kolom D=2025, E=target FY, F-H=target YTD Mar/Jun/Sep, I=FY, J-L=aktual YTD Mar/Jun/Sep, M=aktual YTD Nov, N=Outlook
FILE = {
 'ec':   [1457.377769662045, 1655.288748443109, 2133.558873352758, 1830.920818307242, 1725.874614465951, 1655.288748443109, 1786.362666776361, 1917.899544331397, 1747.455924645938, 1757, 1704],
 'ec2':  [1237.923280182915, 1357.064921584302, 1845.96654119982, 1540.548863743601, 1431.7797934128, 1357.064921584302, 1489.779212472284, 1645.637408643378, 1475.131969255388, 1493, 1397.0001478924012],
 'ec3':  [914.9117325909208, 991.6574225902418, 1124.448174914023, 1057.927021064497, 1018.649808846168, 991.6574225902418, 1103.237333542545, 1128.267262799665, 1077.238135110917, 1054, 1020.8395663192348],
 'pl':   [922.0095259369617, 1345.393834864316, 2148.776250468191, 1772.281821026406, 1460.653075924718, 1345.393834864316, 1200.240809351567, 951.3914780683352, 869.6348111671932, 882, 864.7081584721743],
 'mill': [138.731367529802, 129.5365896996047, 105.8584273616375, 140.0808528193865, 134.2475184586309, 129.5365896996047, 90.685155868151, 131.8586747362012, 128.8633525819316, 132.67, 128.6899],
 'mill2':[104.6016239928559, 98.33303229356343, 83.69285595275842, 106.8669689688709, 102.1018191144933, 98.33303229356343, 67.72353143328455, 100.2548711510214, 99.47119617611754, 103.61, 100.5017],
 'cpo':  [6.356150626657771, 6.419575744347418, 1.421670789796161, 3.030072603955906, 4.739458123239216, 6.419575744347418, 1.373603773584906, 2.812993452544344, 4.612818810531166, 5.879035925420646, 6.486070895861755],
 'ffb':  [87484.473, 112289.5000459665, 24867.05505577257, 52999.87901348978, 82899.95633542855, 112289.5000459665, 23580.605, 48561.915, 78101.165, 98879, 108847],
 'cpop': [2.210944081553519, 3.317264024955973, 0.652305918814994, 1.466393380830132, 2.374080962667307, 3.317264024955973, 0.3785784118176767, 0.9833076342287148, 2.77, 3.426832069836894, 3.702504020215943],
 'ffbp': [7892.347000000001, 7375.896745543503, 1450.417399941445, 3260.542089131943, 5278.763940834227, 7375.896745543503, 1228.89, 2967.285, 4874.815, 6141, 6653],
 'cx':   [31871.410749, 23921.262334, 20770.984594, 22344.014716, 23663.589314, 23921.262334, 4147.100244, 9310.98087, 17789.597295, 19403.312963, 22373.47861115]}
# ---- Ha TM akhir bulan per BA (Hectare Statement; BA 2131 penuh sesuai basis file KPI)
HA = collections.defaultdict(lambda: collections.defaultdict(float))
for ba, afd, m, ha in hstm: HA[ba][int(m)] += float(ha)
# ---- agregasi per BA: kumulatif sampai bulan m
def cum(ba, m):
    a = [0.0] * 7; b = [0.0] * 7; t = tb = 0.0
    for r in ec[ba]:
        if r[0] <= m:
            for i in range(7): a[i] += r[1 + i]; b[i] += r[8 + i]
            t += r[15]; tb += r[16]
    am = sum(amp[ba][:m]) / 1000; ab = sum(ampb[ba][:m]) / 1000
    return {'a': a, 'b': b, 'ton': t, 'tonb': tb, 'amp': am, 'ampb': ab}
def fy(ba):
    c = cum(ba, n); o = olst['es'][ba]
    b = [c['b'][k] + sb[ba][k][1] for k in range(7)]
    ab = c['ampb'] + sum(ampb[ba][:n]) / 1000 / n          # Des budget Sewa AMP = rata-rata bulanan Jan-Nov (asumsi)
    return {'b': b, 'ampb': ab, 'tonb': sd['ba'][ba]['tgt'], 'ol': o['ol'], 'olton': o['ton'][2]}
def rpkg(v, t): return v * 1000.0 / t if t else None
def ecv(c, kind):      # c: dict a/b, amp -> (total, tanpa penyusutan & AMP, tanpa penyusutan & AMP & pupuk) dalam juta
    pass
def tot_set(a, am):    # a[0..6] komponen (5 = Umum incl AMP, 6 = Penyusutan); am = Sewa AMP
    t = sum(a); x2 = t - a[6] - am; return [t, x2, x2 - a[2]]
def merge(*cs):
    o = {'a': [0.0] * 7, 'b': [0.0] * 7, 'ton': 0.0, 'tonb': 0.0, 'amp': 0.0, 'ampb': 0.0}
    for c in cs:
        for i in range(7): o['a'][i] += c['a'][i]; o['b'][i] += c['b'][i]
        for k in ('ton', 'tonb', 'amp', 'ampb'): o[k] += c[k]
    return o
def mergefy(*fs):
    o = {'b': [0.0] * 7, 'ampb': 0.0, 'tonb': 0.0, 'ol': [0.0] * 8, 'olton': 0.0}
    for f in fs:
        for i in range(7): o['b'][i] += f['b'][i]
        o['ampb'] += f['ampb']; o['tonb'] += f['tonb']; o['olton'] += f['olton']
        for i in range(8): o['ol'][i] += f['ol'][i]
    return o
CUM = {ba: {m: cum(ba, m) for m in M} for ba in BAS}; FYD = {ba: fy(ba) for ba in BAS}
CUM['REG'] = {m: merge(*[CUM[b][m] for b in BAS]) for m in M}; FYD['REG'] = mergefy(*[FYD[b] for b in BAS])
HAE = {ba: {m: HA[ba][m] for m in M} for ba in BAS}; HAE['REG'] = {m: sum(HAE[b][m] for b in BAS) for m in M}
HAB = {'2121': sd['ba']['2121']['hab'], '2124': sd['ba']['2124']['hab'], '2131': sd['ba']['2131']['hab']}; HAB['REG'] = sum(HAB[b] for b in BAS)
# OER Inti implisit dari file (Region): oer(m) = yield_file(m) x Ha(m) / FFB_file(m)
OER = {m: FILE['cpo'][6 + i] * HAE['REG'][m] / FILE['ffb'][6 + i] for i, m in enumerate(M)}
OER_TGT = 0.245        # target OER Inti (artifact Laporan BBB Mill, TGI)
def inti_rows(key):
    c, f = CUM[key], FYD[key]; rows = []
    def ecrow(label, idx, w, key=key):
        act = []
        for m in M:
            a = c[m]; t = tot_set(a['a'], a['amp'])[idx]; act.append(rpkg(t, a['ton']))
        tg = []
        for m in M:
            a = c[m]; t = tot_set(a['b'], a['ampb'])[idx]; tg.append(rpkg(t, a['tonb']))
        # target FY
        ft = tot_set(f['b'], f['ampb'])[idx]; tfy = rpkg(ft, f['tonb'])
        ol = KK[key]['ec'][idx]    # OL dari Kertas Kerja (Region = target 1.704 hasil potongan biaya Des; lihat catatan di tab)
        return {'k': label, 'u': 'Rp/Kg', 'd': 1 if False else 0, 'v': [None, tfy, tg[0], tg[1], tg[2], tg[3], tfy, act[0], act[1], act[2], act[3], ol], 'dir': 'lo', 'sc': 'T' if w else None, 'w': w}
    rows.append(ecrow('Estate Cost - Palm Oil', 0, 0.13))
    rows.append(ecrow('Estate Cost (Without Depreciation & Rent AMP) - Palm Oil', 1, 0))
    rows.append(ecrow('Estate Cost (Without Depreciation, Rent AMP & Fertilizer) - Palm Oil', 2, 0))
    return rows
def capex_row(key):
    es = {'2121': ['S21'], '2124': ['S24'], '2131': ['S22'], 'REG': ['S21', 'S24', 'S22']}[key]
    pl = 0.0; tx = []
    for e in es:
        for g in cx['es'][e]['g']:
            if g['n'] != 'Bangunan dan perumahan': continue
            for p in g['p']:
                pl += p['pl']
                for t in p['t']: tx.append((t[0], t[3]))
    lim = ['2026-03-31', '2026-06-30', '2026-09-30', '2026-11-30']
    act = [sum(v for d, v in tx if d <= x) for x in lim]
    tg = [None, None, None, None]
    if key == 'REG': tg = [FILE['cx'][2], FILE['cx'][3], FILE['cx'][4], None]
    return {'k': 'Capex non Plantation [Bangunan]', 'u': 'Rp Mio', 'v': [FILE['cx'][0] if key == 'REG' else None, pl, tg[0], tg[1], tg[2], tg[3], pl, act[0], act[1], act[2], act[3], None], 'dir': 'hi', 'sc': 'U', 'w': 0.05, 'nf': 0}
def ffb_cpo(key):
    c, f = CUM[key], FYD[key]
    g = g25['es']; t25 = None
    if key in BAS: t25 = sum(g[key]['t25'])
    else: t25 = sum(sum(g[b]['t25']) for b in BAS)
    olt_ = KK[key]['ffb']
    ffb = {'k': 'FFB Production (Inti)', 'u': 'Ton', 'v': [t25, f['tonb'], c[3]['tonb'], c[6]['tonb'], c[9]['tonb'], c[11]['tonb'], f['tonb'], c[3]['ton'], c[6]['ton'], c[9]['ton'], c[11]['ton'], olt_], 'dir': 'hi', 'sc': None, 'w': 0, 'nf': 0}
    yl = lambda ton, m: ton * OER[m] / HAE[key][m]
    ytg = lambda tonb: tonb * OER_TGT / HAB[key]
    cpo = {'k': 'CPO Yield Inti', 'u': 'Ton/Ha', 'v': [FILE['cpo'][0] if key == 'REG' else None, ytg(f['tonb']), ytg(c[3]['tonb']), ytg(c[6]['tonb']), ytg(c[9]['tonb']), ytg(c[11]['tonb']), ytg(f['tonb']), yl(c[3]['ton'], 3), yl(c[6]['ton'], 6), yl(c[9]['ton'], 9), yl(c[11]['ton'], 11), yl(olt_, 11)], 'dir': 'hi', 'sc': 'U', 'w': 0.10, 'nf': 2}
    return [ffb, cpo]
MM = KK['mill']['m']
def mcum(m, kind):
    tb = sum(x[0] for x in MM[:m]); cp = sum(x[1] for x in MM[:m]); cs = sum(x[3] for x in MM[:m]); dp = sum(x[4] for x in MM[:m])
    return {'tbs': tb, 'cpo': cp, 'c': cs / tb * 1000 / 1000 * 1000 / 1000 if False else cs / tb / 1000, 'c2': (cs - dp) / tb / 1000, 'oer': cp / tb * 100, 'toer': sum(x[0] * x[2] for x in MM[:m]) / tb * 100}
MC = {m: mcum(m, 0) for m in M}
def mill_rows(src):
    ol = KK['mill']['ol']; tg = KK['mill']['tgt']; fl = FILE
    r1 = {'k': 'Mill Cost - Oil Palm', 'u': 'Rp/Kg TBS olah', 'v': [fl['mill'][0], tg['cost'], fl['mill'][2], fl['mill'][3], fl['mill'][4], tg['cost'], tg['cost'], MC[3]['c'], MC[6]['c'], MC[9]['c'], MC[11]['c'], ol['cost']], 'dir': 'lo', 'sc': 'U', 'w': 0.05, 'nf': 1, 'src': src}
    r2 = {'k': 'Mill Cost (Without Depreciation & Rent AMP) - Oil Palm', 'u': 'Rp/Kg TBS olah', 'v': [fl['mill2'][0], tg['cost2'], fl['mill2'][2], fl['mill2'][3], fl['mill2'][4], tg['cost2'], tg['cost2'], MC[3]['c2'], MC[6]['c2'], MC[9]['c2'], MC[11]['c2'], ol['cost2']], 'dir': 'lo', 'sc': None, 'w': 0, 'nf': 1, 'src': src}
    return [r1, r2]
def frow(k, u, key, dirn, sc, w, nf=0, nov_tgt=False):
    v = FILE[key]; return {'k': k, 'u': u, 'v': [v[0], v[1], v[2], v[3], v[4], None, v[5], v[6], v[7], v[8], v[9], v[10]], 'dir': dirn, 'sc': sc, 'w': w, 'nf': nf, 'src': 'file'}
OUT = {'unplug': KK['unplug'], 'cut': KK['cut'], 'asof': 'YTD Nov 2026', 'tabs': {}, 'oer': {str(m): round(OER[m], 5) for m in M}, 'hae': {k: {str(m): round(v, 1) for m, v in d.items()} for k, d in HAE.items()}, 'hab': HAB}
for key in ['REG'] + BAS:
    rows = inti_rows(key)
    for r in rows: r['nf'] = 0
    rows += ffb_cpo(key) + [capex_row(key)]
    if key == 'REG':
        rows.insert(3, dict(frow('Estate Cost - Plasma (BA 2132 + 2133)', 'Rp/Kg', 'pl', 'lo', 'T', 0.02), nf=0))
        yp = frow('CPO Yield Plasma', 'Ton/Ha', 'cpop', 'hi', 'U', 0.04, 2); yp['v'][10] = KK['yield']['pl_nov']; yp['v'][11] = KK['yield']['pl_ol']; yp['src'] = 'file; Nov & OL: Kertas Kerja'
        fp = frow('FFB Production (Plasma)', 'Ton', 'ffbp', 'hi', None, 0, 0)
        pl = [r for r in rows if r['k'].startswith('Estate Cost - Plasma')][0]; pl['v'][11] = KK['dano']['ec_ol']; pl['src'] = 'file; OL: Kertas Kerja'
        rows += [yp, fp] + mill_rows('Kertas Kerja')
    OUT['tabs'][key] = rows
# ---- MILL
ol_ = KK['mill']['ol']
OUT['tabs']['MILL'] = mill_rows('Kertas Kerja') + [
    {'k': 'TBS olah (BBB Mill)', 'u': 'Ton', 'v': [None, None, None, None, None, 309401, None, MC[3]['tbs'], MC[6]['tbs'], MC[9]['tbs'], MC[11]['tbs'], ol_['tbs']], 'dir': 'hi', 'sc': None, 'w': 0, 'nf': 0, 'src': 'Kertas Kerja'},
    {'k': 'CPO produksi (BBB Mill)', 'u': 'Ton', 'v': [None, None, None, None, None, 68145.8, None, MC[3]['cpo'], MC[6]['cpo'], MC[9]['cpo'], MC[11]['cpo'], ol_['cpo']], 'dir': 'hi', 'sc': None, 'w': 0, 'nf': 0, 'src': 'Kertas Kerja'},
    {'k': 'OER (CPO / TBS olah)', 'u': '%', 'v': [None, KK['mill']['tgt']['oer1y'] * 100, MC[3]['toer'], MC[6]['toer'], MC[9]['toer'], MC[11]['toer'], KK['mill']['tgt']['oer1y'] * 100, MC[3]['oer'], MC[6]['oer'], MC[9]['oer'], MC[11]['oer'], ol_['oer'] * 100], 'dir': 'hi', 'sc': None, 'w': 0, 'nf': 2, 'src': 'Kertas Kerja'}]
# ---- DANO BANGKO (BA 2133)
da = dano; cumd = lambda arr, m: sum(arr[:m])
cost = [sum(r) / 1000 for r in da['a']]          # juta per bulan
def d_rp(m): return rpkg(cumd(cost, m), cumd(da['ton'], m))
def d_tg(m): return rpkg(cumd(da['btot'], m) / 1000, cumd(da['tonb'], m))
OER_PL = 23.59 / 100
dy = lambda m: cumd(da['ton'], m) * OER_PL / da['ha'][m - 1]
OUT['tabs']['DANO'] = [
 {'k': 'Estate Cost - Plasma (BA 2133)', 'u': 'Rp/Kg', 'v': [None, None, d_tg(3), d_tg(6), d_tg(9), d_tg(11), None, d_rp(3), d_rp(6), d_rp(9), d_rp(11), KK['dano']['ec_ol']], 'dir': 'lo', 'sc': None, 'w': 0, 'nf': 0},
 {'k': 'FFB Production (Plasma, BA 2133)', 'u': 'Ton', 'v': [None, None, cumd(da['tonb'], 3), cumd(da['tonb'], 6), cumd(da['tonb'], 9), cumd(da['tonb'], 11), None, cumd(da['ton'], 3), cumd(da['ton'], 6), cumd(da['ton'], 9), cumd(da['ton'], 11), KK['dano']['ffb']], 'dir': 'hi', 'sc': None, 'w': 0, 'nf': 0},
 {'k': 'CPO Yield Plasma', 'u': 'Ton/Ha', 'v': [None, None, None, None, None, None, None, None, None, None, KK['yield']['pl_nov'], KK['yield']['pl_ol']], 'dir': 'hi', 'sc': None, 'w': 0, 'nf': 2, 'src': 'Kertas Kerja (TBS Dano x OER plasma / Ha TM)'}]
json.dump(OUT, open(os.path.join(wd, 'r_kpi.json'), 'w'), separators=(',', ':'))
# ---- tie-out ke file (Region)
R = {r['k']: r['v'] for r in OUT['tabs']['REG']}
print('OER implisit', {m: round(OER[m] * 100, 2) for m in M}, '| Ha Reg', {m: round(HAE['REG'][m], 1) for m in M}, '| HaB', round(HAB['REG'], 1))
for k, key in [('Estate Cost - Palm Oil', 'ec'), ('Estate Cost (Without Depreciation & Rent AMP) - Palm Oil', 'ec2'), ('Estate Cost (Without Depreciation, Rent AMP & Fertilizer) - Palm Oil', 'ec3'), ('FFB Production (Inti)', 'ffb'), ('CPO Yield Inti', 'cpo')]:
    ours = [None if x is None else round(x, 3) for x in R[k]]; ref = [round(x, 3) for x in FILE[key]]
    print(k[:40].ljust(40), 'ours', ours[1:], '\n'.ljust(41), 'file', ref[1:])
for ba in BAS:
    print(NM[ba], [None if x is None else round(x, 2) for x in {r['k']: r['v'] for r in OUT['tabs'][ba]}['Estate Cost - Palm Oil']])
print('DANO', [[None if x is None else round(x, 2) for x in r['v']] for r in OUT['tabs']['DANO']])
print('CAPEX REG', [None if x is None else round(x) for x in R['Capex non Plantation [Bangunan]']])
