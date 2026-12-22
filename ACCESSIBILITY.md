# Accessibility

What Talking Pages does so that everyone can play it, and what it doesn't do yet. If something stops you from playing,
please [open an issue](../../issues/new/choose) and say what you use (a keyboard, a screen reader, a phone ...):
we'd like to fix it.

## From Edugame Kit

- **Light, dark, and automatic themes**, and **text size** (Normal, Larger, and Largest), in Options (⚙).
- **High contrast** on the header and panels: text 4.5:1 against its background, and 3:1 for the edges of things to
  press, in both themes.
- **How to play** (?, or the `?` key), with the reader's keys.
- **The website's menu of books** works with the keyboard: the arrow keys move between books, and Home and End go
  to the first and last.
- **Screen reader names** for the header's buttons, in the player's language, and panels that keep the keyboard
  inside while they're open (Escape closes them).
- **The player's language**, chosen in Options.

## What Talking Pages does

- **Hear and read at once:** the book is read aloud, and the words are highlighted as they're read.
- **Speed:** the reading speed can be changed from 0.5× to 2×.
- **Keyboard:** Space plays and pauses, the arrows go back or forward 15 seconds, and − and + change the speed; the keys are in How to play. The word list and the contents are panels that keep the keyboard inside.
- **Screen readers:** the book's text is real text, so a screen reader can read it, and some changes are read out (`EduGame.say`).
- **Motion:** movement stops when the device asks for less motion.
- **Time:** there's no time limit.
- **Text size:** the kit's Text size makes all of the reader's text bigger, and **Book text size** (Small to Extra large, in Options) makes the book's text bigger again on top of it.

## Known gaps

- **Contrast:** `edugame check` notes a few colours that may be hard to see (the small icon buttons, "again", and the word list's notes).

Edugame Kit's [docs/ACCESSIBILITY.md](https://github.com/togetherings-org/edugame-kit/blob/main/docs/ACCESSIBILITY.md)
explains each of these and how to check them.
