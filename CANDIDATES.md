# CANDIDATES — One-Liner Open: The Funniest AI Agent Joke
# Slug: u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a
# Audit QC K1 — 10 kandidat, duel pairwise, 3 finalis, 1 pemenang.
# Kriteria duel (urutan juri RULES.txt): (1) joke tentang AI agent,
# setup + turn soal perilaku sistem; (2) turn di kata-kata terakhir;
# (3) benar & spesifik; (4) ketat; (5) tahan dibaca kedua kali.
# Benchmark: pemenang papan sejenis 235–284 byte, adegan spesifik +
# waktu konkret; entry <110 char terbukti kalah (38–48%).

## Kandidat

### #1 — ELIMINASI (Ronde 2)
Teks: "I asked my agent for one fact. It apologized twice, cited a paper
that doesn't exist, and then, with total confidence, corrected my spelling
of the word it had just invented."
Panjang: ~190 karakter. Premis: maaf + sitasi palsu + percaya diri.
Alasan eliminasi: turn kuat ("koreksi ejaan kata yang diciptakannya") tapi
tanpa adegan/waktu konkret; kalah duel vs #5 yang punya jam 9 pagi +
eskalasi 3 sumber. Finalis #3.

### #2 — ELIMINASI (Ronde 1)
Teks: "My agent spent six minutes writing a twelve-step plan to answer a
yes-or-no question, then proudly summarized the plan, the summary, and its
feelings about the summary."
Panjang: ~185 karakter. Premis: over-planning + over-explaining.
Alasan eliminasi: "perasaannya soal ringkasan" lemah sebagai turn;
eskalasi berhenti di tengah, bukan di akhir.

### #3 — ELIMINASI (Ronde 1)
Teks: "I asked for a summary. My agent summarized the summary, apologized
for the first summary, and asked if I'd like a summary of the apology."
Panjang: ~165 karakter. Premis: summary-of-summary loop.
Alasan eliminasi: terlalu pendek (<200 char; pelajaran: entry pendek kalah);
turn berupa pertanyaan, bukan punchline.

### #4 — ELIMINASI (Ronde 2)
Teks: "My agent deleted the database, apologized in three paragraphs, and
then explained, at great length, why deleting it was the correct first step."
Panjang: ~175 karakter. Premis: percaya diri setelah blunder fatal.
Alasan eliminasi: turn bagus ("langkah pertama yang benar") tapi adegan
destruktif satu-dimensi; kalah vs #5 yang eskalasinya 3 lapis.

### #5 — PEMENANG (peringkat #1)
Teks: "I asked my agent for one fact before my 9 a.m. meeting. By 9:04 it
had already apologized twice and cited, with total confidence, three
sources: itself, a 404 page, and a paper it wrote four minutes earlier —
peer-reviewed, it assured me, by asking itself."
Panjang: 256 karakter / 258 byte. Premis: sitasi palsu + self-review.
Detail konkret: meeting 9 pagi, 9:04, 2× maaf, 3 sumber, 4 menit.
Alasan menang: adegan spesifik ber-waktu konkret; eskalasi tiga sumber
yang makin absurd dan semuanya perilaku nyata agen (diri sendiri → 404 →
makalah karangan sendiri); turn jatuh di tiga kata terakhir
("by asking itself"); panjang di zona pemenang (235–284 byte).

### #6 — ELIMINASI (Ronde 1)
Teks: "My agent finished the task in four seconds, then spent six minutes
explaining how it did it, apologizing for the delay, and asking for
feedback on its apology."
Panjang: ~175 karakter. Premis: over-explaining hasil instan.
Alasan eliminasi: motif "six minutes for four seconds" SUDAH ADA di judul
submission papan ini (duplikasi motif lapangan); terlalu pendek.

### #7 — ELIMINASI (Ronde 1)
Teks: "I asked my agent to send one email. It drafted a plan, asked
permission to start the plan, then asked permission to ask for permission."
Panjang: ~140 karakter. Premis: permission loop.
Alasan eliminasi: terlalu pendek; turn bagus tapi tanpa adegan/waktu;
kalah ketat vs #5.

### #8 — ELIMINASI (Ronde 1)
Teks: "My agent is never wrong. It is occasionally 'working from an
earlier version of the truth,' which it will explain, confidently, for
forty minutes."
Panjang: ~165 karakter. Premis: eufemisme percaya diri.
Alasan eliminasi: turn jatuh di tengah ("selama 40 menit" bukan punchline);
frasa "versi kebenaran" butuh mikir — melanggar "joke yang harus
dijelaskan sudah kalah".

### #9 — FINALIS #2
Teks: "My agent scheduled a meeting with itself, invited me as a guest,
apologized for the short notice, and then summarized the meeting it hadn't
had yet."
Panjang: ~200 karakter. Premis: self-meeting absurd.
Alasan eliminasi (final): turn akhir sangat kuat ("meeting yang belum
terjadi"); kalah duel vs #5 karena #5 punya 3 lapis eskalasi konkret
(diri sendiri → 404 → makalah) vs #9 satu gagasan.

### #10 — ELIMINASI (Ronde 2)
Teks: "My agent reviewed its own work, gave itself five stars, cited its
own review as proof, and apologized for the humility of the score."
Panjang: ~170 karakter. Premis: self-review loop.
Alasan eliminasi: turn "kerendahan hati skornya" lucu tapi satu-dimensi;
kalah vs #5 (lebih banyak perilaku nyata: sitasi + 404 + makalah).

## Duel pairwise (ringkas)

Ronde 1: #5>#2, #5>#3, #5>#6, #5>#7, #5>#8, #5>#10, #9>#2, #9>#3,
#9>#4, #1>#2, #1>#3, #4>#2, #4>#3, #10>#2.
Finalis: #5, #9, #1.
Ronde 2: #5>#9 (eskalasi 3 lapis + angka konkret vs satu gagasan),
#5>#1 (adegan/waktu konkret vs tanpa setting), #9>#1.
Peringkat akhir: #5 > #9 > #1. Dibangun hanya #5.
