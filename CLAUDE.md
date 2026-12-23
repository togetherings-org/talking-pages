# Notes for working on this repository

- Talking Pages has two parts. The **reader** (`index.html`, `epub.js`, `reader.js`, `reader.css`) is an Edugame Kit
  game that reads EPUB 3 books with Media Overlays. The **builder** (`talking_pages/`, Python, MIT) makes those
  books from an e-book and its narration. Both use only existing standards (EPUB 3.3, Media Overlays, EPUB
  Dictionaries and Glossaries, W3C PLS, WN-LMF): never a file format or field of our own.
- Every step of the builder works offline. Other programs (ffmpeg, espeak-ng, pandoc, Calibre's `ebook-convert`)
  are run as separate programs, never imported, so the builder stays MIT.
- Builder changes: run `python -m pytest tests` (the last test builds the fixture book: about a minute).
- The reader is a **Saved Game** made with Edugame Kit (github.com/togetherings-org/edugame-kit). Read the kit's
  docs/MAKING_GAMES.md, docs/HELPER.md (saving) and docs/SCORING.md (scores) before changing saving or scoring.
- The game's files are at the top of the repository; `exclude` in `edugame.json` keeps the README, tests and other
  repository files out of the zip.
- Plain JavaScript that runs on old phones: no build step, no libraries loaded from other servers.
- Games run in sandboxed frames (Kolibri): no forms that submit, `alert()`, pop-ups or downloads, and no
  `focus()` without a tap. Save as the learner plays: a save made as they leave may never arrive.
- 0 is a value: never test a time, index, level or score for truth (`if (!value)`).
- Every word players see is in `lang/*.json`, in every language. Sentence case for everything (titles, buttons,
  labels too), plain words, active voice, and the Oxford comma in English lists.
- Every update: add to the CHANGELOG, and run
  `edugame check .` and `python -m tests.e2e_browser`. GitHub also plays it in a real Kolibri and on the
  Edugame Hub games page.
- **This project's `status` issue has only its version, what's next, and what's done**, in under 2,000 characters.
  Anything still to do gets its own issue, and reference goes in `docs/` (togetherings-org/plans' README, "Current
  progress").
- **New issues** get the labels in togetherings-org/plans' README: `planned` or `idea`, `from-owner` or `from-claude`,
  and a kind when one fits (`bug`, `accessibility`, `translation`, `documentation`, `help wanted`).
- **Test pictures never go in the repository or the game's zip** (`screenshots/`, `kolibri-screenshots/`,
  `games-page-screenshots/`).
- **The version changes only in the first pull request after a release is published** (check the latest release
  first), never again before the next release: a significant update bumps the minor number (0.6.0 to 0.7.0), a
  smaller one only the patch (0.6.0 to 0.6.1). Later pull requests add to that version's CHANGELOG section (a
  plain `## X.Y.Z` heading).
- **ACCESSIBILITY.md** says what the game does for the keyboard, screen readers, colour, text size, motion, and
  touch, and its known gaps. Keep it true: when a change adds or breaks one of these, update it in the same
  pull request.
- Changes reach `main` through pull requests only; the owner merges and publishes releases (tag `vX.Y.Z`).
