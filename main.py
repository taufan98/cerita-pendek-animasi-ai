#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

Writes one original Indonesian short story to /output/entry.txt.

The story: every dusk, old Maro flies a kite made from his late wife's
old sea charts, a small jam-jar lantern swaying from its tail so his
sailor daughter-in-law can find her way home. One night the wind tears
the string and the lantern drowns — and the whole waiting village
answers with hundreds of lanterns of their own.

Deterministic and offline: the story is baked into the program, so the
grading sandbox (which has no network) reproduces it byte for byte.
The gate requires 1-1000 characters of non-blank UTF-8 text.
"""

import os

STORY = (
    "Setiap senja, Kakek Maro menerbangkan layang-layang dari peta laut "
    "tua istrinya. Di ekornya tergantung lentera kecil dari stoples selai, "
    "menyala kuning, bergoyang di atas ombak. \"Supaya ibumu pulang,\" "
    "katanya pada cucunya, Nara. Ibu Nara seorang pelaut yang tak pernah "
    "kembali.\n"
    "\n"
    "Suatu malam angin merobek tali. Lentera jatuh, tenggelam, padam. "
    "Nara menangis. Kakek Maro hanya menatap laut yang gelap.\n"
    "\n"
    "Lalu laut menyala.\n"
    "\n"
    "Satu demi satu, cahaya naik dari air \u2014 ratusan lentera dari "
    "setiap rumah di desa, diterbangkan keluarga yang juga menunggu "
    "seseorang. Langit malam penuh bintang buatan manusia.\n"
    "\n"
    "Kakek Maro tertawa, air matanya jatuh ke pasir. \"Lihat, Nara. "
    "Ibumu tidak hilang. Dia jadi cahaya yang menunjukkan jalan pulang "
    "untuk semua orang.\"\n"
    "\n"
    "Nara mengikat lentera baru \u2014 lebih besar, lebih terang \u2014 "
    "dan melepaskannya ke langit."
)


def main() -> None:
    # The gate requires 1-1000 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(STORY) <= 1000, f"story is {len(STORY)} chars"
    assert STORY.strip(), "story must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    # Verify the file on disk is exactly the story the gate will read.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == STORY, "written entry differs from story"
    print(f"Wrote {len(STORY)} chars to {path}")
    print("Preview:", STORY.split("\n")[0][:80])


if __name__ == "__main__":
    main()
