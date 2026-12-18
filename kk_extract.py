#!/usr/bin/env python3
"""Ekstrak angka dari 'Kertas Kerja Outlook Sumatera' (xlsx) -> WORKDIR/kk_outlook.json (dipakai kpi_load.py).
usage: python3 kk_extract.py FILE.xlsx w11"""
import openpyxl, json, sys, os
wb = openpyxl.load_workbook(sys.argv[1], data_only=True); K = wb['Kertas Kerja']; B = wb['Breakdown CPO-OER-Yield']; D = wb['Data']; S = wb['Simulasi OL']
def blk(r0):   # baris FFB, Ha, Yield, EC, EC2, EC3 mulai r0
    g = lambda r, c='I': K[f'{c}{r0 + r}'].value
    return {'ffb': g(0), 'ffb_dec': g(0, 'H'), 'ec': [g(3), g(4), g(5)], 'ec_ytd': [g(3, 'D'), g(4, 'D'), g(5, 'D')]}
O = {'REG': blk(6), '2121': blk(13), '2124': blk(20), '2131': blk(27)}
# plug: OL 1704 = target; tanpa potongan (Simulasi OL baris 19) = Rp/Kg YTD secara konstruksi
O['unplug'] = {'REG': S['E19'].value, '2121': S['B19'].value, '2124': S['C19'].value, '2131': S['D19'].value}
O['cut'] = {'rp_juta': S['E21'].value, 'pct_biaya_des': S['E34'].value, 'rpkg_des_after': S['E36'].value}
mill = []
for r in range(53, 64):
    mill.append([D[f'B{r}'].value, D[f'C{r}'].value, D[f'D{r}'].value, D[f'E{r}'].value, D[f'F{r}'].value])   # tbs, cpo, tgtOER, biaya, penyusutan
O['mill'] = {'m': mill, 'ol': {'cost': K['I37'].value, 'cost2': K['I38'].value, 'oer': K['I36'].value, 'tbs': K['I34'].value, 'cpo': K['I35'].value},
             'tgt': {'cost': K['J37'].value, 'cost2': K['J38'].value, 'oer1y': K['J36'].value}}
O['yield'] = {'inti_nov': B['C33'].value / 1000, 'inti_ol': B['C36'].value / 1000, 'pl_nov': B['D33'].value / 1000, 'pl_ol': B['D36'].value / 1000, 'oer_inti': B['C20'].value, 'oer_pl': B['D20'].value}
O['dano'] = {'ffb': K['I40'].value, 'ec_ol': K['I43'].value, 'ffb_dec': K['H40'].value}
json.dump(O, open(os.path.join(sys.argv[2], 'kk_outlook.json'), 'w'), indent=0)
print(json.dumps({k: v for k, v in O.items() if k != 'mill'}, indent=0)[:1500])
