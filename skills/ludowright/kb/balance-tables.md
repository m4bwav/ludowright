# Balance tables: what to declare for ldw.py

Read this file when a balance or economy question can be answered by counting. It covers how to write the table `scripts/ldw.py` reads. The model decides what to measure and what the number means; the script does the arithmetic. JSON tables are an object with a `rows` list plus settings, or a bare list of rows. A CSV holds rows only, with a header line.

## ev: expected value of one roll or draw

Rows: `outcome`, `value`, `weight` (weights are relative and need not sum to 1).

```json
{"rows": [{"outcome": "miss", "value": 0, "weight": 1}, {"outcome": "hit", "value": 6, "weight": 2}, {"outcome": "crit", "value": 12, "weight": 1}]}
```

`ldw.py ev table.json` prints the EV, the standard deviation, the range and each outcome's probability. Use it for a loot roll, a damage roll, a card's average output, or a gamble the player chooses. Compare two options' EV *and* SD: equal EV with different spread is a risk choice, not a balance problem.

Spawn and loot tables: start each weight at a round number (1 in 10, 1 in 50), tune by play, and keep one table per level tier rather than one flat table for the game. Relative rarity is what players feel; the exact value matters less. [Yu Parts I, III]

## curve: cost curve over items

Rows: `name`, `cost`, and one numeric column per benefit attribute (damage, block, draw, duration...). `--attrs damage,block` picks the columns; otherwise every numeric column except `cost` is used.

`ldw.py curve cards.csv --tolerance 0.15` fits cost = intercept + sum(weight x attribute) by least squares and lists each item's fair cost. Items more than 15% off the fit are marked `UNDER-COSTED` (stronger than they cost) or `OVER-COSTED`. Treat a mark as a question, not a verdict: is the cost wrong, or does the item carry a benefit the columns miss (a synergy, a situational effect, a drawback)? An R2 under 0.5 says the columns miss what the costs price in. Fit within one comparable family (cards of one type, units of one tier); a fit across unlike things is meaningless. You need more items than attributes plus one. When items cost several resources, fold them into one cost with `--costs gold:1,wood:0.5` (each column's worth in the base currency, or a `"costs"` object in the JSON table); take the rates from the game's own exchange (a market, a conversion building, the income per turn of each), say where they came from, and re-fit with a second set of rates to see whether the outliers hold.

## economy: sources, sinks, net flow

Rows: `resource`, `kind` (`source`, `sink` or `start`), `name`, `amount` per period, optional `uses` (how many times a period). Settings: `periods` (default 10) and `caps` (`{"gold": 999}`).

```json
{"periods": 20, "caps": {"energy": 10},
 "rows": [{"resource": "gold", "kind": "source", "name": "mine", "amount": 5},
          {"resource": "gold", "kind": "sink", "name": "upkeep", "amount": 2},
          {"resource": "food", "kind": "start", "amount": 10},
          {"resource": "food", "kind": "sink", "name": "colonists eat", "amount": 3}]}
```

Flags: `LEAK` (net positive with no cap: the resource stops mattering), `CAP` (when the cap is reached), `DRAIN` (the period it runs out), `NO-SINK`, `NO-SOURCE`. A period is whatever the game's clock is: a turn, a day, a run. Declare the amounts the *typical* player gets under a named policy (`"policy": "builds one mine a turn"`); a different policy is a second table.

## craft: crafting economy

Keys: `multipliers` (`name`, `factor`, `max_stacks`; leave `max_stacks` out when nothing caps it), `gather` (`name`, `per_session`; leave it out when nothing limits it), `stock` (`name`, `sinks`, a list such as spoilage, overuse, consumed on use). Optional `max_power` (largest combined multiplier allowed) and `max_gather` (default 3 a session).

```json
{"max_power": 4,
 "multipliers": [{"name": "double dice", "factor": 2, "max_stacks": 1}],
 "gather": [{"name": "forage", "per_session": 3}],
 "stock": [{"name": "herbs", "sinks": ["spoilage"]}]}
```

Flags: `UNCAPPED-STACK` (a multiplier above 1 that stacks without limit), `POWER-SPIKE` (capped stacks multiply past `max_power`), `NO-GATHER-CAP`, `HIGH-CADENCE` (more gathers a session than `max_gather`), `NO-SINK` (stock that only piles up). [Dalagrath, Herbalism & Alchemy p. 2, 5, 6]

## dot: damage over time

