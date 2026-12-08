# Co-op sessions

<!-- harvestwright: five-keeps https://fivekeeps.com/ tier A 2026-12-08 -->

Answers: how players get into a shared match, when it starts and moves on, what happens to a player who drops or goes down, and what the party must agree on. Load for a co-op or small-party online design or review: lobby, matchmaking, ready-up, bots in empty seats, revive, rejoin, party votes.

Source for every item: the public version history and menu text of Five Keeps, a browser co-op wave defence for one to four players, 25 releases in its first 38 days (2026-10-24 to 2026-12-01), read 2026-12-08. One game, the maker's own account of what changed, read and not played. "Changed" marks a rule that replaced an earlier design in the live game. No item comes with a measured result. Release numbers are in brackets.

## Principles

1. Three doors into one lobby: a match with strangers, a private room joined by a short code or an invite link, and solo. All three pass through the same lobby, and the role is picked there, not on the way in. [v0.1, v0.3, v0.22]
2. Start when every player is ready, the host included, and name who the lobby is waiting for. Changed: the public queue first counted down and could start without a slow player, and a private room had a host Start button. Both went. [v0.19]
3. The same on the way out: the results screen waits for everyone and names who it waits for. No timer moves the party on. [v0.15]
4. What changes the match for all needs the party: restart and replay are votes, shown with who asked and how the vote stands. Leaving and reloading stay one player's own choice. [v0.8, v0.16]
5. In a small population a queue pick is a preference, not a filter, because every choice on the queue (campaign, level) splits the pool. Changed: search on the exact pick for about ten seconds, then join any room that is waiting, and tell the player where they landed and why. Solo and private rooms keep the exact pick. Difficulty stayed a hard split. [v0.17, v0.23]
6. Empty seats hold bots. Every new lobby starts with one bot, bots fill the rest in every mode, and a new game seats the last game's bots on the same roles. A filled seat wears its role's colour, and a player changes role by clicking their own seat. Extends [balance-and-economy.md](balance-and-economy.md) 30. [v0.6, v0.8, v0.22, v0.23, v0.24]
7. Hold the seat of a player who drops. A reload or a lost connection goes straight back to the same place, the main menu offers the held match above a new game, and starting something else asks first. Friends may join a match in progress. A new client version loads between matches, never during one. [v0.1, v0.7, v0.17, v0.24]
8. Downed is a state with two ways out: a teammate's short hold (about a second at launch) or standing up alone after a countdown (20 seconds at launch). With the second, a player with no teammate near is not out for the rest of the level. [v0.1]
9. A downed state needs three readouts, and this game added each one after launch: the downed player's countdown, large; a marker over the downed hero that teammates see from far away; a prompt and a progress bar for the reviver. [v0.5, v0.7, v0.17]
10. Ally bot manners: revive people before bots, do not run into the crowd to lift another bot, fall back when badly hurt, leave pickups until the fight is over, and give only advice the party can act on (things this level has, roles someone is playing). A bot remark with no visible cause was patched out. See [game-ai-for-designers.md](game-ai-for-designers.md). [v0.6, v0.21, v0.22, v0.23]
11. Scale the boss to the party: tougher the more players there are, so a solo run can still win, and the first level's boss falls to the basic build at any party size. [v0.11, v0.21]
12. A shared purse needs a shared readout. The party has one gold pool. A bar shows how much of the level's gold is still kept, the buy menu shows what a purchase takes off it, and the level's stars count gold kept, so the buyer sees the cost to the party before spending. [v0.1, v0.4, v0.23]
13. Wave timing the party controls: a fixed calm before the first wave (45 seconds) and a call-early button that pays a bonus between waves and nothing before the first. Our reading: a bonus for skipping the opening calm would be free gold. [v0.4, v0.12]
14. Short levels with acts replaced one long count. Changed: one map of 25 waves became five levels (six, seven and ten waves where the notes give a count), the last in four named acts, and a final level now ends when its last boss falls, with nothing left to mop up. [v0.1, v0.2, v0.22, v0.23, v0.24]
15. One new thing at a time, for the whole party: a new enemy kind gets a wave to itself before the next new kind, a first sighting stops the world once per run for every player, and two firsts that arrive together share one stop. Extends [levels-and-space.md](levels-and-space.md) 56. [v0.15, v0.16, v0.18]
16. First session: a new player starts on a set role beside a bot of a different role. Added later: a short solo prologue of two levels in which a bot teaches one basic at a time, at the normal difficulty only. [v0.10, v0.24]

Not known from this source: what happens to a player who never readies, whether ordinary waves scale with party size, how the combo counter on its screen works, and every number not given above.

## How to apply

1. Draw the session as states: menu, queue, lobby, match, downed, results, dropped. For each edge write who can trigger it and what every other player sees while it happens.
2. For each wait (ready, results, a vote) check that it names who is waited for. Then decide what the source leaves open: what happens when that player never answers (a nudge, then a bot takes the seat or the player returns to the menu). Mark it `needs-playtest`.
3. Count the queue's splits (modes times levels times difficulties) against the players expected to be searching at the same time. With fewer searchers than splits, make picks preferences with a timed fallback, and say where the player landed.
4. Run the one-player test ([balance-and-economy.md](balance-and-economy.md) 30) on every door: queue alone, host alone, solo.
5. Downed: list each way back with its time, and the three readouts. Play it solo on paper.
6. Drop test on paper: the tab closes mid-match. Where does the player land on return, how long is the seat held, and what did the party see meanwhile?
7. For a shared resource, check that a purchase shows its cost against the party's goal before it is made.

## Failure patterns

- A countdown starts the match or leaves the results while a player is still choosing.
- A host-only start, or a ready gate that does not say who is not ready.
- A hard-filtered queue in a small population: one long wait per pick, or an empty lobby.
- Revive by teammate only: a solo or last-standing player is out, or waits with no countdown.
- One player can restart, replay or advance for everyone.
- A dropped connection costs the seat, or an update reloads the game mid-match.
- Ally bots that die reviving each other, or call for things the party does not have.

Related: [game-ai-for-designers.md](game-ai-for-designers.md) (bots), [levels-and-space.md](levels-and-space.md) (waves, 55 and 56), [ux-and-the-brain.md](ux-and-the-brain.md) (onboarding), [rewards-and-loot.md](rewards-and-loot.md) 46 (co-op loot), rubric items R-89 and R-90. Phone layout, touch controls and network code are engine work: threewright-games for a browser game.
