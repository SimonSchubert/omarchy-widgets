# card-binder

A card binder for Pokemon TCG cards on the home screen, using the open
[TCGdex](https://tcgdex.dev) API for card data, pictures and prices (no key needed). Save several
card groups, add cards by name or by a pasted TCGdex card link/ID, choose which card the tile
shows, and let the tile auto-rotate through the group locally without extra network requests.

## What it shows

- **Tile** (`4x6`, minimum `3x5`): a "collection / Pokemon TCG" header, the selected card's
  picture, name, set and number, its Cardmarket average price from TCGdex, and the number of cards
  in the selected group.
- **Screen** (tap the tile):
  - **Card groups**: create local groups, switch between them, remove them with ✕. Groups live in
    the widget's saved state on the phone, not in a server or in `widget.owl`.
  - **Add a card**: search TCGdex by card name, or paste a TCGdex card link or ID (for example
    `https://api.tcgdex.net/v2/en/cards/swsh3-136` or `swsh3-136`); the card link/ID is pulled out of
    any surrounding text. Results show a thumbnail and card ID; tap **Add** to save the card to the
    current group or without a group.
  - **The chosen card**: picture, name, set, number, rarity, illustrator and price.
  - **Card to show**: thumbnails of the cards in the current group and cards without a group. Tap
    a card to show it on the tile; remove cards with ✕.
  - **Auto-rotate cards**: Off, 30 sec, 1 min, 5 min or 15 min. When on, the tile cycles
    automatically through the cards of the selected group (the current group or the cards without
    a group). Only already loaded cards switch locally: no extra TCGdex requests, no shell
    commands and no packages. The local clock checks the interval every 30 seconds only while the
    widget page is visible.
  - **Group statistics**: card count, total value and average value of the cards in the selected
    group, computed from the TCGdex prices already loaded.
  - **Close** button.

**Limits:** up to 8 cards per group and up to 4 cards without a group, because each card is a
separate TCGdex request in the widget. The screen states this too.

## How to use it

1. Tap the widget to open its screen.
2. Create a group in **Card groups** (optional name) or use the group that is already current.
3. In **Add a card**, type a card name and tap **Search**, or paste a TCGdex card link/ID and tap
   **Search**. Choose **To current group** or **Without a group**, then tap **Add** on a result.
4. Pick the card to show in **Card to show**, or turn on **Auto-rotate cards** to let the tile
   cycle through the group automatically.

Cards removed with ✕ are taken out of the group; if the removed card was selected, the group
falls back to its first card. Adding the same card again just selects it instead of duplicating it.

## How it works

1. Card data comes from the open TCGdex API:
   - `https://api.tcgdex.net/v2/en/cards/<card ID>` returns the card's name, set, number, rarity,
     illustrator, image base and pricing;
   - `https://api.tcgdex.net/v2/en/cards?name=<query>` searches cards by name.
2. Only the fixed TCGdex host and paths go into `http(...)` URLs; card IDs and search text are
   passed through `enc()`. No other website is scraped or called.
3. Card pictures are the TCGdex assets (`assets.tcgdex.net/.../high.webp` and `.../low.webp`),
   resized and cached through wsrv.nl.
4. Prices are the Cardmarket average from TCGdex `pricing` (falling back to trend or low); totals
   and averages use the already loaded cards of the group.
5. Card pages are fetched every 15 minutes with a 15 second timeout while the home page is
   visible. The search request runs only when a query is submitted, and rotation is entirely local.

## Privacy and permissions

- No shell commands and no packages: nothing is installed or run on the Arch system.
- Network access through the launcher's `http(...)` source: only `api.tcgdex.net` for card data
  and search, and `wsrv.nl` for TCGdex card pictures.
- No tokens, personal paths, locations, usernames, list IDs or card IDs are hard-coded in
  `widget.owl`; saved groups and card IDs stay in the launcher's persisted state on the phone.
- TCGdex is an open card database; this widget is unofficial and not affiliated with The Pokemon
  Company, Nintendo, Creatures Inc. or GAME FREAK Inc.

## Languages

All user-visible text is in `strings { }` with an English set (`en`) and a Russian set (`ru`,
needs owl 16). The widget follows the phone's language and falls back to English where a language
has no set. Card names, set names and prices from TCGdex stay as they are served.

## License

MIT

---

# card-binder (по-русски)

Биндер карт Pokemon TCG на домашнем экране на основе открытого API
[TCGdex](https://tcgdex.dev): данные карт, картинки и цены без ключа. Можно сохранить несколько
групп карт, добавлять карты по названию или по вставленной ссылке/ID TCGdex, выбирать карту на
плитке и включить локальное автопереключение карт группы без лишних запросов.

**Что показывает:** на плитке 4x6 (минимум 3x5) — заголовок «коллекция / Pokemon TCG», картинка
выбранной карты, название, сет, номер, средняя цена Cardmarket из TCGdex и число карт в выбранной
группе. На экране: группы карт (создать, выбрать, удалить), добавление карты поиском по названию
или вставленной ссылкой/ID TCGdex (например, https://api.tcgdex.net/v2/en/cards/swsh3-136 или
swsh3-136; ссылка вытаскивается из окружающего текста), крупная карта с названием, сетом,
номером, редкостью, художником и ценой, выбор карты для плитки с удалением крестиком,
автопереключение карт (Выкл, 30 сек, 1 мин, 5 мин, 15 мин), статистика группы (число карт, общая
и средняя стоимость по уже загруженным ценам) и кнопка «Закрыть».

**Лимиты:** до 8 карт в группе и до 4 карт без группы — каждая карта это отдельный запрос к
TCGdex; это написано и в экране виджета.

**Как это работает:** данные берутся только из открытого TCGdex API:
`https://api.tcgdex.net/v2/en/cards/<ID>` для карты и
`https://api.tcgdex.net/v2/en/cards?name=<запрос>` для поиска. В URL подставляются только
фиксированные хосты и пути, ID и текст запроса передаются через `enc()`. Картинки — ассеты TCGdex
через wsrv.nl (high.webp и low.webp). Цены — средняя Cardmarket из `pricing` TCGdex (с запасным
вариантом trend или low). Карты обновляются раз в 15 минут, пока страница видна; поиск идёт
только по нажатию кнопки, автопереключение полностью локальное и не делает новых запросов.
Другие сайты не читаются.

**Приватность:** виджет не запускает команд оболочки и не требует пакетов Arch. Сеть используется
только для api.tcgdex.net (данные и поиск) и wsrv.nl (картинки TCGdex). В файле нет токенов,
путей, местоположения, имён пользователей, ID списков и карт — сохранённые группы и ID карт
хранятся в состоянии лаунчера на телефоне. Виджет неофициальный и не связан с The Pokemon
Company, Nintendo, Creatures Inc. и GAME FREAK Inc.

**Языки:** все надписи в `strings { }` с наборами `en` и `ru` (owl 16); язык следует языку
телефона, при отсутствии набора используется английский. Названия карт, сеты и цены приходят из
TCGdex как есть.

**Лицензия:** MIT.
