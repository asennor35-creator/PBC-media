# Buku Induk PBC (baca ini dulu di setiap obrolan baru)

Diperbarui: 22 Nov 2026. Pemilik: Abraham Norasen (hanya pakai HP Android, pesan suara Bahasa Indonesia).
Aturan hemat (WAJIB): baca file ini saja, jangan membaca ulang semua file/riwayat. Jangan banyak bertanya; ambil keputusan wajar lalu kerjakan. Balasan ke Bapak maksimal 3–5 baris, langsung hasil. Kerja tetap lengkap dan dicek. Satu obrolan = satu urusan.

## PETA SISTEM — cara mulai setiap obrolan (22 Nov 2026)
Jangan minta Bapak mengulang konteks, unggah ulang, atau memberi sandi lagi. Urutan:
1. Memori Claude (otomatis termuat) + file ini. Detail per urusan ada di memori /areas/*.
2. Repo: tambahkan sendiri (add_repo) PBC-media (publik: media, aplikasi HP, buku ini), pbc-os (privat: Marketing OS, register klien `docs/KLIEN.md`, brankas akses), pbc-sistem (ERP publik), pbc-sistem-ops (privat). JANGAN taruh data klien/angka/rekening di repo publik.
3. Riwayat chat lama: cari sendiri (conversation_search) bila data belum tercatat; lalu catat.
4. Daftar induk semua dokumen klien: Sheet "Register Dokumen Klien PBC" claude.ai/artifact/Tp4H5CdVjU2Cz9dDShvo62 (link file/chat per dokumen; tambah baris tiap dokumen baru). File: Drive "PBC Dokumen Klien" (id 1NP4gdIfj_WAhxJ4RZ5GMCWrD3wSYoueE), subfolder per klien. Semua PDF + sumber wajib disimpan di sini dan dicatat di pbc-os docs/KLIEN.md.
5. Sambungan permanen (tidak perlu login ulang): Google Drive, Metricool, Adobe, SketchUp, WordPress.com (akun asennor35 — situs pratamabuild.id BELUM tersambung via Jetpack, jadi tidak muncul). Cek dengan ListConnectors; bila kedaluwarsa, sebut nama sambungannya saja.
6. Website pratamabuild.id (sejak 29 Nov kunci juga tersimpan terenkripsi di pbc-os akses/wp.enc, dibuka otomatis oleh workflow lewat SUPABASE_SERVICE_KEY — ambil.py wp langsung OK): jalankan `python3 scripts/akses/ambil.py wp` dari klon pbc-os → membuat ~/wp.sh + ~/.wpk (izin 600) tanpa sandi muncul di chat. Sumbernya GitHub Secret pbc-os `WP_APP_PASSWORD` (+ opsional `WP_LOGIN`, default assenor35@gmail.com) lewat workflow akses-sesi.yml (dienkripsi ke kunci sementara sesi). Bila hasil BELUM_DIISI: minta Bapak isi secret itu sekali (jangan minta sandi lewat chat).
7. Kalau permintaan Bapak bisa berarti beberapa dokumen/proyek: tawarkan pilihan singkat ("maksudnya PBC/QTN/1126/001, Pak?"), jangan suruh menjelaskan ulang.
8. Batas platform: chat lama tidak bisa digabung jadi satu; file di sesi lama hilang (karena itu wajib simpan ke Drive); sandi tidak boleh di memori/chat/repo polos.

## Akses dan alat
- Metricool brand 7567559, zona Asia/Jakarta. Kanal: IG, FB, TikTok, YouTube, Google Business (gmb).
  - Update posting = kirim payload lengkap; id berubah, uuid tetap. `draft:true` = tahan.
  - Musik IG Reel lewat audioConfiguration; TikTok foto `autoAddMusic`.
  - IG Collab: `instagramData.collaborators`.
- Media: repo GitHub asennor35-creator/PBC-media (raw URL). Pakai nama file baru tiap revisi (cache).
- Website pratamabuild.id (WordPress), REST lewat ~/wp.sh + ~/.wpk — ambil lewat pbc-os scripts/akses/ambil.py (lihat PETA SISTEM no. 6), JANGAN minta sandi lewat chat.
  - Halaman depan: ID 344 / EN 415.
  - Snippet 8 = flag purge (naikkan tiap publish, terakhir '70'). Snippet 11 = tampilan desktop + notranslate.
  - Klik tombol: /wp-json/pbc/v1/wa-stats
- Google Drive folder "PBC conten" id 1ZSJsjv8XDZXkc1wLqI4kt2xPdrwohEWk (foto, video, musik dari Bapak).
- Dokumen laporan: PBC Media: Audit & Rencana Aksi (Claude Docs) https://claude.ai/artifact/GrHcfRCcQiRzWKCxUBtCEg

## Aturan konten (wajib)
- Semua posting PBC wajib musik.
- Foto terbaik dan harus sesuai material (batu alam bukan keramik). Ragu = tahan posting.
- Desain carousel: "Foto penuh" (utama), "Catatan lapangan" sesekali.
- Jangan kelihatan AI.
- Caption ditulis Claude, berisi kata kunci (kontraktor Bali, renovasi rumah, dll.), berbasis standar (SNI) tanpa menyebut sumber.
- Video editan Bapak diposting apa adanya.
- Website: buka bahasa Inggris, video hanya CapCut Bapak, blok animasi tetap di atas.
- IG pribadi @abraham_norasen: Bapak posting sendiri jam 07.00.
  - Materi (9 slide + caption) dikirim otomatis 06.45 WITA dari konten/pribadi/index.json.
  - Slide teks panjang, tanpa label "Founder".

## Data (31 Okt, minggu 24–30 Okt)
- Pemenang: video proses dengan hook di detik 0 (rata-rata 56,6% bertahan vs baseline 31%).
  - Panel lengkung 25 Okt: 1.520 tayangan IG.
  - Epoxy kafe: 762 TikTok.
- Lemah: iklan sistem di akun PBC (11), video mentah tanpa hook, reel dari slide.
- Pengikut: IG 98, TikTok 868. Detail di dokumen laporan, tab "Laporan 31 Okt".
- Eksperimen: E1 terbukti, E5 terbukti sebagian, E3 diuji 2–3 Nov.

## Jadwal terjadwal
- 1 Nov OSB (video + gmb).
- 2 Nov epoxy (IG reel musik, FB/YT, TikTok foto, gmb).
- 3 Nov retak (sama).
- Keramik: draft, tunggu foto keramik asli + "oke keramik" dari Bapak.
- 4 Nov plafon, 5 Nov rockwool, 6 Nov panel lengkung: video CapCut Bapak apa adanya (IG/FB/TikTok/YT 19.00 WIB + gmb 19.10).
- 7 Nov kosong: perlu video baru dari Bapak.
- Hari kosong sebelumnya: 27 Okt dan 30 Okt (jangkauan IG jatuh ke 1–43/hari).
- IG pribadi: index.json habis 2 Nov, perlu konten minggu 2.

## Tugas tertunda
1. Total harga kabinet ("Brapa").
   - Hitungan terakhir ≈ Rp 14,9–21,2 jt, belum termasuk box.
   - Perlu jumlah box, finishing 2 sisi atau tidak, rockwool, upah harian.
   - Lalu buat penawaran resmi PBC.
2. Audit operasional (permintaan 28 Okt).
   - Hanya baca, tanpa mengubah apa pun.
   - Pisahkan fakta, dugaan, dan rekomendasi.
   - Laporan untuk dikirim ke ChatGPT.
3. Konten minggu 2 (IG pribadi dari 3 Nov, PBC dari 4 Nov).
4. Rencana 100 juta / 30 hari: iklan tertarget, arsitek/agen, follow-up lead (lead peredam Kuta).
5. Konfirmasi: foto upload "file_0000*.png" asli atau hasil edit AI?
6. Cek kenapa klik website 0 tercatat 28–30 Okt.

## Rencana desain ulang website (31 Okt)
Referensi Bapak: firmagroup.com.au (rekaman layar di Drive "PBC conten": Screen_Recording_20261031_205723.mp4).
Ciri gayanya:
- Latar gelap polos (maroon), krem untuk bagian terang.
- Aksen 1 warna, teks tipis sans-serif.
- Logo kecil, menu "Menu ↓" layar penuh.
- Nama besar di bawah layar, foto proyek besar bertingkat.
- Daftar proyek: foto, nama, lokasi, label pil.
- Daftar layanan bergaris tipis, form "I am a ..." (radio).
- Footer: email, alamat, ikon sosial.
Langkah berikutnya: 2 mockup beranda PBC (warna PBC vs warna mirip Firma), Bapak pilih dulu, baru website diubah.

## PBC AI Marketing Automation (disetujui 1 Nov)
- Dokumen audit + laporan Phase 1: https://claude.ai/artifact/JBdgbjn8EqxnaondWETNSb
- PBC Marketing Hub (database + form lead + dashboard): https://claude.ai/artifact/38Ym5bP8rQoj5jsmF7w5QV, slug 11400e76-9262-4494-ad12-587794631572.
  - Koleksi: konten/K###, metrik, lead, laporan, config/main (next_kid).
  - Akses hanya admin.
- Link WA berkode: wa.me/6285745026574?text=Halo PBC, saya mau tanya soal proyek. (K0xx)
- Laporan mingguan: tugas terjadwal Jumat 08.47 WITA (trig_01WnoVVGtMcMrEEuAEfdQsnr).
- Keputusan Bapak:
  - Posting 1–6 Nov tetap otomatis.
  - Konten setelah 6 Nov WAJIB approval Bapak sebelum dijadwalkan.
  - Meta Ads pilot Rp50rb/hari x 14 hari (maks Rp700rb), diluncurkan hanya setelah persetujuan akhir.
  - Tidak ada biaya atau perubahan produksi tanpa approval.
- Status: Phase 1 selesai, menunggu tinjauan Bapak. JANGAN mulai Phase 2 sebelum disetujui.
- 1 Nov: Phase 1 tervalidasi.
  - Rancangan Phase 2 (X1 hook, X2 format, X3 CTA) + kandidat KOL (koleksi `kreator` C01–C19 di Hub) + rancangan Meta Ads ada di tab "Progres Phase 2" dokumen audit.
  - X2 berjalan alami 2–6 Nov (slide K014/K015 vs video K016–K018), dinilai 13 Nov.
  - Menunggu approval Bapak sebelum implementasi.
- 1 Nov (disetujui Bapak): link WA berkode aktif.
  - Snippet #13: pratamabuild.id/wa/{KODE} → wa.me + pesan berkode. Klik dicatat di wa-stats sebagai "wa-{kode}"; kode UJI* tidak dihitung.
  - Tombol WA di /links = /wa/BIO.
  - Caption 1–6 Nov memuat pratamabuild.id/wa/K0xx.
  - Konten baru wajib pakai format ini.
- Site Kit & Meta Ads: menunggu Bapak.
- KOL & iklan: DITUNDA, jangan kontak/bayar/luncurkan.
- 1 Nov: Meta Ads tersambung ke Metricool (akun act_726516765353083), dipakai hanya untuk membaca.
  - 3 boost lama tersimpan di koleksi Hub `iklan`.
  - Total Rp235.132, 98 klik link, 1 chat WA.
  - Pelajaran: boost dengan tujuan engagement/traffic hampir tidak menghasilkan chat, jadi pilot memakai tujuan Pesan WhatsApp.
- Site Kit: data terlihat di browser Bapak, tapi lewat REST tidak bisa (user tidak terautentikasi via app password). Menunggu pilihan Bapak: snippet baca-saja atau screenshot mingguan.

## PBC Marketing OS mandiri (disetujui 1 Nov: paket HEMAT, penjadwalan A, Fase 0–1)
- Rancangan: https://claude.ai/artifact/1nsASyrsYa3JjhTtCibDzg
- Repo privat asennor35-creator/pbc-os (GitHub Actions, tanpa AI). Bot Telegram @pbc_marketing_os_bot; secret TG_TOKEN diisi Bapak; chat ID di data/config.json.
- Fase 1 aktif 1 Nov: harian.yml 06.15 WITA → album IG pribadi + caption + agenda PBC (data/jadwal.json, perbarui tiap minggu). Uji 2 Nov berhasil.
- Dari sesi Claude: workflow dijalankan via `gh api -X POST repos/.../actions/workflows/X/dispatches`; log tidak bisa dibaca, pakai annotations check-run; secret tidak bisa diset (Bapak yang isi).
- Uji berdampingan 3 pagi (2–4 Nov) dengan tugas Claude 06.45; tugas Claude dimatikan hanya setelah approval.
- Fase 2 selesai 1 Nov (dashboard opsi B): Supabase proyek pbc-marketing-os (org terpisah, host aws-0-ap-northeast-1 pooler, user postgres.ultgnjakxppmoxwachce; password = secret SUPABASE_DB_PASSWORD). Skema `mkt`: konten, metrik, lead, laporan, iklan, kreator, traffic, config, log_perubahan + view v_performa_konten, v_lead_funnel. 67 dokumen Hub tersalin identik (Hub tidak diubah). Backup harian ke pbc-os/backup/db; pemulihan via workflow pulihkan.yml (simulasi dulu). Laporan pagi Telegram berisi agenda, klik WA, lead, konten terbaik. Lead diisi Bapak lewat Supabase Table Editor (skema mkt). Menunggu approval Fase 3.
- 1 Nov: arah diubah jadi PBC AI Marketing Agency 9 agen (rancangan https://claude.ai/artifact/Jnj516mWSgttuobU9LA5LV). Disetujui: paket mutu tinggi, batas AI Rp150rb/bln (peringatan 70/90%, tidak pernah tambah saldo), semua agen mode bayangan.
- Tahap 3A migrasi produksi selesai 1 Nov 10.37 (sql/002_data_3a.sql): 10 tabel baru (sumber_data, sosial_post, sosial_metrik_harian, akun_harian, seo_kueri, web_harian, web_performa, iklan_harian, validasi, biaya_ai) + view baca-saja + peran mkt_kolektor/mkt_agen (SET ROLE) + config anggaran_ai & mode_agen. Tabel Fase 2 identik (sidik). Rollback: workflow db-tahap3a aksi rollback + KEMBALIKAN. Backup penuh pg_dump di pbc-os/backup/db/sebelum-pasang-*. BERIKUTNYA (menunggu Bapak periksa laporan): integrasi Meta App lalu Google Cloud; tiap angka divalidasi vs aplikasi asli.
- 1 Nov sore: Meta App 'Marketing OS Data' (ID 1155802970208989, mode pengembangan, 6 izin baca). Token pengguna 60 hari (s.d. ~31 Des 2026) terenkripsi di pbc-os/data/rahasia/meta_user_token.enc (kunci = secret TG_TOKEN). Page PBC id 111016708575675 tidak muncul di me/accounts -> diakses langsung via ID. IG @pratamabuildconstuctions (98 pengikut). Konektor: workflow konektor-meta terjadwal 04.45 WITA (simpan + cek_meta: data janggal & masa token, Telegram hanya bila masalah); akses data token berlaku s.d. ~30 Jan 2027 (90 hari). Validasi produksi: 25 cocok, 11 beda wajar, 0 beda. Biaya iklan Rp235.132 cocok; tanggal biaya sebenarnya 10 Sep & 14 Okt.
- 1 Nov malam: Google Cloud proyek marketing-os-513411 (OAuth app 'PBC Marketing OS Data' In production, client pbc-os). Kredensial terenkripsi pbc-os/data/rahasia/google_oauth.enc (refresh_token GSC+GA4 akun asennor35, refresh_token_youtube, psi_key). Konektor Google terjadwal 04.55 WITA. GA4 properties/560576384 (20 pengguna/28h = Site Kit, cocok). GSC https://pratamabuild.id/ 64 klik/178 tayangan (3-30 Okt). PageSpeed beranda mobile 87 (LCP 3,2 dtk), desktop 88. YouTube: channel yang dipakai = 'Abraham norasen' (dikonfirmasi Bapak 1 Nov; 41,7 rb pelanggan, 6.593 tayangan & 575 menit tonton 28 hari).
- Tahap 3B (disetujui 1 Nov 21.10): migrasi 003 selesai 1 Nov 21.19 (agen_tugas, agen_hasil, usulan_aksi, pelajaran; usulan agen dipaksa status ditahan_mode_bayangan; uji rollback di DB terpisah identik). Agen di pbc-os/scripts/agen (fakta bersumber + pemeriksa angka & sebab-akibat, Gemini via secret GEMINI_API_KEY yang diisi Bapak sendiri — JANGAN minta kunci lewat chat; cadangan model lalu template). Jadwal: Data Analyst harian 05.05 WITA, semua agen Senin 05.15 WITA. Mode bayangan min. 2 minggu; evaluasi dijadwalkan 16 Nov 09.00. Jangan Tahap 4 sebelum Bapak setujui evaluasi.
  - 1 Nov 22.45: GEMINI_API_KEY aktif; uji 3 agen lolos (0 masalah). gemini-2.5-flash sudah 404 → cadangan gemini-3-flash-preview / 3.1-flash-lite. Ditambah fakta "standar:" (LCP 2,5 s, CLS 0,1, title ≤60, description 120–155), catatan model_gagal, perbaikan hitung panjang title. Kunci Gemini sempat terkirim di chat 2x → Bapak diminta mengganti (belum terkonfirmasi); ingatkan Bapak jangan tempel kunci di chat.
- Syarat Bapak: jangan sentuh ERP/DB produksi, Marketing OS terpisah dari ERP, backup sebelum perubahan, tanpa biaya/langganan, tanpa iklan/kreator, lapor & minta approval tiap fase.

- Tahap 4 (konten + persetujuan Telegram): spesifikasi revisi DISETUJUI BERSYARAT 1 Nov 23.21; PRODUKSI BELUM DISETUJUI. Kode di pbc-os (sql/004_*, supabase/functions/tg-persetujuan, scripts/kredensial_4.py, tests/uji_*_4.py, workflow uji-tahap4.yml = lingkungan uji Supabase lokal PG17+pooler+edge-runtime, tanpa produksi). Uji 1 Nov 23.56: 127 lulus/0 gagal (bukti/tahap4/uji-pg17-pooler-2026-11-01T2356.txt). Rahasia: Bapak buat & isi SENDIRI (MKT_KONTEN_DB_PASSWORD GitHub; MKT_TELEGRAM_DB_PASSWORD + TG_WEBHOOK_SECRET Supabase) — jangan kirim nilai lewat chat/Telegram/repo. Panduan: claude.ai/artifact/BJUiaQZkjaD68MJt6kAoXg. Berikutnya: Bapak buat bot uji + secret TG_TOKEN_UJI -> jalankan uji-tahap4 mode telegram_nyata -> laporan bukti akhir -> tunggu persetujuan produksi terpisah.
- 2 Nov 04.15: Bapak pilih CARA BARU (database menarik update Telegram via pg_cron+pg_net, token di Vault, tanpa fungsi web & tanpa rahasia manual). Kode pbc-os: sql/004_konten_4.sql (+rollback), scripts/pasang_tg_4.py (--token-env/--pemilik/--jadwalkan/--hentikan/--konten-sementara), tests/uji_cara_baru_4.py, workflow uji-tahap4.yml. Uji lingkungan terpisah 2x: 64/64 lulus + rollback identik (bukti/tahap4/uji-cara-baru-2026-11-02T0409/0415). Laporan: claude.ai/artifact/Xf2CB54cH9ss46ESfgfEUT. PRODUKSI menunggu persetujuan. Catatan: jadwal pg_cron milik mkt_telegram -> hentikan via pasang_tg_4.py --hentikan sebelum rollback. Bapak ingin terima jadi: minimalkan langkah manual, penjelasan langkah harus detail.
- 2 Nov 14.16: TAHAP 4 CARA BARU TERPASANG DI PRODUKSI (db-tahap4.yml). Bukti: pbc-os/bukti/tahap4/produksi-pasang-2026-11-02T1407.txt — salinan 64/64, objek lama 42 & 23 tabel identik, Hub 67 identik, hak akses lulus, token di Vault, jadwal pg_cron 30 dtk sebagai mkt_telegram, pesan UJI P-20261102-01 terkirim. Percobaan pertama 04.29 di-rollback otomatis karena tombol tidak ditekan dalam 20 menit (bukan galat teknis). Cek status: workflow cek-tahap4.yml (hanya baca). Rollback: db-tahap4.yml aksi=rollback konfirmasi=KEMBALIKAN. Bapak tidak mau diminta menekan tombol uji; tombol hanya untuk menyetujui konten asli. Berikutnya: Content Director + Brand Strategist + cek foto (foto/indeks.json).
- 2 Nov 15.10: Content Director + Brand Strategist + cek foto SELESAI DIBANGUN (pbc-os scripts/konten/{director,foto,brand,ai_konten}.py, data/foto_ambang.json, data/brand.json, workflow konten.yml Senin 05.30 WITA). Agen login mkt_konten (password sementara 1 jam, dicabut di akhir); jatah & biaya AI dicatat langkah pemilik. Tanpa perubahan DB (pakai fungsi 004). Uji terpisah uji-konten.yml (PG17 + salinan produksi): 33/33 lulus. Uji baca produksi (konten.yml uji=true): login OK, berhenti karena 0 foto terverifikasi.
  - Pustaka foto: PBC-media foto/asli/F001–F049 (dari Drive, diperkecil 2048 px) + foto/indeks.json (label usulan Claude, terverifikasi=false). F017 sudah tayang (acian TikTok). ±18 foto kamera Drive gagal diunduh konektor; file_*.png & screenshot tidak diimpor; 1 nota dikecualikan.
  - 2 Nov 15.18: Bapak menyatakan semua label benar -> 49 foto terverifikasi=true. Label "ragu" (F014/F025 ubin marmer, F034 papan, F039 lantai, F046 tahap) ikut disetujui apa adanya.
  - Logo terbaru belum ada di repo: paket berlogo otomatis ditahan (gaya Foto penuh tanpa logo tetap jalan).
- 2 Nov 15.56: Aturan Bapak: foto yang pernah tayang di mana pun (website, IG, FB, repo) TIDAK boleh dipakai lagi. Dibuat scripts/konten/sidik_luar.py (sidik 245 media website + 215 gambar IG/FB tiap jalan; bila satu sumber gagal dibaca, semua paket ditahan) + saring awal sebelum AI menyusun. Hasil: 29 dari 49 foto ternyata sudah tayang, 3 buram/gelap -> 17 foto layak. Uji CI 35/35.
  - Paket asli pertama terkirim ke Telegram Bapak: P-20261102-06 (lantai multipleks studio, F024+F037, jadwal 8 Nov 20.00) & P-20261102-07 (rangka kayu studio, F004/F016/F031/F033, 9 Nov 20.00). Menunggu tombol Bapak. P-20261102-01..05 = uji/ditahan (tidak dikirim).
- 2 Nov malam: KONTEN EDUKASI HARIAN disetujui & dibangun. Gaya A1 (latar putih, biru logo #0B1F44 + emas #F4B61E, gambar potongan teknis; contoh claude.ai/artifact/TF3HxA75rod6Pk58Cruhjz). 8 pola hook (semua disetujui Bapak): 1 pengen-tapi-takut, 2 berapa biayanya (tanpa angka harga), 3 sebelum kamu..., 4 dari...jadi..., 5 kesalahan yang bikin rugi, 6 bisa nggak sih..., 7 yang jarang dijelaskan tukang, 8 untuk kamu yang.... Alur wajib hook->masalah->penyebab->solusi->ajakan WA. Standar dipakai tapi tidak disebut. Kode: pbc-os scripts/konten/{edukasi,render}.py, bank 30 topik data/topik_edukasi.json, jam 12.00 WITA tiap hari; slide disimpan pbc-os bukti/konten/slides/<kode>v1/. Uji CI 43/43.
  - Terkirim ke Telegram 2 Nov (versi tampilan pertama): P-20261102-08,-09,-13 dan -15..-19,-21 (3–9 Nov 12.00). Tgl 3 & 4 Nov dapat 2 pilihan (bug zona waktu, sudah diperbaiki). Tampilan slide diperbesar setelahnya. Setelah Bapak Setuju: Claude pasang ke Metricool (unggah slide).
- 2 Nov 21.45: PENJADWAL OTOMATIS aktif. Alur: tombol Setuju Telegram -> workflow ekspor-siap.yml (07.15 & 16.15 WITA, baca saja) tulis pbc-os data/siap_jadwal.json -> tugas terjadwal Claude "Penjadwal konten PBC ke Metricool" (trig_01LoASUmSgwQuG7jx5fR873k, 07.37 & 16.37 WITA, mode otomatis) ikuti pbc-os docs/PENJADWAL.md: media ke PBC-media ready/<kode>v1 (slide + reel.mp4 9:16), pasang IG Reel (musik audioConfiguration), FB foto + TikTok foto (autoAddMusic), GMB publikasi; catat data/terjadwal_metricool.json; kabar Telegram via workflow kabar-tg.yml. Edukasi 12.00 WITA (11.00 WIB), foto proyek 20.00 WITA.
  - Sudah dipasang manual: P-20261102-08 (3 Nov 12.00 WITA, IG Reel+FB+TikTok+GMB). 7 paket disetujui lain (09,18,13,06,07,15,16) dipasang tugas besok 07.37. Link /wa/P2026110208 terbukti mengarah ke WA (workflow cek-link.yml).
  - Catatan: FB foto tidak bisa diberi musik lewat API (hanya IG Reel & TikTok).
- 2 Nov 21.54: TAHAP 5 DISETUJUI Bapak (pilihan A). Isi: (1) Pengelola calon klien — klik /wa/{kode} tercatat otomatis; Bapak catat lead lewat Telegram satu pesan, mis. `lead Pak Made, studio musik, Tabanan, kode P2026110208`; status baru->survei->RAB->deal/batal; pengingat follow-up; laporan Senin konten->lead->deal. (2) Analis iklan — baca saja data Meta Ads, usulan konten/sasaran/anggaran, TIDAK pasang iklan/biaya tanpa persetujuan. (3) Riset pesaing — akun/website publik kontraktor Bali, laporan bulanan. (4) Direktur Marketing — rencana mingguan & arahan topik edukasi. Biaya Rp0 (batas AI Rp150rb/bln tetap). Tabel baru di DB marketing: backup + uji salinan dulu; ERP/website/tombol Telegram lama tidak diubah. Pesan lead lewat bot yang sama (perlu perluasan tg_siklus/tabel lead -> uji terpisah, laporan, lalu persetujuan pasang produksi). Dikerjakan di OBROLAN BARU.
- 2 Nov 22.30: TAHAP 5 DIBANGUN & LULUS UJI TERPISAH (49/49, bukti pbc-os bukti/tahap5/uji-2026-11-02T2220.txt). 
  - Kode di cabang pbc-os `tahap5` (belum digabung ke main): sql/005_penjualan_5.sql (+rollback), scripts/pasang_5.py, tests/uji_tahap5.py, workflow uji-tahap5.yml / db-tahap5.yml (pasang: aksi=pasang konfirmasi=PASANG; gabungkan cabang tahap5 ke main dulu).
  - Calon klien: pesan Telegram `lead Nama, kebutuhan, lokasi, kode P…` -> L#; `L1 survei / rab 85jt / deal 120jt / batal …`, `lead`, `L1`, `bantuan`; pengingat 08.30 WITA. Diproses mkt.lead_siklus (pg_cron 30 dtk, mkt_telegram) dari tg_inbox yang sudah ditandai tg_siklus; tg_siklus/tombol tidak diubah. Data ke mkt.lead + lead_lacak/lead_riwayat.
  - Satu-satunya perubahan objek lama: constraint agen_tugas diperluas (iklan, pesaing, direktur, pengelola_lead). Rollback identik teruji; rollback setelah dipakai: data lead tetap.
  - Agen baru (mode bayangan): pengelola_lead (laporan Senin konten->klik->lead->deal, tanpa nama), iklan (baca saja, rancangan dicek <= pilot 50rb/hari x14), pesaing (Senin pertama tiap bulan; pesaing.yml sudah di main, data/pesaing.json 9 pesaing), direktur (arahan topik; data/arahan_direktur.json aktif=false).
  - Riset pesaing uji 2 Nov: hanya PBC yang menyebut studio musik/peredam/epoxy di website; PageSpeed mobile PBC 80 (Dehome 100, Bali Construction 88); IG Haven 12.375, Mahaka 4.775, PBC 98.
  - Catatan: laporan pagi masih menulis "Isi lead: Supabase Table Editor" (belum diubah, menunggu izin Bapak).
- 2 Nov 22.50: TAHAP 5 TERPASANG DI PRODUKSI (disetujui Bapak 22.46; cabang tahap5 digabung ke main). Bukti pbc-os bukti/tahap5/produksi-pasang-2026-11-02T2247.txt: uji salinan produksi 45/45, isi semua tabel lama identik (hanya constraint agen_tugas diperluas), Hub 67 identik, hak akses lulus, jadwal mkt-lead-siklus jalan (3 sukses/0 gagal), panduan terkirim ke Telegram Bapak. Backup: backup/db/sebelum-5-pasang-2026-11-02T2247. Rollback: db-tahap5.yml aksi=rollback konfirmasi=KEMBALIKAN. Agen iklan/pesaing/direktur jalan pertama Senin 9 Nov 05.15 (pesaing Senin pertama Desember). Baris petunjuk lead di laporan pagi diganti ke Telegram (disetujui 2 Nov 23.11).
- 2 Nov 23.20: APLIKASI PBC Marketing OS (tampilan HP, dipasang dari Chrome ke layar utama, login khusus Bapak, data dari database Marketing OS). 3 contoh tampilan: https://claude.ai/artifact/VXjdWBVFj6EoDGe7pxXZ9W (A Terang Bersih, B Navy Premium, C Fokus Penjualan). Menunggu pilihan Bapak sebelum dibangun.
- 2 Nov 23.25: Bapak memilih tampilan A "Terang Bersih" (latar putih + biru PBC, isi A: Perlu tindakan, 4 angka, calon klien, konten terbaik; menu Ringkasan/Klien/Konten/Iklan/Agen). Pilihan latar lain (D krem, E gambar kerja, F arang) tidak dipakai. Berikutnya: bangun aplikasinya (obrolan baru).
- 2 Nov 23.50: APLIKASI HP PBC Marketing OS (tampilan A) TERPASANG: https://asennor35-creator.github.io/PBC-media/ (repo PBC-media cabang gh-pages: index.html, sw.js, manifest, ikon, data.json terenkripsi).
  - Menu Ringkasan/Klien/Konten/Iklan/Agen; data dari pbc-os workflow aplikasi.yml (tiap jam 06.05–22.05 WITA, baca saja, scripts/aplikasi/ekspor.py). Paket judul "UJI" disembunyikan.
  - Login tanpa sandi: HP membuat kunci X25519 sendiri -> tombol "Sambungkan" kirim `/start app_<kunci>` ke bot -> hanya pemilik (tg_pengguna) diterima -> daftar di pbc-os data/aplikasi_perangkat.json (maks 5). `/start appreset` = putus semua HP.
  - Terbit otomatis tiap jam BUTUH secret pbc-os APLIKASI_TOKEN (token GitHub hanya PBC-media, Contents baca-tulis) — menunggu Bapak. Tanpa itu data hanya tersimpan di pbc-os aplikasi/data.json; Claude bisa salin manual ke gh-pages.
  - Temuan: klik WA website ikut menghitung cek link sistem (P2026110206..21 masing2 1 klik pada 2 Nov) & kemungkinan pratinjau link (K013/K014 12x). Klik WA aplikasi = wa-*, tombol melayang, lp-whatsapp, layanan-*; link lain (lp-pbc/lp-sistem/lp-media) tidak dihitung.
- 3 Nov 00.55: KEPUTUSAN BAPAK — TIDAK ADA KODE LINK di caption/deskripsi/slide (pratamabuild.id/wa/KODE dilarang; "sebut kode K0xx" juga). Pakai "WhatsApp 0857-4502-6574 | pratamabuild.id". Aturan lama "konten baru wajib pakai /wa/K0xx" DIBATALKAN. Sudah dibersihkan: 13 posting Metricool 3–6 Nov (musik tetap), 13 slide CTA (pbc-os bukti/konten/slides + PBC-media ready), director/brand/render/ekspor-siap/PENJADWAL. Sumber klik ke depan dikenali website per platform (perlu akses WP lagi; .wpk belum ada).
- 3 Nov: aplikasi HP tidak bisa diinstal di Chrome Bapak ("Tidak dapat membuka aplikasi") dari github.io; PBC Sistem bisa karena domain sendiri. Rencana: CNAME `marketing` -> asennor35-creator.github.io di DNS Hostinger (Bapak yang tambah), lalu file CNAME di gh-pages PBC-media + sambung ulang HP. Alternatif sementara: hp.html (tanpa manifest).
## SEO (5 Nov)
- Website terjangkau lagi dari sesi (wp.sh + .wpk di scratchpad). Rank Math aktif; meta diubah lewat POST rankmath/v1/updateMeta.
- Dikerjakan: judul+deskripsi 7 halaman (our-work, hasil-kerja-kami, how-we-work, cara-kerja-kami, legal); snippet 6 = hreflang+skema untuk semua pasangan ID/EN (lantai, interior, hasil kerja, cara kerja), alamat Kediri Tabanan, area Bali+Indonesia, pendiri Abraham Norasen; alt foto video di Our Work/Hasil Kerja; 24 URL dikirim IndexNow (Bing dll). Backup: backup/2026-11-05/.
- Rank Math Analytics belum tersambung ke Google (data 0). Google site verification ada (Site Kit).
- Belum: kirim sitemap_index.xml di Search Console (Bapak), halaman bangun rumah/villa EN+ID (butuh foto proyek asli), ulasan Google klien, artikel kata kunci.
- Search Console (screenshot 5 Nov, data 23 Okt): 7 terindeks, 19 tidak; 3 bulan 91 klik, 533 tayang, posisi 8,6. Kueri luar: "bali construction contractor" 24, "general contractor bali" 6 → judul beranda EN diganti "Bali Construction Contractor & Builder…". Belum terindeks: studio-musik-bali, home-renovation-bali, cafe-renovation-bali, about, renovasi-kafe-bali → Bapak diminta "Minta pengindeksan". /hello-world/* dialihkan ke beranda, skrip emoji dimatikan (snippet 6).
- Profil Google PBC asli: "PBC – Pratama Build & Construction", link https://maps.app.goo.gl/FWYRNtuxHWaEf6fs6 (CID 0x3167809f5a69400a). "PT. PRATAMA BUILDING CONTRAKTOR" BUKAN milik PBC. Teks WA minta ulasan sudah dibuat (5 Nov).

## Metricool kuota habis (10 Nov)
- Paket gratis Metricool = 20 posting terjadwal/bulan; habis 5 Nov → semua posting 5–10 Nov ERROR "account limit". Penyebab: 1 konten dipecah 2–3 posting (IG, FB+TikTok, GMB).
- Disetujui Bapak: penjadwal Metricool (trig_01LoASUmSgwQuG7jx5fR873k) DIMATIKAN s.d. 1 Des; Bapak posting manual.
- Paket harian dikirim ke Telegram Bapak 09.15 WITA oleh workflow pbc-os `kirim-paket-tg.yml` dari `data/antrean_tg.json` (10–16 Nov terisi; 10 Nov sudah terkirim). Tambah paket = tambah entri antrean.
- 1 Des: pengingat terjadwal untuk ubah PENJADWAL jadi 1 paket = 1 posting semua kanal, lalu aktifkan lagi.

## Panel Akustik di website (15 Nov, disetujui Bapak)
- Konsep B: website = etalase (contoh ruangan + "model bisa diganti" + WhatsApp); ganti model & hitung ulang gema dikerjakan Bapak lewat aplikasi akustik saat chat/survei.
- Halaman tayang: induk /acoustic-panels-bali/ (801) ↔ /panel-akustik-bali/ (800); kafe /cafe-acoustic-panels-bali/ (803) ↔ /peredam-suara-kafe-bali/ (802). Pasangan bahasa + skema di snippet 6; menu HP snippet 9 + menu desktop navigation 34; tautan dari beranda (415/344), studio (439/438), renovasi kafe (474/473). Purge flag snippet 8 = '75'. Backup: backup/2026-11-15/.
- Gambar: render katalog Bapak (PBC-Katalog-Akustik-Ruangan v4.4; hal 06 podcast & 20 kafe render baru), media 785–799.
- Kafe dihitung ulang di aplikasi: 8×10×3,5 m, lantai beton, 25 baffle + 6 batu organik → 1,86 → 0,66 dtk (10/10 lulus).
- Berikutnya: render villa (prompt sudah diberikan), halaman podcast (render baru ada, LED merah opsional diganti), ruangan lain, halaman Model & Warna. Kotak ruangan tanpa halaman → WhatsApp sementara.
- 15 Nov malam: halaman villa tayang /villa-acoustic-panels-bali/ (815) ↔ /panel-akustik-villa-bali/ (814); kartu Villa ditambah di halaman induk. Model 3D villa dari aplikasi (theater, 6×7×4 m, beton, kaca kiri, ribbed+curve+cloud, paket Standar): 3,04 → 0,44 dtk, 12/14 lulus (saran tirai). Render Bapak: media 811–813. Purge flag snippet 8 = '76'.
- 15 Nov: halaman podcast tayang /podcast-room-acoustic-panels-bali/ (824) ↔ /panel-akustik-podcast-bali/ (823), render baru (LED merah dipakai apa adanya), media 818–822; kartu Podcast di induk kini ke halaman ini. Purge flag '77'.
- 15 Nov: agen SEO (pbc-os agen.yml, mode uji) dijalankan; temuan: LCP HP 3,75 dtk (target 2,5), meta terlalu panjang. 24 halaman judul ≤60 & deskripsi 120–155 sudah dirapikan lewat Rank Math (purge '78'). Data GSC 28 hari: 86 klik, 280 tayangan; kueri non-merek masih sangat sedikit (kontraktor bali posisi 24, contractor in bali 84). Belum: kecepatan HP (LiteSpeed WebP/lazy load, langkah di pbc-os docs/SEO-PERBAIKAN.md).
- 16 Nov 09.10: EVALUASI 3B selesai (laporan claude.ai/artifact/8uuc8b2rYnftinNkKvZfXa; data pbc-os/bukti/evaluasi-3b/2026-11-16T0902, workflow evaluasi-3b.yml baca saja). Data Analyst 18/18 lolos tapi tak menangkap IG berhenti posting sejak 5 Nov & klik WA 24→1; Social Growth angka cocok data asli, usulan jam 20.00 didukung lemah; SEO baik (judul/deskripsi sudah diterapkan 15 Nov) tapi draf 15 Nov salah bahasa untuk halaman Inggris. Biaya AI Rp0. 5 usulan perbaikan menunggu persetujuan Bapak.
- 16 Nov 18.15: 5 PERBAIKAN 3B disetujui untuk dibangun & diuji; SELESAI di cabang pbc-os `perbaikan-3b` (BELUM dipakai produksi, main tidak berubah). scripts/agen/jaga.py (alarm posting >48 jam / klik WA & tayangan anjlok >50% / konektor gagal; penilai hipotesis pelajaran; cek sampel jam >=5 & usulan berulang; cek bahasa meta & klaim berlebihan), lang halaman di fakta._meta_halaman. Uji DB terpisah 26/26 (bukti/perbaikan-3b/uji-2026-11-16.txt). Menunggu "pakai perbaikan" dari Bapak -> gabung ke main.
- 16 Nov 18.45: perbaikan 3B DIGABUNG ke main pbc-os (dipakai mulai jadwal berikut). Uji baca produksi: alarm muncul — IG belum posting 11 hari, klik WA 3 vs 32, tayangan IG 28 vs 635 (7 hari vs 7 hari sebelumnya).

## Lantai Rubber di website (20 Nov, tampilan C "Pemandu Pilihan" disetujui Bapak)
- Tayang: /rubber-flooring-bali/ (846, EN) ↔ /lantai-rubber-bali/ (847, ID), template no-title, gaya .pbk. 17 produk, tanpa harga, tanpa nama supplier. 4 tab ruangan (CSS radio) + "Full specification" (<details>), semua WA ke 6285745026574.
- Media 827–845 (19 WebP ilustrasi pbc-flooring-*, alt dari HTML). Rank Math judul/deskripsi diisi; IndexNow terkirim 2 URL.
- Snippet 6: pasangan 847=>846 + skema Service; snippet 9 (menu HP): kotak "Rubber Flooring"/"Lantai Rubber" sesudah Lantai (foto pbc-studi-kasus-studio-05.jpg); navigation 34: "Rubber Flooring" sesudah Acoustic Panels; tautan di kartu "Rubber mats" halaman 652/651. Purge flag snippet 8 = '79'.
- Backup sebelum ubah: backup/2026-11-20/ (snippet 6/8/9, nav34, page651/652).
- 20 Nov sore (disetujui): menu "Products/Produk" — desktop nav34 jadi submenu Products (Acoustic Panels, Rubber Flooring) + snippet 14 (gaya dropdown: gambar produk m-hex & flooring-speck, keterangan; + terjemah menu desktop di semua halaman ID dari pbc_lang_pairs, termasuk 800/802/814/823/847 yang dulu masih Inggris). Menu HP snippet 9: Layanan 5 kotak (Panel Akustik & Rubber dipindah), bagian baru Produk 2 kotak gambar produk. Purge flag '83'.
- 20 Nov: angka proyek selesai beranda 5 → 6 (415 & 344). Catatan: label ID masih "Proyek delivered" (belum diubah, menunggu Bapak).
- 20 Nov malam: halaman Wall Panel tayang — /acoustic-wall-panels-bali/ (857) ↔ /wall-panel-akustik-bali/ (858). 6 model mudah diproduksi dari katalog v4.4 (kain kotak, kain lebar, heksagon, bulat, kisi kayu, bergambar); model rumit (wave, arch, fluted, kayu berlubang, tufted, strip miring, piramida) sengaja tidak ditampilkan → "minta katalog lengkap via WA". Tanpa harga. Media baru 854–856 (m-wide/round/printed); kain/hex/slat pakai media lama 788–790. Rank Math + IndexNow + snippet 6 (pasangan & skema). Menu: Products → Acoustic Panels / Wall Panels / Rubber Flooring (nav34, snippet 14, snippet 9 Produk 3 kolom). Hub 800/801 diberi tautan ke halaman ini. Purge '85'. Backup: backup/2026-11-20/wallpanel/ (+ generator gen-wallpanel.py).

## 22 Nov
- Foto Drive 20 Nov (renovasi rumah, 8–19 Nov, semua tahap proses) → F050–F056 di foto/indeks.json; carousel ready/R-20261122-renov masuk antrean Telegram 22 Nov 12.00; website: media 862–868 ditambahkan ke galeri .sgrid halaman 470 (EN) & 469 (ID), kini 20 foto. Video VID_20261114 (62 MB, mentah) belum diproses. Purge '86'. Backup backup/2026-11-22/.
- Usulan Nusa Penida (render & gambar kerja kafe Dionne) untuk website: tunggu izin klien + file dari Bapak.
- 22 Nov siang: bagian "Design & Construction Drawings / Desain & Gambar Kerja" (id=desain) — Kafe Nusa Penida — dipasang di Our Work (739) & Hasil Kerja (741) sebelum studi kasus: 6 render (tanpa render parkir mobil/motor, strip keterangan dipotong) + 3 gambar kerja (denah tata letak, tampak depan, potongan struktur; kotak judul/nama klien dipotong). Media 871–879 (webp). Blok tautan + 1 render di 474/473 (sebelum FAQ) & 654/653 (sebelum pertanyaan umum). Galeri layar penuh memakai snippet 10 yang sudah ada. Purge '88'. Backup backup/2026-11-22/np/.
- Ulasan Google PBC: 9 ulasan, rating 5,0 (dikonfirmasi Bapak 22 Nov). Catatan lama "ulasan 0" sudah usang — bagian ulasan di Our Work benar, jangan diubah.

## 26 Nov — Seri panel (disetujui Bapak)
- Standar PBC: Seri Standar = rockwool 2,5 cm + rongga 5 cm (klip triplek); Seri Studio = rockwool 5 cm 60 kg/m³; Bass trap = 10 cm (2×5 cm). Data serap bahan (uji lab ISO 354): 2,5 cm .11/.28/.68/.90/.93 NRC 0,70; 5 cm .11/.60/.96/.94/.92 NRC 0,85; 10 cm .35/.95/.98/.92/.90 NRC 0,95 (sumber acoustic.ua tabel, Bob Golds OC703). Rongga 5 cm: hitungan model fisika ≈ 2× serapan 250–500 Hz (bukan data lab).
- Website Wall Panel 857/858: bagian "Pilih seri" + tabel; angka lama (12 cm, 100 mm, NRC 0,90–1,00) dihapus; kisi kayu tetap 5 cm. Backup backup/2026-11-26/. Purge '89'.
- Toko pbc-acoustic: pilihan seri di panel kain (kategori PA-P01/P03, rockwool 25 mm); Studio = "Tanya harga" via WA sampai harga diisi; tebal Studio ± 7 cm.
- Aplikasi akustik (pbc-sistem): pilihan Seri; kurva serap ASTD/ASTU dipakai untuk model fab*.
- Katalog PDF v4.4 masih memuat angka lama; sumbernya tidak ada di sesi ini → minta Bapak kirim PDF v4.4 untuk dikoreksi.

## 29 Nov — Aplikasi akustik: baca gambar denah (diminta Bapak)
- sistem.pratamabuild.id/akustik/ kotak "Baca dari gambar denah": unggah foto sketsa tangan / PDF → AI (kunci Gemini yang sama dgn foto nota, diambil lewat login PBC Sistem) mengisi lebar, panjang, tinggi, jendela & pintu. Bapak pilih sisi gambar = dinding DEPAN, cek denah kecil, ketuk "Pakai data ini". Tanpa login: gambar tetap jadi acuan.
- Diuji dengan tanggapan AI tiruan (alur, PDF, putar sisi depan). Belum diuji dengan sketsa asli Bapak + AI sungguhan.
- Tata letak panel rapi/simetris: DIPASANG 29 Nov (disetujui). Otomatis podcast/mixing = panel kotak (podcast contoh: gema 0,25 dtk, target tercapai).

- 29 Nov: halaman Busa Akustik tayang — /acoustic-foam-bali/ (897) ↔ /busa-akustik-bali/ (898). 6 profil dari katalog Bapak (piramida, baji, egg-crate, blok, rata, gelombang), 100×100 cm, 5 cm, hitam (dikonfirmasi Bapak 29 Nov), tanpa harga, catatan "bukan kedap suara", tautan ke PBC Shop per model. Media 891–896. Rank Math judul/deskripsi/kata kunci (acoustic foam Bali, acoustic treatment Bali / busa akustik, busa peredam suara). Snippet 6 pasangan 898=>897 + skema Service; menu desktop nav34 + snippet 14 (gambar & terjemah) + snippet 9 (menu HP): "Acoustic Foam/Busa Akustik" sesudah Wall Panel. Tautan dari Wall Panel 857/858. Purge '90'. IndexNow diblok proxy sesi. Backup backup/2026-11-29/. PBC Shop: kategori PA-P07 Busa Akustik (AF01–AF06) + SEO semua halaman produk + sitemap.
- 29 Nov (lanjutan): PBC Shop hapus 11 produk (WP04,06,09,10,11,15,16,17,18,20, BT03; ac_products is_active=false) — juga dihapus dari Ukur Gema (PM bulat/wave/ribbed/fluted/perf/strips/art/batu/skyline, TM membran; sw v59) dan website Wall Panel 857/858 (sisa 4 model) + hub 800/801 ("11 model panel, 3 bass trap"). Spesifikasi produksi Bapak: multiplex 15 mm + rockwool 2,5 cm, tebal ± 4 cm, klip kayu multiplex 1,5 cm (jarak dinding ± 2 cm, TANPA rongga) — teks "rongga 5 cm" dihapus di Shop & website. Harga baru (ac_product_prices, catatan modal Bapak): panel datar kelipatan 60×120 = Rp650rb (WP01/02), per keping: heksagon 34 cm 110rb, segitiga 90rb, kotak 3D 29×29 110rb (7 cm ×1,364), piramida 1 buah 165rb (set 4/16), bilah miring 210rb, arch 1,45jt, headboard 1,95jt, gobo 2,7jt, bass trap T & W per modul 40×40×120 = 1,15jt. Belum: BT02 (modul 60×60×54, harga lama 880rb), WP05 kisi kayu (harga lama 1,02jt, butuh harga bilah kayu & felt), busa (tanpa harga). Halaman contoh villa 814/815 (kain beralur+difuser) & kafe 802/803 (batu organik) masih memakai model yang dihapus — menunggu keputusan render ulang.
- 29 Nov siang: Drive PBC conten (6 file baru, proyek renovasi rumah yang sama dgn F050–F056): 4 foto 'selesai' → media 910–913 pbc-renovasi-f057..f060 (WB+kontras, screenshot dipotong, bor dipotong), dipasang di galeri .sgrid 470/469 setelah f056. Tidak dipakai: foto tukang berdiri tanpa alas kaki di ambang jendela (kesan K3 buruk), video rekaman layar spreadsheet kosong (bukan konten). Purge '92'.
- 29 Nov: KREDIT NETLIFY HABIS (paket gratis 300 kredit, 15/deploy; periode 22 Nov–21 Des). PBC Shop tayang = versi 29 Nov 11.29; perubahan sesudahnya (hapus bt01-d/bt02-d, potong bt02-r) tertahan. Keputusan Bapak: TIDAK upgrade, tunggu 22 Des. Tugas terjadwal trig_01BZHyP2S64agitEF1LGqXoi (22 Des 10.17 WITA) memicu deploy & cek. ATURAN: jangan push ke pbc-acoustic main sebelum 22 Des kecuali perlu; setelahnya kumpulkan perubahan, maks ± 15 deploy/bulan. Perubahan produk sementara diterapkan ke katalog PDF.

- 29 Nov 2026 malam: data serap bunyi (tabel NRC/ISO 354, angka referensi Acoustimac) DIHAPUS dari website 857/858 (tayang) dan PBC Shop (commit 7d022f3, tayang 22 Des). Keputusan Bapak: jangan pakai data referensi lagi.

## 30 Nov 2026 — Rencana marketplace (Shopee & TikTok Shop)
- Tahap 1: Heksagon 34 cm Rp135rb/kpg (3/6/12), Segitiga 36 cm Rp100rb/kpg (3/8/16), Kotak 3D 29×29 Rp115rb (4 cm) / Rp150rb (7 cm) (3/9/18). Harga per keping, min. 3. Tahap 2: piramida, bilah miring, busa. Panel datar & bass trap: khusus Bali + pasang.
- Harga pesaing (Tokopedia, Nov 2026): heksagon 30 cm Rp189.750; heksagon 50 cm Rp240rb; kotak 30×30 rockwool Rp100,5–115rb (DecorShop, 60+ terjual).
- Foto: pakai render PBC Shop (Bapak tidak mau render baru) + mockup A/B/C (/home/claude/mp, tanpa "Dibuat tangan di Bali") + 8 foto warna heksagon (Terakota, Peach, Navy, Sage, Krem, Abu tua, Merah bata, Putih tulang).
- Produksi 3 hari → warna stok siap kirim, warna lain Pre-Order.
- Kain dipilih: kain sofa polyester polos tekstur linen (Ateja/sejenis), lolos tes tiup. Tidak boleh link/WA di deskripsi marketplace.
- Belum: cara pasang & isi paket; katalog warna dari toko kain; foto keterangan produk di PBC Shop masih memuat NRC ±0,6 & multiplex 18 mm (perlu diganti).
- 30 Nov 2026: daftar marketplace final Tahap 1 = Heksagon 135rb (modal ±69rb), Segitiga 100rb (±56rb), Mozaik tipis 4 cm 115rb (±65rb, 1 lapis rockwool), Mozaik tebal 7 cm 150rb (±82rb, 2 lapis rockwool). Piramida DITUNDA (belum pernah dibuat, modal ±121rb, di pasar umumnya diffuser/busa). Paket: klip multipleks + 2 sekrup & fischer per panel + panduan pasang (/home/claude/panduan). Bahan ditulis "kain polyester tembus udara".
- 30 Nov 2026: Toko Shopee "PBC ACOUSTIC WALLPANEL" (ID norasen14). Banner toko dipilih: model 4 MARUN, kata "Rekamanmu bergema? Bukan mic-nya yang salah." + GRATIS hitung + CHAT SEKARANG, foto kiriman Bapak (studio podcast, mozaik, segitiga). File /home/claude/mp/Banner_4_Marun.jpg. Bapak suka gaya promo + kata psikologis; tidak suka kartu foto miring & oranye. Kategori produk heksagon sempat salah (Furniture & Pelindung bayi) -> ganti ke Perlengkapan Rumah > Dekorasi. Shopee menolak karakter ✔ di deskripsi.
- 30 Nov 2026: Tender BWork Uluwatu (Daewoong) — Bu Lisa (WA +62 821-4372-…) konfirmasi lewat chat: vendor NON-PKP BOLEH ikut (harga tanpa PPN). Email ke Gilang belum dibalas. Pertanyaan PT/CV dikirim ke Lisa; jawaban belum dicatat.
- 30 Nov malam: PBC ACOUSTIC (merek produk baru). Logo final "Dari Sunyi Jadi Suara" (garis datar dari titik kuning lalu bergelombang + PBC/ACOUSTIC) — Drive Aset PBC: Logo_PBC_Acoustic_DariNol_* (warna/HP, JPG DJKI) + Transparan_Warna/Putih/Hitam. Logo B (gelombang dari logo B) ditinggalkan, file masih di Drive. Katalog EN 8 hlm "PBC_Acoustic_Catalogue_EN (draft 30 Nov 2026).pdf" di Aset PBC (PET 46 warna PET-AC-01..46, ukir & seri tekstur kain, panel kain 96 kg/m³, wall padding; tanpa NRC/harga/logo Acoufortex; foto partner berlabel Installation example). Generator /home/claude/pet/kat2/build.py.
- 30 Nov: halaman website DRAF (belum tayang) "PET Acoustic Panels Bali" id 925, slug pet-acoustic-panels-bali, media 920–924. Belum: versi ID, menu/snippet 6/9/14, Rank Math, persetujuan Bapak. Strategi disetujui: halaman web + Google Business + posting rutin; katalog PDF dikirim via WA (bukan unduh bebas); klien lama & desainer interior/arsitek Bali; target 60 hari 1–2 proyek PET.
- 30 Nov: Merek — cek PDKI: "PBC Acoustic" kosong; kelas 17 & 37 tanpa PBC; kelas 35 ada "PBC Pipit Beauty Care" (risiko) → daftar kelas 17 (PBC Acoustic) + 37 (Pratama Build & Construction), Rp500rb/kelas UMK, tunggu NIB. OSS: akun atas NIK/email/HP Bapak berisi data usaha teman (Rahmat Agung, NIB perorangan) → Bapak telepon 1500 765 / DPMPTSP Tabanan; draf surat kuasa ada (/home/claude/merek/Draf_Surat_Kuasa_OSS.pdf).

## 1 Des 2026 — Konten Desember & agen
- Katalog siap kirim: Drive "Katalog PBC – Siap Kirim ke Klien" (1tZvpRI7BnrmryJoIZ4CeUUias9rXF8Ds), 5 file (no.5 Gym Rubber Flooring 1IaiWBf-F1vWznQLw91mRsM0qL9CrgXX7).
- Keputusan Bapak: Desember 16 posting (1 posting = IG+FB+TikTok+YouTube sekaligus) + Google Business 1x/minggu (4) = 20 kuota. Foto yang baru tayang di WEBSITE boleh dipakai medsos (IG/FB tetap tidak boleh dobel).
- Rencana 16 posting (19.00 WITA): 2 renovasi proses, 4 jendela UPVC, 6 PBC Acoustic, 8 wall panel seri, 10 edu peredam vs kedap, 12 rubber gym, 14 renovasi hasil, 16 bass trap, 18 PET (pesan dulu), 20 edu jendela, 22 busa, 24 Natal, 26 bantalan dinding, 28 kedap suara studio, 30 rangkuman 2026, 31 Tahun Baru.
- Draf minggu 1 dibuat: ready/D-20261202-renovasi, D-20261204-jendela-upvc, D-20261206-pbc-acoustic, D-20261208-wall-panel (+ reel.mp4 bermusik), caption ready/D-desember-minggu1-caption.json. MENUNGGU persetujuan Bapak sebelum dijadwalkan.
- Foto baru F061 (pasang daun jendela UPVC) & F062 (kamar selesai). Tidak dipakai: tukang merokok, tukang tanpa alas kaki.
- Perbaikan agen: Content Director gagal 23 & 30 Nov (KeyError metrik F050–F056; lalu AI timeout) -> diperbaiki. PENJADWAL.md: 1 paket = 1 posting, reel bermusik (musik/ bebas hak cipta), GMB 1x/minggu. Penjadwal Metricool (trig_01LoASUmSgwQuG7jx5fR873k) AKTIF lagi; pengingat trig_01VjtJgjGdq7E7DPf1FNusPn dimatikan (sudah dikerjakan).
- Laporan mingguan 27 Nov gagal karena kuota Claude habis.
- 1 Des 01.21: SELURUH Desember TERJADWAL di Metricool (20/20 kuota): medsos 2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,31 Des 19.00 WITA (IG Reel+FB Reel+TikTok+YouTube Short, 1 posting/konten), GMB 7,14,21,28 Des 10.00 WITA. uuid di pbc-os data/terjadwal_metricool.json. Kuota habis -> paket Telegram baru baru bisa Januari.
- Bapak mengonfirmasi foto studio & rangkuman (F038,F013,F008,F036,F040,F028,F007,F025,F034,F048,F020) SUDAH pernah tayang -> dicatat di foto/terpakai.json. 28 Des diganti "model wall panel", 30 Des "5 katalog PBC".
- 1 Des 04.10: halaman PET TAYANG — /pet-acoustic-panels-bali/ (925) ↔ /panel-akustik-pet-bali/ (928, baru). SEO diperkuat: "Bali" 19x, nama daerah, FAQ 5 tanya-jawab + skema FAQPage, Rank Math judul/deskripsi/5 kata kunci per halaman, alt berkata kunci, tautan ke wall panel/busa/hub. Snippet 6 (pasangan 928=>925 + skema Service), snippet 9 (menu HP), snippet 14 + navigation 34 (menu desktop "PET Panels/Panel PET"). Purge flag snippet 8 = '94'. Backup backup/2026-12-01/pet/.

## 1 Des 2026 malam — PINDAH AKUN CLAUDE
- Bapak akan pindah ke akun Claude baru (email lain). Folder Drive "Pindahan Akun Claude (1 Des 2026)" (1n9Bmj74uEkhZki8fSR8_N6-TBqeTE_oy): Ingatan_Claude_PBC_1Des2026.md (tempel ke akun baru → simpan ke ingatan), Register_Dokumen_Klien_PBC_1Des2026.xlsx, Database_Harga_Material_PBC_1Des2026.xlsx. Artifact lama (Register, Database Harga, Buku Harga Satuan TasK4dG39148FfycHTGjGb, Marketing Hub) tetap di akun lama.
- Tugas terjadwal Claude di akun lama yang perlu DIBUAT ULANG di akun baru: Penyisir Register Dokumen (harian 23.17 WITA), Penjadwal konten PBC ke Metricool (07.37 & 16.37 WITA, ikuti pbc-os docs/PENJADWAL.md), Laporan mingguan PBC Marketing (Jumat 08.47), Kirim posting IG pribadi (06.45), Terbitkan PBC Shop 22 Des (deploy ulang Netlify), Cek posting 2 Des 20.15, Cek indeks halaman PET 4 Des 10.10.
- Akun baru perlu disambungkan: Google Drive, GitHub (asennor35-creator: PBC-media, pbc-os, pbc-sistem, pbc-acoustic), Metricool, WordPress.com, AfterShip (opsional).
- TikTok Shop PBC sudah dibuat; 5 produk + harga disetujui (WP01 450rb, heksagon 100rb, segitiga 75rb, kotak 3D 85rb, BT02 880rb); foto 1:1 di Drive/ chat. Produk belum dimasukkan (tidak ada akses langsung; Bapak tidak mau AfterShip berbayar).
- Logo foto profil PBC Acoustic kotak 1080: /home/claude/merek/Foto_Profil_PBC_Acoustic_1080.jpg (logo asli di tengah kotak putih).
- 5 Des: Laporan uji Intertek panel PET Acoufortex (2022) diterima: api EN 13501-1 = B-s1, d0; serapan ISO 354 = αw 0,75 kelas C (sampel 10 mm, rongga udara 400 mm — jangan klaim 75% untuk semua pemasangan; laporan hanya dibagikan utuh, tanpa logo Intertek). PDF di Drive Aset PBC. Dipasang di: katalog PBC Acoustic EN & ID (hlm 3, /home/claude/pet/kat2) + halaman web 925/928 (seksi "Lab-tested/Teruji laboratorium" + FAQ "aman dari api" + skema). Purge '95'. Backup backup/2026-12-05/pet/. Posting edukasi api → Januari (draf belum).
- 5 Des: Katalog rubber gym (Drive Katalog Siap Kirim no.5) jadi 8 hlm: hlm 7 "Our Work" (gym Bali: potong/laser/pasang; home gym 4 foto; close-up material). Foto lantai-jadi berdinding beton belum dipakai (dinding beda dgn foto proses). Posting 12 Des lantai gym diganti versi foto asli (Metricool uuid 314880059762364295, ready/D-20261212-lantai-gym). Halaman web rubber 846/847: seksi "Our work/Hasil pekerjaan" 8 foto (media 933–940), purge 97, backup backup/2026-12-05/rubber.
- 5 Des malam: SEO semua halaman. Data GSC 90 hari (pbc-os gsc-kirim laporan=true, properti https://pratamabuild.id/): beranda posisi 31 "bali builder", 41 "bali construction contractor"/"general contractor bali", 24 "kontraktor bali", 84 "contractor in bali"; studio 72–98 "kontraktor studio musik"/"akustik studio musik". Dikerjakan: skema FAQPage di 12 halaman (studio, how-we-work/cara-kerja, flooring, interior, renovasi kafe, renovasi rumah EN+ID) dari tanya-jawab yang sudah tampil; FAQ baru "kontraktor studio musik Bali" di 438/439; Rank Math judul/deskripsi/kata kunci studio 438/439 & beranda 415 (judul "Bali Builder & General Contractor: Villas, Renovation | PBC"), kata kunci beranda ID 344. Purge '98'. Backup backup/2026-12-05/seo/. Belum: H1 beranda hanya "PRATAMA" (tanpa kata kunci) — perlu mockup & persetujuan.
- 5 Des: Bapak: produk panel/akustik/rubber melayani SELURUH INDONESIA (jasa bangun tetap Bali). Rank Math 10 halaman produk (925/928, 897/898, 857/858, 846/847, 801/800) judul+deskripsi+kata kunci kini 'Bali & Indonesia'. Purge '99'. Mockup judul beranda 3 opsi: /home/claude/web/hero/Opsi_Judul_Beranda.jpg (menunggu pilihan). Temuan: di HP, teks 'Planned clearly, built properly' terpotong per huruf (perlu diperbaiki).
- 5 Des 21.30: Beranda Opsi B TAYANG: H1 baru .pbc-h1 di bawah 'PRATAMA' (kini div aria-hidden) — EN 'Bali builder & general contractor / Acoustic panels, soundproofing & rubber flooring delivered across Indonesia', ID 'Kontraktor Bali: bangun & renovasi / Panel akustik, kedap suara & lantai rubber ke seluruh Indonesia'. Font Manrope (override #pbcx #top h1). Perbaikan HP: .pbc-intro (teks 'Planned clearly' tidak terpotong). Purge '102'. Backup backup/2026-12-05/seo/home_*_pre_h1.json.
- 5 Des 22.00: Proyek selesai = 7 (Bapak). Beranda EN/ID: angka "Projects delivered/Proyek selesai" 6→7 (ID juga diperbaiki dari "Proyek delivered"); baris kepercayaan di layar pertama (.pbc-trust: Survei gratis · 7 proyek selesai · tombol WA). Kecepatan: 21 gambar beranda lazy-load + fetchpriority gambar pertama; font Jost di snippet 8 tidak lagi memblokir (preload). Lighthouse HP sebelum: skor 73, LCP 6,9 dtk, 1,3 MB; sesudah: skor 73–79, LCP 4,2–6,5 dtk, 0,96–1,1 MB. Penyebab utama LCP = tirai transisi navy snippet 12 (menutup halaman tiap dibuka, cadangan 4 dtk) + intro 3D snippet 8 untuk pengunjung pertama (sampai 4–11 dtk) — perlu keputusan Bapak. GA4 28 hari: 136 sesi, bounce 56%, rata2 93 dtk (HP 70 dtk), 12 klik kontak/WA; /home-renovation-bali engagement 8% (12 sesi). Purge '103'. Backup backup/2026-12-05/seo/now_*.json, snippet8.json. Laporan GA4/GSC: pbc-os gsc-kirim laporan=true.
- 5 Des 22.20 (disetujui Bapak): tirai transisi snippet 12 tidak lagi tampil saat website pertama dibuka (hanya saat klik pindah halaman, pakai sessionStorage pbctNav). Intro 3D snippet 8 ternyata sudah mati sejak 31 Okt (pbc_intro_on=false). Font beranda Manrope/Space Mono di-preload di head (snippet 8). Lighthouse HP: Speed Index 4,0→2,5 dtk, FCP 2,0→1,7 dtk; LCP masih ~6,5 dtk (render delay teks PRATAMA, belum terpecahkan — kandidat: tampilan desktop di HP snippet 11 / font). Purge '105'. Backup snippet12.json, snippet8_b.json.
- 5 Des 22.45: /wa polos kini ke WhatsApp (snippet 13, kode WEB; sebelumnya nyasar ke halaman wall panel). Catatan penting: purge snippet 8 baru jalan bila ada permintaan TANPA cache (curl /?purge=acak), bukan curl / biasa. Katalog PBC Acoustic versi ID masuk Drive Katalog Siap Kirim (2b, id 1GBUEqV0a6chc8-_GqxqhQK8MB6CBXL0R).
- 5 Des 23.10: halaman renovasi rumah 470/469 bagian atas diganti Opsi B pilihan Bapak (6 kotak foto → WA berisi pilihan: dinding & bukaan, pintu & jendela, atap & plafon, keramik & finishing, kamar/kabinet/wastafel [koreksi Bapak: foto f058 itu kamar, kabinet & wastafel, bukan kamar mandi/dapur], fasad & teras) + baris kepercayaan; H1 tetap berkata kunci. Hero lama (foto gelap) dihapus. Purge '109'. Backup cur_470/469 di backup/2026-12-05/seo/. Pantau engagement halaman ini (sebelumnya 8%).
- 5 Des 23.40: Bapak minta kekurangan langsung diperbaiki, jangan hanya saran. Ditambahkan chip '★ 5,0 di Google' (link profil Maps) + '📱 Pantau proyek dari HP' (ke /cara-kerja-kami/#pantau, /how-we-work/#pantau) di baris kepercayaan beranda 415/344 & renovasi 470/469. Jumlah ulasan sengaja tidak ditulis (bisa berubah). Purge '110'. Belum: harga 'mulai dari' di halaman produk (harga live ada di Supabase ac_catalog PBC Shop — sesi ini tidak bisa akses Supabase; harga TikTok WP01/03/12/13/BT02 sudah disetujui Bapak).
- 5 Des 23.45: harga belum ditampilkan (Bapak masih menimbang). Dipasang tombol 'Tanya harga →' / 'Ask the price →' di 8 halaman produk (857/858 wall panel 4, 897/898 busa 6, 925/928 PET 4, 846/847 rubber 28): WA berisi nama produk + 'Jumlah/luas: … Kota: …'. Backup backup/2026-12-05/harga/. Purge '111'. Bapak setuju agen naik tingkat: boleh memperbaiki sendiri hal aman (judul/deskripsi Google, teks gambar, skema tanya-jawab) dengan cadangan otomatis + laporan mingguan Telegram; tampilan & harga tetap minta persetujuan — BELUM dikerjakan (kerjakan di pbc-os agen SEO, keluar dari mode bayangan khusus aksi aman).
- 6 Des 00.10: video personal branding IG pribadi '4 sistem dalam satu laptop' gaya A Editorial Putih (tanpa judul 'Tapi saya membangun…' sesuai Bapak), 36 dtk 1080x1920, musik aura.mp3: kode (baris sensitif diblur) → aplikasi PBC Sistem (data contoh, watermark & pita demo disembunyikan), Marketing (data contoh), Shop, Akustik 3D; lalu zoom per sistem + nama Abraham Norasen. Sumber /home/claude/vid4/anim.html + render.py. Tidak menyebut AI.
- 6 Des (dini hari): OSS akun sendiri (NORASEN, NIB 0208220000288, mikro). Lokasi Bali ditambah (Banjar Anyar, 46 m², ID L-202612060318173621869), KBLI 43302 (NKU 202612-0603-2111-5949-628) risiko MT; PKKPR mandiri terbit; SPPL terbit via AMDALNET (reg 6b147edf52b1d). Perizinan berhenti di langkah 5 (butuh nomor SBU + PNBP) — JANGAN klik Proses sebelum SBU ada. Konveksi 14111 belum dicabut (tunggu 43302 terbit). 43304 belum ditambah. Produk/jasa satuan salah "Rp" (perbaiki nanti).
- 6 Des: Merek — paket DJKI disiapkan (legal/merek/): logo PBC versi tulisan biru, logo PBC Acoustic, Surat Pernyataan UMK kelas 37 & 17 (perlu e-meterai). Bapak sudah login merek.dgip.go.id (asennor35@…). NIB mikro dipakai sbg bukti UMK (Permenkum 5/2026). Tanda tangan bersih (tanpa stempel) hanya di sandbox, tidak di repo.
