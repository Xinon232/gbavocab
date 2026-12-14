# gbavocab 11.1

Based on gbavocab 11.0. The source code of this release is published at github.com/Xinon232/gbavocab (with the gbaSD submodule).

## Card position

- New in Settings, under Flashcard angle: **Card position** chooses where the card sits on the learning screen:
  - **Below indicators** (default, as before): mode line, `Box N/5 - T words`, card, box counts.
  - **Between indicators**: mode line, card, `Box N/5 - T words`, box counts.
  - **Above indicators**: card, mode line, `Box N/5 - T words`, box counts.
- The box counts always stay at the bottom. Works at every Flashcard angle; hidden parts (Hide elements) stay hidden. Between indicators leaves a long card a little less height, so a very long card may be drawn smaller there.
- The choice list stays open after A, like Flashcard angle; B goes back.

## Secret Settings removed

- The Secret Settings page (the last Credits page) and its only setting, **Letter Box**, are gone. L + Up / Down still jump to the next / previous letter in every list; no letter box is shown any more. Credits now has six pages.

## Notes

- `GBAVOCAB.SYS`: the card position is one new byte (header offset 27). Files from older versions read as Below indicators; the old Letter Box byte is ignored.
