# CYPHER.DRAW (`cypher-draw`)

A cypherpunk retro party raffle & Secret Santa drawer for **Omalauncher**, featuring **dot-matrix pyrotechnics** and zero-dependency offline execution.

## Features
- **Draw without repetition:** Each participant is drawn once per round (`SYS.ROUND_N`) until everyone has been picked.
- **Dot-matrix pyrotechnics:** Snapped LED-grid fireworks burst on every draw and run a continuous celebration show when all participants are drawn.
- **Batch input & persistence:** Add multiple names separated by commas (with automatic deduplication); participants, remaining pool, and round state persist across restarts.
- **Safe mid-round reset:** Resetting mid-round requires explicit confirmation (`ABORT_ROUND?`), while completing a round unlocks a primary reset button for the next round.
- **Bilingual (`en` / `pt`):** Automatically adapts to the phone's language.
- **100% Offline:** Pure OWL app — no Linux packages or network access required.

## Usage
1. Type one or more names separated by commas (e.g., `Ana, Bruno, Carla`) and tap `+`.
2. Tap **`[ DRAW_NEXT ]`** / **`[ SORTEAR ]`** to pick a participant with a dot-matrix burst.
3. When everyone has been drawn, enjoy the pyrotechnic finale and tap **`[ RESET // ROUND_N+1 ]`** to start a new round.
