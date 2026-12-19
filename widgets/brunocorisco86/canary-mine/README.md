# Canary Mine

A minimalist Bitcoin canary monitor widget for Omalauncher.

On the home screen, it stays discreet: no widget name, no address, and no balances — just a centered **8-bit pixel-art icon** whose sprite reflects the address status and **3 minimal indicator dots** (**Funds · Public key · Outgoing movement**).

Tap the tile to open the full-screen view with full diagnostics, masked address controls, icon selector, and recent transactions.

## Features

- **3 canary checks** powered by the public [mempool.space](https://mempool.space) API:
  - **Funds**: confirmed balance + pending mempool delta (in BTC, sats, and USD estimate).
  - **Public key exposure**: detects whether the address has ever spent outputs (`spent_txo_count > 0` or pending outgoing tx) or uses Taproot (`bc1p...`).
  - **Recent outgoing movement**: flags pending mempool spends or outgoing transactions inside your chosen window (`7d`, `30d`, `90d`, or `365d`).
- **Discreet home tile**:
  - Green (`INTACT`): funded, no recent outgoing movement, public key hidden.
  - Yellow (`EXPOSED`): funded and quiet recently, but public key is exposed.
  - Red (`ALERT`): empty balance, pending outgoing tx, or recent outgoing movement.
  - Muted (`IDLE`): loading or offline.
- **6 selectable 8-bit icon sets** (each with 4 unique state sprites):
  - Canary, Egg, Lantern, Flame, Shield, Crystal.
- **Privacy on full screen**:
  - Address is **masked by default** (`bc1qpmu4••••••••••••r2tqyf`) with a **Show / Hide** toggle, **Copy**, and **mempool.space** link.
  - Change and persist any Bitcoin address (`1...`, `3...`, `bc1...`) right in the full-screen view.
- **Battery-friendly polling**:
  - `info` (~220 B): every `1h` (~24 requests/day).
  - `txs` (~100 KB): every `24h`, or immediately when `tx_count` changes.
  - `price` (~80 B): every `6h` (4 requests/day).
  - `clock`: every `1h` (no per-minute wakeups, no continuous animation loop).
- **No Linux required**: pure native Android HTTP sources (`requires { pacman: [] }`).
- **Bilingual**: English (`en`) and Portuguese (`pt`).

## Permissions & Network

- Queries `https://mempool.space/api/address/<addr>`, `/txs`, and `/api/v1/prices` directly from Android.
- No API keys, no tokens, no private keys, and no personal data stored.
