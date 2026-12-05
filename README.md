# Kartu Hafalan S7

Flashcards with spaced repetition, interactive quizzes, exam simulation, and a searchable summary for 482 multiple-choice practice questions from four Universitas Terbuka semester-7 courses (EMBS4101, STSI4402, STSI4403, STSI4409) and 51 essay recall cards (25 STDA4101, 26 STSI4208).

Each card pairs a concise cue with the answer points and mnemonic. Essay cards and summaries include all 10 reference diagrams and charts (`images/`), tap-to-zoom lightbox inspection, concept quizzes (`src/quiz.json`), and a full `STSI4208` exam practice mode (`src/exams.json`) with original PDF prompts and self-checklists.

Live page: https://yyoel.github.io/kartu-hafalan-s7/

## Using it on an iPhone

1. Open the link in Safari.
2. Tap **Share -> Add to Home Screen**.
3. Always open it from the Home Screen icon. Progress is stored on the device, and Home Screen web apps keep their data,
   while a site opened in a normal Safari tab can have its stored data cleared by Safari after a while.

## Build

`index.html` is generated. Edit `src/cards.json`, `src/quiz.json`, `src/exams.json`, or `src/template.html`, then run:

```bash
python3 build.py
```

To also regenerate the standalone copy inside the course notes directory:

```bash
python3 build.py --sync-local /home/iwelwel/Learning/MyUT/S7/Soal/Jawaban/app/kartu-hafalan.html
```
