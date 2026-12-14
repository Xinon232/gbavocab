#pragma once
// Settings > Card position (11.1): where the card sits on the learning
// screen, between the parts above the boxes. Saved in GBAVOCAB.SYS (one byte,
// header offset 27); older files read 0. The boxes always stay at the bottom.
#include <cstdint>

enum class CardPosition : uint8_t {
    below,     // Mode, Box indicator, card, boxes (default, as before)
    between,   // Mode, card, Box indicator, boxes
    above      // card, Mode, Box indicator, boxes
};
constexpr int CARD_POSITIONS = 3;

inline const char* card_position_name(CardPosition p)
{
    switch (p) {
    case CardPosition::between: return "Between indicators";
    case CardPosition::above: return "Above indicators";
    default: return "Below indicators";
    }
}
