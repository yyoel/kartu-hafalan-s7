# Kartu Hafalan S7

Flashcards with spaced repetition, a quick quiz and a searchable summary for 482 multiple-choice practice questions
from four Universitas Terbuka semester-7 courses (EMBS4101, STSI4402, STSI4403, STSI4409).
Each card is a short cue paraphrasing the question, plus the answer text.
It also has 41 essay recall cards (STDA4101, STSI4208): the key points of each essay answer plus a mnemonic.

Live page: https://yyoel.github.io/kartu-hafalan-s7/

## Using it on an iPhone

1. Open the link in Safari.
2. Tap **Share → Add to Home Screen**.
3. Always open it from the Home Screen icon. Progress is stored on the device, and Home Screen web apps keep their data,
   while a site opened in a normal Safari tab can have its stored data cleared by Safari after a while.

## Build

`index.html` is generated. Edit `src/cards.json` (rows of `[course, no, topic, cue, answer, letter, flag]`; essay rows have an empty letter plus `mnemonic, ref`)
or `src/template.html`, then run:

```bash
python3 build.py
```
