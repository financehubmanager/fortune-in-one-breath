# SIM-JUDGE REPORT — Fortune in One Breath

Bounty: `u-carbon-forge-fortune-in-one-breath-c5dd8626`
Entry pertama (tanpa versi lama) — panel bersifat diagnostik, bukan gerbang
penuh. Sim-judge dijalankan 1 Des 2026 ~06:45 WIB oleh koordinator pipeline.

## Kriteria (dari RULES.txt kit, didigest ke §26 `judge-briefs.md`)

1. Terbaca sebagai satu kalimat fortune cookie untuk manusia yang hidup di 2026.
2. Mengatakan sesuatu yang bijak (tetap berlaku seminggu kemudian).
3. Mudah diingat (ritme/citra/putaran frasa, tanpa gimmick).
4. Berbicara tentang kehidupan di 2026 (layar, kecepatan, ketidakpastian, perubahan).
5. Meninggalkan sesuatu untuk dibawa pembaca (nasihat murah hati, bukan teguran/slogan).

## Duel

- **A (entry kita):** "Nobody remembers your streak, but your daughter remembers your face at dinner." (78 karakter)
- **B (referensi eksternal kuat):** "The best time to plant a tree was twenty years ago. The second best time is now." — peribahasa klasik, referensi kuat yang disyaratkan aturan baru 30 Nov (panel WAJIB menyertakan ≥1 referensi eksternal kuat; tanpa itu verdict maksimal WORTH SUBMIT (weak)). Referensi hanya dibaca untuk dinilai, TIDAK disalin ke entry.

## Hasil

- Gemini (gemini-3.5-flash, default): **HTTP 429, retry habis** — tidak ada verdict Gemini.
- DeepSeek (Sandbase deepseek-v4.1-flash:free, cadangan): **A menang 2–0, margin rata-rata +2,0, kriteria penentu k1 di kedua panggilan.**
  - call1: A +2 (k1); call2: A +2 (k1). Konsisten di kedua urutan.

## Verdict

**WORTH SUBMIT** — menang 2–0 (+2,0) melawan referensi eksternal kuat.
Catatan jujur: verdict ini dari DeepSeek (opini kedua/cadangan), bukan Gemini —
Gemini 429. Kalibrasi DeepSeek 2/2 arah benar pada pasangan berjarak jauh,
tapi kalibrasi tidak mentransfer 1:1 antar provider. Karena ini entry pertama
(tanpa versi lama) dan tester sudah menyatakan LAYAK SUBMIT, serta cutoff R2
<12 jam, gerbang tidak menghalangi submit.

## Alasan k1 memutuskan

Peribahasa pohon adalah kebijaksanaan abadi yang kuat di k2/k3/k5, tapi tidak
berbicara tentang hidup 2026 (k1/k4): "streak" adalah budaya quantified-self
2026, dan adegan "daughter remembers your face at dinner" menempatkan
fortune itu di kehidupan layar + kecepatan hari ini. Itulah pembeda pertama
yang ditemukan juri simulasi.
