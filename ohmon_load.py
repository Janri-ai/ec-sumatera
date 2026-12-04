"""Detail bulanan Overhead (PMY BA 2131 dan Plasma Danobangko BA 2133) -> <wd>/r_ohmon.json (token __OM__).
Sumber: aktual = PRS_COST.OPEX_BIAYA_UMUM (TM), budget PMY = INT_COST.INT_COST_BUDGET (OVERHEAD SITE, TM), tanpa COA 52010119%, 5201010598, 5201012001 (sama dengan q_overhead.sql), per bulan Jan..n.
Budget BA 2133 per COA TIDAK ADA di INT_COST_BUDGET; hanya total bulanan dari ESTATE_COST (GROUP_LEVEL BIAYA UMUM, RP_BUDGET) -> <wd>/ohmon_b2133.txt (10 angka jt, dipisah koma).
Berkas <wd>/ohmon.txt: 'BA|COA|a1,..,an|b1,..,bn' (ribu Rp; q_ohmon.sql). Tie-out aktual per bulan = ESTATE_COST BIAYA UMUM per BA (dicetak).
python3 ohmon_load.py w10 'Jan–Okt 2026'"""
import json,sys,os
wd=sys.argv[1];asof=sys.argv[2]
M=json.load(open(os.path.join(wd,'coa_map.json')))
E={'2131':{'n':'Pemayung (BA 2131)','rows':[]},'2133':{'n':'Plasma Danobangko (BA 2133)','rows':[]}}
for l in open(os.path.join(wd,'ohmon.txt'),encoding='utf-8').read().split():
    b,c,a,g=l.split('|');a=[int(x) for x in a.split(',')];g=[int(x) for x in g.split(',')]
    grp,d=M.get(c) or ['?','?']
    E[b]['rows'].append([grp,int(c),d,a,g])
bt=[float(x) for x in open(os.path.join(wd,'ohmon_b2133.txt')).read().strip().split(',')]
E['2133']['bt']=bt  # budget total bulanan, Rp juta
H=json.load(open(os.path.join(wd,'ohmon_ha.json')))  # Ha ESTATE_COST per bulan (HA_ACTUAL, HA_BUDGET; MAX per afd, jumlah afd; PMY tanpa afd B)
for b in E: E[b]['ha']=H[b]['ha'];E[b]['hab']=H[b]['hab']
n=len(E['2131']['rows'][0][3])
for b,e in E.items():
    ta=[sum(r[3][i] for r in e['rows'])/1e3 for i in range(n)]
    print(b,len(e['rows']),'aktual jt/bulan',[round(x,1) for x in ta],'?' if any(r[0]=='?' for r in e['rows']) else '')
json.dump({'asof':asof,'n':n,'es':E},open(os.path.join(wd,'r_ohmon.json'),'w'),separators=(',',':'),ensure_ascii=False)