Keys: `resist` (chance to shake the effect off on a tick), `damage` (per failed tick), optional `penalty` (resist chance lost after each failed tick), `min_resist` (resist floor), `interval` (time per tick), `max_ticks` (natural end), `window` (ticks for the escape check, default 3) and `floor` (least escape chance within the window, default 0.5). Each tick rolls resist first: success ends it, failure deals damage.

```json
{"resist": 0.3, "penalty": 0.1, "damage": 2, "max_ticks": 3}
```

Reports expected ticks, expected damage and time, and the escape chance within the window. Flags: `NO-EXIT` (resist falls to zero with no `max_ticks`), `TRAPPED` (escape within the window under `floor`). [Poisons p. 2]

## sim: Monte Carlo

Settings: `model` (`draw`, `walk` or `deck`), `steps`, optional `target` (walk), `hand` (deck, default 5), `threshold`. `--runs` (default 10,000) and `--seed` (default 1) make runs repeatable.

- `draw`: each step draws one row by `weight` and adds its `value`. Totals over N steps: damage over a fight, loot over a run.
- `walk`: the same, stopping when the total reaches `target`. It reports steps to target: turns to kill, turns to afford a building.
- `deck`: rows are cards with `count` and `value`. Each step draws `hand` cards without replacement, reshuffling the discard when the draw pile runs out. It reports value per run and how often each card is seen.

Report the spread (p05, p50, p95), not only the mean, and name the policy the table assumes. A sim with a fixed deck and no enemy model says nothing about interaction. Say so in the finding.

## ramp: difficulty ramps

One ramp per row, under `ramps` (or `rows`, or a bare list). A formula ramp has `base` and either `factor` (multiplied each step) or `add` (added each step), optional `floor` and `cap`, `per` (what a step is: a point, a wave, a frame) and `step_seconds` (to print time), and `steps` (default 100; `--steps` overrides). A table ramp has `values`: a list or a `{step: value}` map. A CSV is either formula rows or `name,step,value` rows.

```json
{"ramps": [{"name": "spawn interval", "base": 3, "factor": 0.94, "floor": 0.6, "per": "point"},
           {"name": "fall speed", "base": 4, "add": 0.009, "per": "frame", "steps": 3600, "step_seconds": 0.0166667}]}
```

It prints the value at steps 0, 1, 5, 10, 25, 50, 100 and up (plus the step where it flattens and the one before), and last/first. Flags: `UNCAPPED` (past 3x with no cap, or under 1/3 with no floor, within the steps checked: the late game outruns the player), `FLOOR@n` and `CAP@n` (the first step at the bound; a table: where it stops changing), `FLAT-EARLY` (flattens in under 5 steps, or no change over the first 5: the ramp is barely felt, or the opening drags). The floor step is exact maths; a game that rounds its values may floor a step sooner. Say which way you read it.

## stop: stop or continue

For a loop where options arrive one at a time, settling on one ends the run, and moving on costs something the payoff depends on (hull, crew, time, health). `option` is a weighted table of one attribute's quality; an option is the sum of `attributes` draws. `condition` is the starting value (default 100) and `attrition` a weighted table of what each move costs (negative values). The payoff is the option's value times condition over its start; condition 0 ends the run with nothing. `noisy: true` makes the player see each attribute only with chance condition over start, reading the rest as the average: damage blinds as well as weakens. `steps` caps the options seen.

```json
{"steps": 12, "attributes": 5, "noisy": true,
 "option": [{"weight": 2, "value": 100}, {"weight": 3, "value": 50}, {"weight": 5, "value": 0}],
 "attrition": [{"weight": 2, "value": 0}, {"weight": 6, "value": -8}, {"weight": 2, "value": -25}]}
```

It scores 21 fixed thresholds (settle on the first option seen at or above it) over seeded runs and prints the best threshold, its EV and mean stop step, the EV of settling on the first option, and the hindsight best (an upper bound no policy reaches). Fixed thresholds are a lower bound on the best policy; a falling threshold can do a little better. Flags: `FIRST-IS-BEST` (settling at once is within 5% of the best: moving on is never worth it), `NEVER-STOP` (the best policy waits to 90% of the cap: attrition is too weak to force a call), `NO-COST` (no move costs anything: waiting is free), `FLAT` (every threshold within 5%: the choice does not matter), else `TENSE`. Run once with `noisy` off and once on: the gap is what clear information is worth, which prices a scan or probe item.

## director: event schedules

