# EC Sumatera — Site Operational Report (BA 2121 SEK, 2124 SBR, 2131 PMY)

Web report "Site Operational Report-YTD <bulan> 2026": satu file HTML (template.html + data JSON) dengan tab Hectare Statement, Summary, Produksi, Estate Cost, Produktivitas Pemanen, Perawatan, Pemupukan, Gaji & Premi, Cost Element, Overhead Cost, Head Count Staff, Head Count Non-Staff, HK NS to OH, Capex.

Baca PLAYBOOK.md dulu: sumber data tiap tab, aturan validasi, dan jebakan data (JOB_CODE kosong, bulan setelah bulan laporan adalah proyeksi, dst).

## Alur
1. Jalankan query q_*.sql di Snowflake (MCP Snowflake) → simpan ke work/ (mis. work/hcns.txt, work/oj.txt, work/oh_ytd.txt).
2. Loader per tab ubah hasil query jadi work/r_*.json (hc_load.py, hcns_load.py, oj_load.py, overhead_load.py, gaji_load.py, ...).
3. `python3 build.py 2026 10 w10 w10/newNN.html` (tahun, bulan, folder kerja, output) menyuntikkan JSON ke token __HC__, __HN__, __OJ__, __OH__, __CX__ dst di template.html.
4. `python3 smoke.py w10/newNN.html w10/smokeNN` (Playwright): harus tanpa error, scrollWidth desktop 1200 / mobile 400.
5. Publikasikan hasil sebagai artifact/HTML. Jangan edit hasil build; edit template.html lalu build ulang.

## Aturan penting
- Head Count Staff: hanya sheet "FIX Region Kalteng & Sumatera"; validasi total harus "validasi beda: 0".
- Head Count Non-Staff: NIK aktif payroll akhir bulan (INT_MASTER_KARYAWAN_NON_STAFF_BULANAN), bukan INT_MPE; gabungkan jabatan sama lintas JOB_TYPE; Nov 2026: SEK 786 / SBR 685 / Karet 337 / PMY 51 (Okt dihitung ulang: 786 / 685 / 352 / 50).
- HK NS to OH: biaya per jabatan COA 5201010101 dari INT_COST_ALOKASI; tidak persis sama dengan OPEX_BIAYA_UMUM (catatan ada di halaman).
- Overhead Cost harus cocok dengan ESTATE_COST LEVEL_1='BIAYA UMUM' YTD.
- Data sumber (xlsx) tidak disertakan; minta file terbaru dari Janri. Per YTD Nov 2026 yang belum diperbarui: Tarikan BBC (SAP, outlook Des = estimasi run-rate aktual 1–15 Des ÷ 13 hari kerja × 27, w11/r_bbcout.json), MPP/MPE staff, anchor pbix (Jan–Jul; USTP/TAPG Okt = angka dari pemilik). Capex sudah posisi 16 Des 2026. Tab Budget 2027 dihapus (25 Nov 2026) karena belum ada data; kembalikan dari riwayat git bila file KK_OL tersedia.
- Folder kerja per periode (w10 = Oktober, w11 = November). Loader sekarang menerima folder kerja sebagai argumen dan tidak lagi berisi angka tertanam (ce_load, gaji_load, rawat_load, rawout_load, rawnorm_load, oj_load, hcns_load, overhead_load).

- Catatan Nov 2026: sd_load.py hanya menjumlah outlook BBC bulan > bulan laporan (sebelumnya Okt ikut menjumlah bulan yang sudah aktual: OL YTD Des di v230 terlalu tinggi ±5,9 rb ton SEK). ec_mon.txt: biaya dari r_sumcost, ton aktual dari r_mon, ton budget dari r_bgtblok (bukan r_mon). Baris CE baru 'New TPH - Transports'. COA 5201011604 (2124) belum dipetakan di coa_map.json.
- Struktur biaya Act Nov / Est Des / OL YTD (tab Summary): python3 ol_struct.py w11 -> r_olst.json -> token __OLST__ (asumsi Des di docstring ol_struct.py).
- Growth 1Y 2025 vs 2026 OL (tab Summary): data 2025 bulanan (ton dari INT_PENCAPAIAN_PRODUKSI_PANEN, Ha TM dari INT_HEKTAR_BLOK) di w11/r_g25.json (salinan: g25_data.json di Project), token __G25__; 2026 OL = ton9+q4ol dari r_sd.json. Ha TM SEK naik 1.825 -> 2.744 ha di Jan 2026 (kemungkinan TBM->TM), perlu konfirmasi.

- Tab "Report KPI Reg Sumatera" (Des 2026, v238): format mirip file KPI_OUTLOOK_FY_2026_VP_SUMATERA (sheet VP-SUM), sub-tab Region/SEK/SBR/PMY/MILL/Dano Bangko. `python3 kpi_load.py w11` -> w11/r_kpi.json -> token __KPI__ (build.py). Hanya KPI yang punya data; baris Plasma & Mill Region/MILL disalin dari file KPI (konstanta FILE di kpi_load.py, perlu diganti tiap update file). EC "tanpa penyusutan" = total - Penyusutan - Sewa AMP. CPO Yield Inti = FFB x OER Inti (diturunkan dari file: 25,62/25,47/25,97/26,15%) / Ha TM akhir periode; OER sama untuk semua estate. Skala skor T (biaya) & U (lainnya) diturunkan dari file. Selisih belum terjelaskan: Capex Bangunan aktual Nov 14.403 (Report Capex 16 Des) vs 19.403 (file); EC Jun 1.937 vs 1.918; OL FFB 109.230 vs 108.847.
- KPI update 18 Des (v239): Outlook, Mill, Plasma/Dano dari xlsx "Kertas Kerja Outlook Sumatera Nov2026" via `python3 kk_extract.py FILE.xlsx w11` -> w11/kk_outlook.json (dibaca kpi_load.py). OL EC Region 1.704 = hasil potongan biaya Des (Rp 6,1 M), bukan prakiraan; tanpa potongan = 1.760 (= Rp/Kg YTD).
- Correlation chart (v240, 22 Des): anchor USTP/TAP dari file "Summary Cost 2026 NOV.html" via `python3 anchor_file.py FILE.html w11` (menambah r_anchor.json["file"], per bulan, mode 5 komponen = incl. pupuk dan 4 komponen = tanpa pupuk) + pupuk per afd per bulan di w11/r_corrfp.json (token CORR.fp). Hitung ulang Jul 5 komp = 1.272/14,41 (TAP) dan 1.228/15,11 (USTP) = anchor pbix lama. Kartu file default memakai 4 komponen (tanpa pupuk): TAP 927 / 22,28, USTP 991 / 22,07; dengan pupuk Nov: TAP 1.313, USTP 1.310. Nama TAPG diganti TAP.
