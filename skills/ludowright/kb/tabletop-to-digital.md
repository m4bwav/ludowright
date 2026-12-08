# Tabletop rules on a screen

<!-- harvestwright: 1ydy11g https://www.reddit.com/r/aigamedev/comments/1ydy11g/im_a_pathfinder_tabletop_game_master_not_a/ tier - 2026-12-08 -->

Answers: how a published tabletop ruleset becomes a video game: what stands as the spec, what to build first, what the computer takes over from the table, and where a language model may sit. Load for a design or review of a digital adaptation of tabletop rules.

Sources: two posts by one maker (r/aigamedev 1ydy11g, 2026-12, and r/ClaudeCode 1xd0fxy, 2026-10) and their comments. The maker runs the tabletop game for a living, does not program and directs coding agents. The game is a turn-based tactics game on the Pathfinder 2e rules, unreleased, about 930 hours over seven months by the maker's count. Read, not played. A field report: no item has a measured result, and each item says whose claim it is.

## Principles

1. Name one rules reference as the spec (here the ruleset's public online archive). The agent reads a rule's entry before it builds the rule or asks about it, and the build is checked against the entry before it ships. [maker]
2. Reading is the first check and play is the second. Someone who knows the game from the table plays every change and catches what a reading of the text misses. Here that is the maker, after more than a thousand sessions run. Our reading: a team without that person needs one as a tester. [maker]
3. Every bug fixed leaves a test behind, a wrong rule included, so it cannot come back. [maker]
4. Start from the smallest toy on the table's own surface: the first save was a token that moves on a click, and the rules came after. See [production-and-scope.md](production-and-scope.md) 3. [maker]
5. Cut by level band, and cost the lowest level first. The post lists the core it runs (three actions a turn, a growing penalty for repeated attacks, four degrees of success, flanking, reactions), and the maker says level 1 alone is complicated. A commenter reads the plan as levels 1 to 8; the maker answers that the full 1 to 20 may not fit the time left, and puts the game at 15 to 20 percent done. Our reading: the first level carries the whole core, and later levels add content on top. [maker, post and a reply]
6. Count hand-made content early. Six maps existed after seven months, each started by the agent and revised by the maker several times, and the maker calls that too slow. See [production-and-scope.md](production-and-scope.md) 7. [maker, a reply]
7. The table puts up with waiting and bookkeeping that a screen does not. One viewer of the trailer asked for: a switch that turns the dice animation off; a combat log; one animation for an area effect, not its name over every target; minor enemies on the same initiative count moving together; an offer to recast the buffs a party casts every day. The maker says the first is an option and the log's lines open for details. [a commenter; the maker for the first two]
8. Rules, dice and numbers stay in code. A language model that plays an enemy or a narrator chooses from what code allows: [game-ai-for-designers.md](game-ai-for-designers.md) 42. [a second maker, in a comment]

Not known from these posts: the licence terms the ruleset is used under, how many rules are built or tested, and any player result.

## How to apply

Our reading of the items above, not steps the posts give.

1. Write the rule list: one row per rule with its reference entry, built or not, tested or not. A deliberate departure gets a row with its reason. An unwritten one is reported as a bug and corrected back ([ai-as-design-tool.md](ai-as-design-tool.md), Directing an AI builder, 4).
2. Pick the level band, list the core rules live at its lowest level, and cost that level before promising the range.
3. Walk one full round as the table plays it and mark every wait and every piece of bookkeeping: rolling, adding modifiers, tracking conditions, moving many identical figures, daily preparation. For each, say what the screen does: automate it, batch it, log it or offer to skip it.
4. Name the tester who knows the game from the table, and what they play after each change.

## Failure patterns

- A rule built from memory of the game, the designer's or the model's, with no entry read.
- A silent house rule: the build differs from the reference and nothing says it is on purpose.
- The table's pace copied to the screen: every die animated, every minor enemy moved alone, every daily buff recast by hand.

Related: [ai-as-design-tool.md](ai-as-design-tool.md) (Directing an AI builder), [playtesting.md](playtesting.md), [ux-and-the-brain.md](ux-and-the-brain.md), [uncertainty.md](uncertainty.md) (dice and odds). Feel of dice and hits goes to game-juice.
