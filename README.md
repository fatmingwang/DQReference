# Dragon Quest monster dictionary (reference only)

中文說明在下方。

Every monster page of the **Dragon Quest Wiki** (<https://dragon-quest.org>), with its numbers in each game it appears in.
Made on 2026-12-08 for balancing this game's monsters and the damage formula ([docs/gameplay/32](../../docs/gameplay/32_CARDS_SKILLS_AND_UNLOCKS.md) §9).

- **Source and licence:** the Dragon Quest Wiki's text, **CC BY-SA 3.0**
  (<http://creativecommons.org/licenses/by-sa/3.0/>). Each monster's file links its page (`source`). Shared further, it
  keeps that credit and licence.
- **Reference only.** Nothing here goes into the game: our monsters, names and art are our own. Use it for the shape of
  the numbers (how HP, ATK, DEF, AGI, evasion, EXP and gold grow from the first area to the last, how resistances are
  spread).
- **No pictures saved.** A sprite or artwork is kept as a **link** straight to the image on the wiki (`sprites`, `art`, e.g.
  `https://dragon-quest.org/w/images/5/55/DQIX_Wight_king.png`), never downloaded.

## Files

| File | What |
|---|---|
| **`dq_monsters.html`** | **the dictionary as a page: double-click to open it in a browser** (works from disk, nothing online). Categories in the left bar: games, families, kinds (the wiki's categories: Slimes, Dragons, Dinosaurs, ...) and roles (a boss or a character in a game). Filters: a search box (name, Japanese name, place, spell, item), game, family, kind, role, variant, and min/max for HP, ATK, DEF, AGI, EXP, gold. Click a column to sort it, a row to see the monster's whole record (every game, resistances, sprite links). "Save as CSV" saves the rows the filters show |
| **`dq_monster_sprites.html`** | **the same dictionary as a wall of sprites** (the Sprites button at the top of either page switches between them): one card per monster with its sprite, shown straight from the wiki (nothing saved here), the same categories and filters, a sort (name, HP, ATK, ...). Filtered to a game, a card shows that game's sprite. Click a card for its whole record, with every sprite of each game |

Both pages have a **中文 / EN** button (top right): it switches the page's words, the field and stat names, resistances, families, kinds, roles and variants. The wiki's own text (monster names, places, spells, descriptions) stays English, with the Japanese name in the record. The choice is remembered.
| `monsters/<name>.json` | one monster: `name`, `kanji`, `romanji`, older names (`old`), `first_game`, `source`, `art` (links), `appears_in` (every game the wiki lists it as an enemy of), `categories` (the wiki's categories), and `games`: one entry per stats table on its page, with `game`, `variant` (Vicious, Malicious, a form, ...), the numbers (`hp`, `mp`, `attack`, `defense`, `agility`, `evasion`, `exp`, `gold`, `family`, `spells`, `skills`, `item`, `steal`, `locations`, `*-resist`, ...) and `sprites` (links). When a page splits a game into versions (NES and remakes), they are under `versions` (`nes`, `remake`, ...) |
| `index.json` | every monster: name, file, first game, games |
| `index.csv` | one row per monster, game, variant and version with the main numbers: open it in a spreadsheet to sort and compare |

2,054 monsters, 5,801 stats rows, 84 games (2026-12-08). About 230 pages have no stats table on the wiki; they still
list their games in `appears_in`. Values are as the wiki writes them: a number when it is one (`3,848` → `3848`),
otherwise text (`"1/64"`, `"25%"`, `"Infinite"`, `"?"`).

## Refresh

```
python tools/reference/fetch_dq_monsters.py                 # everything (~90 requests, 1 s apart, a few minutes)
python tools/reference/fetch_dq_monsters.py --page Tyrannodactyl
```

It reads the wiki's API (`api.php`), one request a second, then makes the page again
(`python tools/reference/make_dq_monster_html.py` makes only the page, from the files already here).

---

# 勇者鬥惡龍怪物辭典（僅供參考）

**Dragon Quest Wiki**（<https://dragon-quest.org>）的每個怪物頁面，以及牠在每個出場遊戲中的數值。2026-12-08 建立，用來
平衡本遊戲的怪物與傷害公式（[docs/gameplay/32](../../docs/gameplay/zh_TW/32_CARDS_SKILLS_AND_UNLOCKS.md) §9）。

- **來源與授權：** Dragon Quest Wiki 的文字，**CC BY-SA 3.0**。每隻怪物的檔案都附上原頁面連結（`source`）。再分享時要保留
  出處與授權。
- **僅供參考。** 這裡的東西不放進遊戲：我們的怪物、名字、美術都是自己的。只參考數值的樣子（HP、ATK、DEF、AGI、閃避、經驗、
  金錢從第一區到最後怎麼成長，抗性怎麼分布）。
- **不存圖片。** 精靈圖與美術只存**連結**（`sprites`、`art`），直接指向 wiki 上的圖片檔（例如
  `https://dragon-quest.org/w/images/5/55/DQIX_Wight_king.png`），不下載。

## 檔案

| 檔案 | 內容 |
|---|---|
| **`dq_monsters.html`** | **辭典網頁：雙擊用瀏覽器打開**（直接從硬碟開，不連網）。左側是分類：遊戲、科（family）、種類（wiki 的分類：史萊姆、龍、恐龍……）、角色（某遊戲的頭目或角色）。篩選：搜尋框（名字、日文名、地點、咒文、道具）、遊戲、科、種類、角色、變體，以及 HP、ATK、DEF、AGI、經驗、金錢的最小／最大值。點欄位標題排序，點一列看那隻怪物的完整資料（每個遊戲、抗性、精靈圖連結）。「Save as CSV」存下目前篩選出的列 |
| **`dq_monster_sprites.html`** | **同一份辭典，以精靈圖牆呈現**（兩頁頂端的 Table／Sprites 按鈕可互相切換）：每隻怪物一張卡片，精靈圖直接從 wiki 顯示（不存在本機），分類與篩選相同，可排序（名字、HP、ATK……）。篩選某個遊戲時，卡片顯示該遊戲的精靈圖。點卡片看完整資料，含每個遊戲的所有精靈圖 |

兩頁右上角都有 **中文 / EN** 按鈕：切換頁面文字、欄位與數值名稱、抗性、科別、種類、角色、變體。wiki 本身的文字（怪物名、地點、咒文、說明）維持英文，資料內附日文名。會記住上次的選擇。
| `monsters/<名字>.json` | 一隻怪物：名字、日文、舊名、首次登場、來源連結、美術連結、`appears_in`（wiki 列出牠當敵人的每個遊戲），以及 `games`：頁面上每個數值表一筆，含 `game`、`variant`（Vicious、Malicious、型態……）、數值與精靈圖連結。頁面把一個遊戲分版本（NES 與重製版）時放在 `versions` 下 |
| `index.json` | 所有怪物：名字、檔案、首次登場、出場遊戲 |
| `index.csv` | 每隻怪物 × 遊戲 × 變體 × 版本一列，含主要數值：用試算表打開即可排序比較 |

## 更新

```
python tools/reference/fetch_dq_monsters.py          # 抓資料並重做網頁
python tools/reference/make_dq_monster_html.py       # 只重做網頁
```
