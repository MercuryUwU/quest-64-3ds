// Quest 64 "French Vanilla" quality-of-life options, on the touch-screen menu's Mods page.
//
// The changes are those of the French Vanilla ruleset of MERROW by Hangedman (Jonah Davidson),
// MIT licence (licenses/Merrow-LICENSE.txt): the same ROM writes, taken from its source.
// - Writes to data (spell tables, maps, text, starting stats, message speed) are applied to
//   the bytes as the game reads them from the ROM (recomp::rom_read_hook).
// - Writes to code: those functions are recompiled a second time from a ROM with the change
//   (RecompiledFuncs/fv_funcs.c, *_fv) and the original calls the variant when the option is
//   on (hooks at their entry, us.rev0.toml; q64_fv_on).
// Options are read once, as the game boots: a change on the menu applies at the next start.
#include <cstdint>
#include <cstddef>
#include <cstring>

#include "recomp.h"
#include "librecomp/game.hpp"
#include "recomp3ds.h"

namespace {

struct FvWrite { uint8_t option; uint32_t rom; uint16_t size; uint32_t offset; };
#include "fv_data.inc"

// Option indices: the order of fv_prepare.py's list.
enum : int {
    kMessage, kHud, kEncounter, kRebalance, kAccuracy, kDropLimit, kInvalidity, kWings, kStats,
    kStaffMp, kDewDrop, kShamwood, kSpirits, kText, kCombatExp, kBossMp, kFixes, kOptionCount
};

int g_master = 1;
int g_opt[kOptionCount] = { 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 };
bool g_latched = false;
bool g_active[kOptionCount] = {};

void latch() {
    for (int i = 0; i < kOptionCount; i++) g_active[i] = g_master != 0 && g_opt[i] != 0;
    g_latched = true;
}

void on_rom_read(uint8_t* rdram, gpr ram_address, uint32_t rom, size_t n) {
    if (!g_latched) latch();   // the first read is the entrypoint's, before any game code
    const uint64_t end = (uint64_t)rom + n;
    for (const FvWrite& w : kFvWrites) {
        if (!g_active[w.option]) continue;
        const uint64_t ws = w.rom, we = (uint64_t)w.rom + w.size;
        if (we <= rom || ws >= end) continue;
        const uint64_t s = ws > rom ? ws : rom, e = we < end ? we : end;
        for (uint64_t a = s; a < e; a++) {
            MEM_B((gpr)(a - rom), ram_address) = (int8_t)kFvBytes[w.offset + (a - ws)];
        }
    }
}

const char* const kOnOff[] = { "Off", "On" };

using recomp3ds::MenuOption;
using recomp3ds::PageMods;
#define FV_ROW(key, label, var) MenuOption{ key, label, 0, 1, &var, kOnOff, nullptr, PageMods }
const MenuOption kRows[] = {
    FV_ROW("fv_master", "French Vanilla (restart)", g_master),
    FV_ROW("fv_message", "Max message speed", g_opt[kMessage]),
    FV_ROW("fv_hud", "HUD always on screen", g_opt[kHud]),
    FV_ROW("fv_encounter", "Fewer random battles", g_opt[kEncounter]),
    FV_ROW("fv_rebalance", "Spell damage rebalance", g_opt[kRebalance]),
    FV_ROW("fv_accuracy", "Spells 100% accuracy", g_opt[kAccuracy]),
    FV_ROW("fv_droplimit", "No enemy drop limit", g_opt[kDropLimit]),
    FV_ROW("fv_invalidity", "No boss buff removal", g_opt[kInvalidity]),
    FV_ROW("fv_wings", "Wings work indoors", g_opt[kWings]),
    FV_ROW("fv_stats", "Start with 5 Defense", g_opt[kStats]),
    FV_ROW("fv_staffmp", "2x MP from staff hits", g_opt[kStaffMp]),
    FV_ROW("fv_dewdrop", "Dew Drop heals 20 HP", g_opt[kDewDrop]),
    FV_ROW("fv_shamwood", "Shamwood exit shortcut", g_opt[kShamwood]),
    FV_ROW("fv_spirits", "Reveal hidden spirits", g_opt[kSpirits]),
    FV_ROW("fv_text", "Clearer save text", g_opt[kText]),
    FV_ROW("fv_combatexp", "Combat EXP as a number", g_opt[kCombatExp]),
    FV_ROW("fv_bossmp", "Bosses raise max MP too", g_opt[kBossMp]),
    FV_ROW("fv_fixes", "Merrow bug fixes", g_opt[kFixes]),
};
#undef FV_ROW

}   // namespace

extern "C" int q64_fv_on(int option) {
    if (!g_latched) latch();
    return option >= 0 && option < kOptionCount && g_active[option];
}

namespace q64 {
const MenuOption* fv_menu_rows(size_t* count) {
    *count = sizeof(kRows) / sizeof(kRows[0]);
    recomp::rom_read_hook = on_rom_read;
    return kRows;
}
}