For a game that throws events at the player over time (raids, storms, visitors). `comps` are independent clocks; each has a `category` and a `kind`: `onoff` (`start_day`, `on_days`, `off_days`, `count` [lo, hi] per window, `min_spacing`), `mtb` (`mtb_days` mean gap, optional `choices` of weighted categories) or `once` (`day`). `threats` names the threat categories (default: names containing "threat"). Optional: `grace` (a threat before it is flagged), `breather` (shortest acceptable longest gap, default 3 days), `clump_window` (default 1 day), `points` and `budget` ([[day, factor], ...] piecewise linear), and `adapt` (`start`, `per_day`, `loss_chance` per threat, `loss`, `min`, `max`, `curve` [[counter, factor], ...]).

```json
{"threats": ["big_threat"], "grace": 10, "points": 100, "budget": [[0, 0.7], [40, 1]],
 "comps": [{"category": "big_threat", "kind": "onoff", "start_day": 10, "on_days": 5, "off_days": 6, "count": [1, 2], "min_spacing": 2},
           {"category": "visitor", "kind": "mtb", "mtb_days": 5, "start_day": 4}],
 "adapt": {"start": 0, "per_day": 1, "loss_chance": 0.2, "loss": 30, "min": -60, "max": 100, "curve": [[-30, 0.4], [0, 0.8], [180, 2]]}}
```

It prints events per category per 30 days, first threat (min and p50), the closest pair of threats, the longest gap and longest run of threat days (p50), clumps per run, and the budget at days 30, 60 and the end (p10, p50, p90). Flags: `NO-BREATHER`, `CLUMP` (one or more pairs inside the window per run), `EARLY-THREAT`, `RUNAWAY` (end budget over 3x start with no adapt ceiling), else `PACED`.

## backlog: events that play one at a time

<!-- harvestwright: sjrussell-longevitygame https://github.com/SJRussell/LongevityGame tier - 2026-12-15 -->
For events that last a while and play one after another (a quake, a storm, a stressor, a scripted bark) while the gap between arrivals shrinks or the events grow longer. `interval` is a ramp row as in `ramp`: the gap to the next arrival, read at the step it arrives in. `jitter` adds 0 to `jitter` to each gap. `events` are `name`, `duration` and `weight`; `duration_scale` is a ramp row (default 1) read when an event starts. `step_length` is the time one step lasts (default 1), `steps` the steps checked, `first` the time of the first arrival, and `queue_cap` drops an event that arrives with that many already waiting.

```json
{"steps": 60, "step_length": 1, "first": 2, "jitter": 1,
 "interval": {"base": 6, "factor": 0.97, "floor": 2},
 "duration_scale": {"base": 1, "add": 0.01},
 "events": [{"name": "tremor", "duration": 2}, {"name": "quake", "duration": 5, "weight": 0.5}]}
```

Per step it prints the mean gap, the mean duration, utilization (mean duration over mean gap) and, over seeded runs, the busy share, the events waiting at the end of the step and the mean wait before an event starts. Flags: `SATURATED@n` (utilization reaches 1: from that step the line only grows, the player never gets a quiet moment, and a shown list of incoming events turns into a backlog of old news), `NO-CALM@n` (from step n to the end every step is busy 95% of the time or more), `DROPS` (the cap dropped events), else `PACED`. Each ramp alone passes `ramp`; the fault is where they cross. Fixes: keep the gap's floor above the late mean duration, stop the duration growing, cap the line and show what was dropped, or let events overlap and add their force. In one small browser game utilization crossed 1 at step 22 of the 100 its win needs; from step 27 the shaking never stopped, and by step 80 about 9 events waited, the newest about 19 s behind. [harvest: a three.js survival minigame, 2026-12-15; one game, read for method]

## mood: stacked modifiers and a break line

`base`, `rise_per_hour`, `fall_per_hour`, `threshold`, optional `range` (default [0, 100]), `start`, `bands` (name to offset below the threshold) and `oscillate_per_day` (default 1). `events`: `name`, `effect`, `duration_h`, `rate_per_day`, `stack_limit` (omit for none), `stack_mult` (default 1).

```json
{"base": 50, "rise_per_hour": 6, "fall_per_hour": 4, "threshold": 35, "bands": {"minor": 0, "major": 10, "extreme": 20},
 "events": [{"name": "cold meal", "effect": -3, "duration_h": 24, "rate_per_day": 8, "stack_limit": 3, "stack_mult": 0.5}]}
```

