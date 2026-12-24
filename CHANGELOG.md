# Changelog

## 0.2.1

- **Edugame Kit 0.8.1** (was 0.7.0): each release also gets a ZIM file of the whole game, for Kiwix.
- The README starts with the icon beside the name, and links to what's next.
- The icon's dark square has a lighter edge, so it shows on dark pages (Edugame Kit's docs/ICONS.md).
- Edugame Kit 0.6.5 (was 0.4.0): the header's symbol buttons (⌨ ⓘ ⚙), the About panel, the text size choice in
  Options, and the kit's newer fixes. Kolibri Games is now Edugame Hub, so the games page check works again.
- The repositories moved to `togetherings-org`, and the site to faya.togetherings.org.
- Edugame Kit 0.6.6 (its games page check now opens the game a second time for real). ACCESSIBILITY.md says what Talking Pages does so that everyone can play it, and its known gaps. For the website: a `catalogue` section in edugame.json (a tool) and a `subtitle` word.
- Edugame Kit 0.6.7 (was 0.6.6): each zip has a picture of the icon for RACHEL's home page, the website has a tab
  icon and an icon for phones' home screens, and each release has the icon's sizes in `<game>-<version>-icons.zip` (with a
  wide picture for Kolibri Studio). The Faya Games website now builds again by itself when the game's site is published
  (`secrets: inherit` in `pages.yml`).
- **Text size:** the reader's text is now sized in `rem`, so the kit's Text size option (Larger, Largest) makes it bigger
  too, the book's text included. The reader's own option for the book's text is now called **Book text size**, so the
  two are easy to tell apart. At the largest sizes on a phone, the player's buttons wrap to another line rather than run
  off the screen, and the page leaves room for the taller player. (#12)
- **The website opens on a menu of books** (Edugame Kit's menu page), like Lit Typing's lessons, in place of the
  front page. Each book has its own page, with the header's ‹ Books link back to the menu, and the menu ticks a book
  once it's read to the end. Download and the kit's footer, with the page's views, are on the menu, and the views sit
  beside the book's credits. Old links to a book (`play/<book>/`) go to its new page. The game id, the book's
  package id and saves don't change.
- **Edugame Kit 0.7.0** (was 0.6.7): the icon beside the name in the header, and How to play (?) in place of the
  list of keys.

## 0.2.0

- The builder can make a read-along book again from a read-along book: it takes out what the earlier build added
  (its audio, overlays, glossary, pronunciations, and word spans) first. Calibre-Web needs this, because it keeps the
  read-along book in place of the original.
- The reader plays a chapter's audio from its address when the page's security policy doesn't allow audio from
  memory.
- `tools/reader_only.py` writes the reader without any book, for servers like Calibre-Web that serve their own books.

## 0.1.0

- The first version of Talking Pages.
- The reader opens EPUB 3 books with Media Overlays: each word lights up as it's read, and tapping a word reads it
  and shows its meaning from the book's glossary (EPUB Dictionaries and Glossaries).
- Audiobook controls: previous and next chapter, back and forward 15 seconds, speed from 0.5× to 2×, and Repeat
  sentence. My words keeps the words a learner saves. Every word on the screen is in English and French.
- The builder (`talking-pages build`) makes a read-along book from an e-book and its narration, offline: EPUB,
  text, HTML, and (with pandoc or Calibre) other e-book formats; MP3, M4B, and other audio.
- West African Folk-Tales: the first tale, with its LibriVox recording.
