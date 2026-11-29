import json, urllib.parse
r = json.load(open('p857.json'))['content']['raw']
css = r[r.find('<style'):r.find('</style>') + 8]
U = 'https://pratamabuild.id/wp-content/uploads/2026/11/pbc-busa-akustik-'
WA = 'https://wa.me/6285745026574?text='
SHOP = 'https://acoustic.pratamabuild.id/produk/'
M = [ # key, shop slug, en, id, desc en, desc id, depth, best en, best id
 ('pyramid','pyramid-acoustic-foam','Pyramid Foam','Busa Piramida',
  'Rows of four-sided peaks catch sound from every direction and cut sharp mid–high echo.',
  'Deretan puncak piramida menangkap suara dari segala arah dan meredam gema nyaring frekuensi menengah–tinggi.',
  '5 cm','Home studio, practice room, rehearsal room','Studio rumahan, ruang latihan, ruang band'),
 ('wedge','wedge-acoustic-foam','Wedge Foam','Busa Baji (Wedge)',
  'The classic studio foam. Parallel wedge ridges absorb mid–high frequencies efficiently at a practical price.',
  'Busa studio klasik. Alur baji sejajar menyerap frekuensi menengah–tinggi dengan efisien dan harga praktis.',
  '5 cm','Vocal booth, podcast room, drum room','Booth vokal, ruang podcast, ruang drum'),
 ('egg-crate','egg-crate-acoustic-foam','Egg-Crate Foam','Busa Egg-Crate',
  'A soft egg-crate profile for light echo control on a tight budget.',
  'Profil egg-crate yang lembut untuk meredam gema ringan dengan biaya hemat.',
  '5 cm','Bedroom, small office, rehearsal space','Kamar tidur, kantor kecil, ruang latihan'),
 ('block','block-pattern-acoustic-panel','Block-Pattern Panel','Panel Busa Blok',
  'Blocks of different heights absorb and also scatter reflections, so the room keeps a natural sound.',
  'Balok dengan tinggi berbeda menyerap sekaligus menyebarkan pantulan, sehingga ruangan tetap terdengar alami.',
  'Varies','Studio back wall, home cinema','Dinding belakang studio, home theater'),
 ('flat','flat-acoustic-foam','Flat Foam Sheet','Busa Lembaran Rata',
  'A clean, plain sheet for walls and ceilings, or as the inner layer behind fabric panels.',
  'Lembaran polos yang rapi untuk dinding dan plafon, atau sebagai lapisan dalam di balik panel kain.',
  '5 cm','Ceiling, behind fabric, minimalist rooms','Plafon, di balik kain, ruangan minimalis'),
 ('wave','wave-acoustic-foam','Wave Foam','Busa Gelombang',
  'A smooth wave profile that absorbs echo with a softer, more decorative look.',
  'Profil gelombang halus yang menyerap gema dengan tampilan lebih lembut dan dekoratif.',
  '5 cm','Podcast, content studio, meeting room','Podcast, studio konten, ruang rapat'),
]
T = {
 'en': dict(
  waq=lambda x: WA + urllib.parse.quote("Hello PBC, I'd like advice on acoustic foam" + (f" ({x})" if x else '') + '.'),
  eb='Acoustic foam · Acoustic treatment Bali', h1='Acoustic foam for studios, podcasts & practice rooms',
  lead='Six studio foam profiles to stop echo and flutter in your room — supplied and installed by PBC in Bali. We tell you how many sheets you need and where they go, so the room actually sounds better.',
  btn='Ask on WhatsApp', q='Standard sheet 100 × 100 cm · Black · Supply or supply & install',
  s1eb='Before you buy', s1h='Foam, panel or soundproofing?',
  rooms=[('Acoustic foam','Budget echo control','Absorbs echo inside the room. Best for vocal booths, podcast corners, practice and drum rooms.',SHOP+'?k=PA-P07','See foam in PBC Shop →'),
         ('Fabric acoustic panels','Looks like décor','Absorbs more evenly and lasts longer. Best for villas, cafés, meeting rooms and studios.','/acoustic-wall-panels-bali/','See wall panels →'),
         ('Bass traps','Low frequencies','Foam alone cannot control bass. Drum rooms and studios need bass traps in the corners.','/acoustic-panels-bali/','See acoustic panels →'),
         ('Soundproofing','Stop noise leaking out','Foam does not stop sound passing through walls. For that you need a soundproof wall, floor and ceiling system.','/music-studio-bali/','See soundproof studios →')],
  s2eb='Choose a profile', s2h='Six acoustic foam models',
  size='Sheet', sizev='100 × 100 cm', depth='Thickness', mat='Material', matv='PU acoustic foam, black',
  best='Best for', shop='View in PBC Shop →', askm='Ask about this model →',
  typ='Other sizes and thicknesses on request. Prices depend on quantity and installation — ask us on WhatsApp.',
  askb='Not sure how many sheets?', askp='Send the room size and its use. We calculate the quantity and the layout, and recommend where foam is enough and where panels or bass traps work better.', askbtn='Get a quantity estimate', askq='quantity estimate',
  s3eb='How we work', s3h='Acoustic treatment in 5 steps',
  steps=['Send room size and photos, or book a free survey in Bali','We measure the echo and plan where the foam goes','You choose the profile and quantity','Supply only, or supply and installation by the PBC team','We check the room again after installation'],
  ctah='Send us a photo of your room', ctap='Tell us the size and what the room is for — we recommend the right foam, quantity and layout.'),
 'id': dict(
  waq=lambda x: WA + urllib.parse.quote('Halo PBC, saya ingin konsultasi busa akustik' + (f' ({x})' if x else '') + '.'),
  eb='Busa akustik · Peredam suara ruangan Bali', h1='Busa akustik peredam gema untuk studio, podcast & ruang latihan',
  lead='Enam profil busa peredam untuk menghilangkan gema di ruangan Anda — disediakan dan dipasang oleh PBC di Bali. Kami hitungkan berapa lembar yang dibutuhkan dan posisinya, supaya ruangan benar-benar terdengar lebih baik.',
  btn='Tanya via WhatsApp', q='Lembar standar 100 × 100 cm · Hitam · Beli saja atau sekaligus pasang',
  s1eb='Sebelum membeli', s1h='Busa, panel, atau kedap suara?',
  rooms=[('Busa akustik','Peredam gema hemat','Menyerap gema di dalam ruangan. Paling cocok untuk booth vokal, sudut podcast, ruang latihan dan ruang drum.',SHOP+'?k=PA-P07','Lihat busa di PBC Shop →'),
         ('Panel akustik kain','Tampil seperti dekorasi','Menyerap lebih merata dan lebih awet. Cocok untuk villa, kafe, ruang rapat dan studio.','/wall-panel-akustik-bali/','Lihat wall panel →'),
         ('Bass trap','Suara rendah (bass)','Busa saja tidak bisa meredam bass. Ruang drum dan studio butuh bass trap di sudut ruangan.','/panel-akustik-bali/','Lihat panel akustik →'),
         ('Kedap suara','Menahan suara keluar','Busa tidak menahan suara tembus dinding. Untuk itu dibutuhkan sistem dinding, lantai dan plafon kedap suara.','/studio-musik-bali/','Lihat studio kedap suara →')],
  s2eb='Pilih profil', s2h='Enam model busa akustik',
  size='Lembar', sizev='100 × 100 cm', depth='Tebal', mat='Bahan', matv='Busa akustik PU, hitam',
  best='Cocok untuk', shop='Lihat di PBC Shop →', askm='Tanya model ini →',
  typ='Ukuran dan ketebalan lain bisa dipesan. Harga tergantung jumlah dan pemasangan — tanyakan lewat WhatsApp.',
  askb='Bingung butuh berapa lembar?', askp='Kirim ukuran dan fungsi ruangan. Kami hitung jumlah dan tata letaknya, serta sarankan bagian mana yang cukup dengan busa dan mana yang lebih baik memakai panel atau bass trap.', askbtn='Minta hitungan jumlah', askq='hitungan jumlah',
  s3eb='Cara kerja kami', s3h='Acoustic treatment dalam 5 langkah',
  steps=['Kirim ukuran dan foto ruangan, atau jadwalkan survei gratis di Bali','Kami ukur gema dan rencanakan posisi busa','Anda pilih profil dan jumlahnya','Beli saja, atau sekaligus dipasang oleh tim PBC','Kami cek ruangan lagi setelah pemasangan'],
  ctah='Kirim foto ruangan Anda', ctap='Beri tahu ukuran dan fungsi ruangannya — kami sarankan busa, jumlah dan tata letak yang tepat.'),
}
def page(lang):
    t = T[lang]; L = 0 if lang == 'en' else 1
    h = [css, '<div class="pbk">']
    h.append(f'<section class="pbk-hero"><div class="in"><div class="eb">{t["eb"]}</div><h1>{t["h1"]}</h1><p>{t["lead"]}</p><a class="btn" href="{t["waq"]("")}">{t["btn"]}</a><p class="q">{t["q"]}</p></div></section>')
    h.append(f'<section><div class="in"><div class="eb">{t["s1eb"]}</div><h2>{t["s1h"]}</h2><div class="mg">')
    for r in t['rooms']:
        h.append(f'<div><b>{r[0]}</b><i>{r[1]}</i><p>{r[2]}</p><a href="{r[3]}">{r[4]}</a></div>')
    h.append('</div></div></section>')
    h.append(f'<section class="alt"><div class="in"><div class="eb">{t["s2eb"]}</div><h2>{t["s2h"]}</h2><div class="pfg">')
    for m in M:
        name = m[2 + L]; dep = m[6] if lang == 'en' or m[6] != 'Varies' else 'Bervariasi'
        alt = f'{m[2]} – acoustic foam by PBC Bali' if lang == 'en' else f'{m[3]} – busa akustik PBC Bali'
        h.append(f'<div class="pfc"><img src="{U}{m[0]}.jpg" alt="{alt}" width="674" height="680" loading="lazy" decoding="async"><h3>{name}</h3><p>{m[4 + L]}</p>'
                 f'<table><tr><td>{t["size"]}</td><td>{t["sizev"]}</td></tr><tr><td>{t["depth"]}</td><td>{dep}</td></tr><tr><td>{t["mat"]}</td><td>{t["matv"]}</td></tr><tr><td>{t["best"]}</td><td>{m[7 + L]}</td></tr></table>'
                 f'<a class="pfl" href="{SHOP}{m[1]}/">{t["shop"]}</a><a class="pfl" href="{t["waq"](name)}">{t["askm"]}</a></div>')
    h.append(f'</div><p class="note" style="margin-top:14px">{t["typ"]}</p>')
    h.append(f'<div class="ask"><b>{t["askb"]}</b><p>{t["askp"]}</p><a class="btn" href="{t["waq"](t["askq"])}">{t["askbtn"]}</a></div></div></section>')
    h.append(f'<section><div class="in"><div class="eb">{t["s3eb"]}</div><h2>{t["s3h"]}</h2><div class="steps">' + ''.join(f'<div>{s}</div>' for s in t['steps']) + '</div></div></section>')
    h.append(f'<section class="cta"><div class="in"><h2>{t["ctah"]}</h2><p>{t["ctap"]}</p><a class="btn" href="{t["waq"]("")}">{t["btn"]}</a></div></section></div>')
    return '<!-- wp:html -->\n' + ''.join(h) + '\n<!-- /wp:html -->'
for lang in ('en', 'id'):
    open(f'busa-{lang}.html', 'w').write(page(lang)); print(lang, len(page(lang)))