It prints mood p05, p50 and p95, the share of hours below the threshold and per band, crossings per day and the peak copies of each event. Flags: `SPIKE` (rise equals fall and is a quarter of the range or more: mood tracks events instantly), `UNCAPPED` (an event with no limit piled past 5 copies), `NEVER-BREAKS`, `ALWAYS-BREAKS` (below the line over half the time), `OSCILLATES`, else `STEADY`.

## grammar: text and name grammars

`rules`: `lhs`, `rhs` (text with `[symbol]` references), optional `p` (weight, default 1), `if` (comma-separated `key==v`, `key!=v`, `key>n`, `key<n`, `>=`, `<=`; a missing key fails all but `!=`) and `priority` (the highest applicable tier wins). `lists`: symbol to a word list. Pass facts with `--const KEY=VAL`.

```json
{"rules": [{"lhs": "r_name", "rhs": "[syl][syl]", "p": 12}, {"lhs": "r_name", "rhs": "[town] [union]", "p": 4}],
 "lists": {"syl": ["ka", "ro", "mi"], "town": ["Ashgate"], "union": ["League", "Pact"]}}
```

It prints undefined, unreachable, dead (no rule applies under the facts) and recursive symbols, the combination count, the unique share of N seeded samples, expected against seen share per root alternative, and the most repeated outputs. Flags: `UNDEFINED`, `UNREACHABLE`, `DEAD-UNDER`, `RECURSIVE`, `LOW-VARIETY` (unique share under 0.8), else `CLEAN`. Exits 1 on `UNDEFINED` or `DEAD-UNDER`.

## growth: deck size across a run

`start`, `band` (`per_stage`, `end_low`, `end_high`, `ceiling`), `stages` (each with `adds` and `removals` as source-to-count maps), optional `resource` (`name`, `hand`, `deck`, `cards` with `copies`, `produce`, `consume`; optional `cap`, `refill` per turn, `start`, `turns`). It prints size per stage against the target. Flags: `BLOAT` (past the ceiling), `OFF-BAND` (end outside the band), `NO-THIN` (adds but no removal source), `STARVED` (made under 0.8 of spent per hand), `FLOODED` (over 1.5, or nothing spends it), `WASTED` (with a `cap`: over a tenth of what was gained spilled past the cap in a turn-by-turn run, as when a reload at full ammo is lost), else `ON-BAND`.

## quota: payments with countdowns

`payments` (`amount`, `periods`, optional `name`; a realistic ladder roughly doubles then grows by half while the window stretches a period or so, e.g. 20/5, 45/5, 90/6, 140/6, 210/7, not tripling each time) and `income`, a ramp row as in `ramp` (base with factor or add, or `values`). Per payment it prints the required income per period, the expected income over its window and slack (expected over amount). Flags: `TIGHT` (slack under 1), `LOOSE` (over 2 for three payments in a row), `CLIFF` (required rate more than doubles), else `PACED`.

## counters: threats against answers

<!-- harvestwright: 1y66rh1-play https://github.com/kevintngo/cinderwatch tier - 2026-11-28 -->
`options` (`name`, `cost`) and `threats` (`name`, `hp`, optional `weight` for how common it is, and `values`: effective damage per second from each option, 0 or missing when it cannot hit). Fill `values` after armour, reach and immunity windows; the script only counts. Per threat it prints the number of answers, seconds to kill per option and the cheapest answer by cost times seconds; per option the weighted share of threats where it is cheapest and where it is within `--near` (0.25) of the cheapest. Flags: `UNCOUNTERED` (nothing hits a threat; exit 1), `SINGLE-ANSWER`, `DOMINANT` (cheapest for `--dominant`, 0.7, of weighted threats), `DEAD-OPTION` (never cheapest, never near; it may carry a benefit the columns miss, such as splash or a slow, so check before cutting), else `MIXED`.

## ladder: bank or go deeper

<!-- harvestwright: kevintngo-lumenwake https://github.com/kevintngo/lumenwake tier - 2026-11-28 -->
`rewards` (a list per step, or `first`, `growth`, `steps`), `keep` (share of the haul kept on a bust, default 0), `safe_steps` (opening steps that cannot bust), optional `survival` (chance to clear each risky step: a list, or `start` and `decay`). Per step it prints the haul so far, the break-even survival (haul x (1 - keep) over that plus the next reward) and the value of banking there; then the best stop, exact by backward induction. Flags: `NEVER-STOP` (survival stays above break-even to the end), `FIRST-IS-BEST` (below it at the first risky step), `NO-STAKE` (keep is 1), `CLIFF@n` (break-even jumps over 0.2 in one step), else `TENSE@n`, the step where the curves cross. A mild penalty moves the tension to the difficulty ramp: say which of the two is meant to stop the player.

