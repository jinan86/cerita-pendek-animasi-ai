#!/usr/bin/env python3
"""Jamu dari Kenangan — cerita pendek orisinal untuk animasi AI.

Program deterministik: menulis satu teks cerita (Bahasa Indonesia,
943 karakter, <= 1000) ke /output/entry.txt.

Dibuat untuk make.fun bounty "Cerita Pendek Terbaik untuk Animasi AI"
(u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6).
"""

import hashlib
import os
import sys

STORY = (
    "Setiap subuh, Bu Lastri membuka lapak jamunya di tikungan Gang Melati. "
    "Ia tak pernah bertanya apa yang sakit. Ia hanya menatap mata pelanggan "
    "dan meracik.\n"
    "\n"
    "Untuk Pak Darno yang susah tidur, ia menumbuk kunyit dengan segenggam "
    "hujan dari atap seng rumah lamanya. Untuk Sari yang baru putus cinta, "
    "ia merebus jahe dengan aroma surat yang tak pernah dibalas.\n"
    "\n"
    "Suatu pagi, seorang gadis kecil datang membawa botol kosong. "
    "\"Buat ibu. Ibu lupa namaku.\"\n"
    "\n"
    "Bu Lastri diam. Tangannya gemetar membuka laci terakhir yang tak pernah "
    "dibuka. Di dalamnya, segumpal cahaya kuning: kenangannya tentang anak "
    "yang ia titipkan di desa dan tak pernah kembali.\n"
    "\n"
    "Ia menuang cahaya itu ke dalam botol. \"Minumkan pelan-pelan,\" bisiknya. "
    "\"Nanti ibu ingat... bahwa ada yang selalu menunggu pulang.\"\n"
    "\n"
    "Gadis itu pergi. Bu Lastri menutup lapak. Kini ia meracik untuk diri "
    "sendiri: segelas kunyit asam, tanpa kenangan. Hari ini, ia akhirnya "
    "ingin merasakan pahitnya sendiri."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    digest = hashlib.sha256(STORY.encode("utf-8")).hexdigest()
    print(f"wrote {path}: {len(STORY)} characters, sha256={digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
