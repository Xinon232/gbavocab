# gbavocab 11.2

Based on gbavocab 11.1. The source code of this release is published at github.com/Xinon232/gbavocab (with the gbaSD submodule).

## Long cards stay full size

- A card too long for its place at full size no longer shrinks first. For that card only, it takes the place of the mode line and the `Box N/5 - T words` line; if that is not enough, also that of the box counts. Only a card that still does not fit is drawn smaller.
- The next card that fits shows the indicators again. Hide elements and Card position work as before.

## Arabic

- Persian and Urdu keheh (ک) and Farsi yeh (ی) are joined like kaf and yeh instead of showing "?".
- Persian digits (۰–۹), the Arabic semicolon (؛), question mark (؟), percent sign (٪) and decimal / thousands separators are drawn with SuperFW's characters.