## telegraph: dodge windows

<!-- harvestwright: kevintngo-procedural-rpg https://github.com/kevintngo/procedural-rpg tier - 2026-11-28 -->
`speed` (player units per second), optional `reaction` (seconds, default 0.25, an assumption to state), `attacks` (`name`, `lead` seconds from mark to damage, `r` for a circle or `w` for a lane width, optional `start`, the distance from the centre or centre line, default 0) and optional `multipliers` (groups such as rank or difficulty, each label with `lead` and `reach` factors; every combination is checked). Need is reaction plus exit distance over speed; slack is lead minus need. Flags per row: `NO_WINDOW` (slack under 0), `TIGHT` (under 0.15 s), `LOOSE` (lead over 3 times the need). A `NO_WINDOW` from the centre can be fair when an earlier pose warns and the player cannot stand there: rerun with `start`.

## timers: countdowns shown and changeable

<!-- harvestwright: lo-ldw-timers ai-docs/sources/local/wildfrost.md (harvest-local) tier A 2026-12-02 -->
`timers` (`name`, `turns`, `shown` true or false) and `levers` (`name`, `targets` a list of timer names or `*`, then `delta` turns added, negative to hasten, `pause` ticks frozen, or `cancel` true). Checks rule 44 in balance-and-economy.md: a threat the player can read and act on. Flags per timer: `HIDDEN` (`shown` false), `UNSTATED` (no `shown`: the docs never say the count is on screen; settle it in the UI spec), `NO-LEVER` (nothing delays, pauses or cancels it), `ONLY-HASTEN` (plays only shorten it). Exit 1 on any flag. A pause reads better than added turns; a cancel ends the clock, not the threat's cost.

## xp-budget: XP faucets against the level curve

<!-- harvestwright: xp-budget-closure local:design/classes.json tier A 2026-11-28 -->
`steps` (XP from each level to the next) or `formula` (cumulative XP to reach level `L`, with `max_level`), `faucets` (`name`, `count`, `xp` as a number or per case, `rate` as a share or per case, default 1) and optional `target_levels` `[lo, hi]`. Cases are `best`, `typical` and `weak`. Per case it prints the total XP, the landing level, XP over that level and XP to the next; then the spread in levels. Flags: `OFF-BAND@case` (outside the target band, exit 1), `AT-CAP@case` (XP past the top level is wasted).
## beatmap: first-hour beat table

<!-- harvestwright: hour-of-play-beat-map local:design/quests.json tier A 2026-11-28 -->
`rows` (`minutes` as "a to b", `beat` in one line, `ids` the content that delivers it, optional `new` naming the new element) and optional `content` (known ids; or pass `--content FILE`, a JSON list or one id per line). Flags: `GAP@m` (minutes no row covers), `OVERLAP@m`, `NO-IDS@n`, `UNKNOWN-ID x`, `LONG@n` (over `--long` minutes, default 10, with no new element), `OVER-HOUR` (ends past `--hour`, default 60). Exit 1 on a gap or an unknown id. Minutes are estimates until a recorded first session calibrates them.
## names: invented names against a denylist

<!-- harvestwright: name-denylist-edit-distance local:design/*.json tier B 2026-11-28 -->
`names` (a list, or kinds such as `npc`, `place`, `item` each with a list), `deny` (lines of names that must not be used: other worlds, trademarks, names dropped earlier; `--deny FILE` adds a text file, one or more per line, `#` comments), optional `allow` (plain words looked at by hand and kept). Every word of every name is compared: `EXACT` for a word on the list (words of `--min-len`, 4, letters or more), `NEAR` for a word one insertion, deletion or swap of a letter from a listed word of `--near-min`, 5, letters or more, and `DUPLICATE` for a whole name used twice across kinds. Exit 1 on any row. Short words match exactly only, since one letter off a four-letter word hits half the dictionary. Kept proper nouns of your own world go in `allow`.

Related: builds on [balance-and-economy.md](balance-and-economy.md); see also [uncertainty.md](uncertainty.md), [systems-and-loops.md](systems-and-loops.md), [review-rubric.md](review-rubric.md)
