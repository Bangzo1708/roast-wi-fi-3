# Roast Your Wi-Fi — ronde 3 (replacement)

Bounty: `u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6` ($2, top 5).
Entry hidup (r2): win rate 40,5%, rank 1052 — di luar zona hadiah.
Deadline: 23:20 WIB 6 Des 2026. Gate: `/output/entry.txt`, UTF-8, 1–180 karakter.

## Aturan pemenang yang diterapkan (dari winner-analysis-20261206.md)

- Panjang 120–160 byte; ≥1 angka konkret; 2 ketukan (aksi absurd → cover-up);
  kalimat terakhir membalik makna kalimat sebelumnya.
- Adegan + benda spesifik, bukan metafora tanpa mekanisme.
- Cek trope: angle yang dipakai ≥3 dari top 10 = BANNED.

## Cek trope (angle yang dihindari)

- "Full bars tapi tidak ada internet" — disebut langsung di brief sponsor; mati.
- "Router cuma jalan di satu sudut rumah" — disebut langsung di brief; mati
  (varian C menyentuhnya lewat twist toilet, itu sebabnya ia kalah).
- "Matikan-nyalakan lagi" / "buffering pas Zoom" / "commitment issues" —
  klise yang juri sudah dengar puluhan kali; tidak dipakai sebagai angle utama.

## 3 varian kandidat (angle BERBEDA, bukan rewording)

### Varian A — 145 karakter, 147 byte — DIPILIH
> My router drops me 12 times a day, then blinks green like nothing happened — it's not a connection, it's a gaslighting boyfriend with an antenna.

- Angka konkret: 12.
- 2 ketukan: aksi absurd (drop 12x sehari) → cover-up (lampu hijau berkedip
  seolah tak terjadi apa-apa).
- Kalimat terakhir membalik makna: "bukan koneksi, ini pacar gaslighting
  berantena" — router jadi karakter dengan motif (manipulatif, pura-pura
  tidak bersalah).
- Perbandingan segar ("gaslighting boyfriend with an antenna"), sangat layak
  diulang di makan malam besok.

### Varian B — 151 karakter, 151 byte — runner-up
> My Wi-Fi froze my screen-share on slide 7 of 9 during the investor pitch, then reconnected just in time to show the room my desktop wallpaper: a yacht.

- Angka konkret: slide 7 of 9. Adegan spesifik (investor pitch) + benda
  (wallpaper yacht). Twist bagus: Wi-Fi tidak cuma drop, ia kembali di momen
  terburuk untuk mengkhianati lebih jauh.
- Kalah dari A: ketukan pertama ("freeze pas presentasi") adalah trope
  buffering/Zoom yang sudah sangat umum; punchline "a yacht" butuh pembaca
  membayangkan konteks memalukan, sedangkan A langsung nempel di pandangan
  pertama.

### Varian C — 147 karakter, 149 byte — gugur di cek trope
> My Wi-Fi only works in the bathroom, so I've taken 14 work calls from the toilet this week — HR thinks I'm committed; the router knows I'm trapped.

- Angka konkret: 14. Adegan spesifik (14 call dari toilet) + flip lucu
  ("HR thinks I'm committed; the router knows I'm trapped").
- Gugur: angle dasarnya = "router cuma jalan di satu sudut" yang disebut
  langsung di brief sponsor. Twist toilet tidak cukup menjauh dari angle
  yang juri sudah bosan dengar.

## Alasan pemilihan (kriteria eksplisit)

1. **Paling nempel brief:** ketiganya me-roast Wi-Fi sendiri, tapi A paling
   langsung menyerang pengkhianatannya (drop berulang + pura-pura normal).
2. **Paling orisinal / hindari klise:** A satu-satunya yang angle utamanya
   bukan trope brief maupun trope Zoom-buffering; perbandingan gaslighting
   segar.
3. **Paling berkesan di pandangan pertama:** punchline A ("gaslighting
   boyfriend with an antenna") bisa diulang verbatim tanpa konteks; B dan C
   butuh setup lebih panjang untuk lucu.

## Verifikasi lokal

- `OUTPUT_DIR=<dir> python3 main.py` menulis `entry.txt`, 145 karakter /
  147 byte, UTF-8, bukan hanya spasi — lolos gate 1–180.
- Dijalankan 2x, byte identik (deterministik).
