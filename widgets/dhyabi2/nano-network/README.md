# nano network

The Nano (XNO) network as a public node sees it, refreshed in place:

- **blocks confirmed**: the node's cemented block count, with how many were added since the last read (every 30 s).
- **backlog**: blocks the node has received but not yet confirmed (`count - cemented`), with a short chart.
- **reps online**: representatives the node currently hears voting.
- **quorum**: the fewest of those representatives whose voting weight together reaches the quorum the node reports. Nano has no miners: a block is final once representatives holding 67% of the online voting weight have voted for it.
- **online weight**: the voting weight online, in XNO.

All data comes from four GET requests to the public RPC proxy at `nanoslo.0x.no` (`block_count` every 30 s, `confirmation_quorum`, `representatives_online` and `representatives` (their weights) every 10 min). No key, no packages, no shell. Tapping the tile opens the Nanexplorer block explorer.

MIT licence.
