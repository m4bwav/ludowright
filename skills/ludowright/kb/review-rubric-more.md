# Review rubric, part 2

Items R-53 to R-91 of [review-rubric.md](review-rubric.md), split out for size. Same use, same rules, same category slugs: walk every item after R-52. Item IDs are stable: never renumber, only append here.

### R-53 Authored, not built
- Look for: Cards, rewards, win paths or systems that the design doc or data tables define but no code applies (grep the code for each data id or effect key). Settle the stage first: in a prototype this is the to-do list, in a shipped game it is a broken promise.
- Breaks: Promises kept; the loop the design depends on
- Severity hint: in a game still being built, grade by what the gap blocks (a win condition or a core loop: major; flavour: note) and mark the finding `built: no` or `partial`; a gap that blocks the advertised win or core loop ranks above every flaw in what exists, other gaps rank after them; in a shipped or live game, `broken-promise`, major or critical
- Tool: none (a grep and a count)
- Sources: production.md; Lemarchand (vertical slice and scope); user correction 2026-10-29 (L-20261029-2)

### R-54 Generator needs consumables
- Look for: A level generator with no guaranteed start-to-exit path that needs no bombs, keys or tools, and no softlock test over many seeds.
- Breaks: Luck-independent wins; consumables as a real choice
- Severity hint: major when a run can be lost to layout alone; minor when only a resource is lost
- Tool: `ldw.py sim` over fixed seeds with a reachability check, or by hand on the generator rules
- Sources: procgen.md; Yu Part I

### R-55 Friction counted as difficulty
- Look for: Complaints that a game is too hard while common actions take many steps or buttons, controls lag, or ledge grace is missing. Count the steps per action before any enemy nerf.
- Breaks: Challenge that comes from the design, not the interface
- Severity hint: major when the friction sits on the core action
- Tool: by hand
- Sources: playtesting.md; Yu Parts I, III

### R-56 Signposted or dominant secrets
- Look for: Secrets marked by cracks, flashing or prompts; key items useful only at one lock; a hidden reward strong enough to become the standard route.
- Breaks: Discovery; build and route variety
- Severity hint: minor for signposting; major when the secret becomes the dominant strategy
- Tool: by hand
- Sources: levels-and-space.md; Yu Parts II, IV

### R-57 Seeded run not fixed by its seed
- Look for: Chest, crate or drop contents rolled when opened rather than at generation, in a game with daily, shared or replayed seeds.
- Breaks: Comparable seeded runs
- Severity hint: major for a daily or competitive seed mode; note otherwise
- Tool: grep the code for random calls inside open or pickup handlers
- Sources: procgen.md; Yu Part III

### R-58 Play tied to frame rate
- Look for: Speeds, cooldowns or timers counted per frame; a jump that goes higher or lower as the frame rate changes; no cap on the frame delta after a hitch, load or tab switch, so the simulation leaps.
- Breaks: The same game on every machine; fair timing
- Severity hint: major when it changes jump arcs or competitive timing; minor otherwise
- Tool: grep the update code for per-frame steps not scaled by delta time; by hand at two frame-rate caps
- Sources: feel-handoff.md; Gregory, Game Engine Architecture 2e (2014), sec. 7.5.2, 7.5.5

### R-59 Raw input reaches gameplay
- Look for: No rebinding; bindings to physical keys rather than named actions; no stick dead zone, or one far wider than needed; one button with two clashing uses and no rule for which wins.
- Breaks: Controls that answer what the player meant; access for other layouts and devices
- Severity hint: major when the clash or drift sits on the core action; minor for missing rebinding alone
- Tool: by hand on the input code and the binding list
- Sources: ux-and-the-brain.md; Gregory, Game Engine Architecture 2e (2014), sec. 8.5.1 to 8.5.3

### R-60 Physics players cannot plan around
- Look for: Core-loop outcomes decided by a physics result that is neither readable nor repeatable; no way back from a flipped, stuck or wedged state; AI that cannot path around objects that move.
- Breaks: Skill over chaos; recoverable failure
- Severity hint: major when the core loop depends on it; note when physics is only for show
- Tool: by hand, repeating the same action several times
- Sources: feel-handoff.md; Gregory, Game Engine Architecture 2e (2014), sec. 12.1.2, 12.1.3

### R-61 Objective welded to one level
- Look for: Objectives written into one map's code, so reordering, moving or cutting content means a code change rather than a data edit.
- Breaks: Cheap iteration on structure; scope cuts late in production
- Severity hint: minor; major when a planned cut or reorder is blocked by it
- Tool: grep the objective code for level names or scene ids
- Sources: production-and-scope.md; Gregory, Game Engine Architecture 2e (2014), sec. 14.1.2, 14.1.3

### R-62 Learning game that does not teach
- Look for: In a learning game, no mechanic named as the one that teaches or the one that measures; modes not labelled teach or test; a goal with an empty cell in its alignment row (activity, assessment, scoring) or no event in play that exercises it; no pre-brief or debrief.
- Breaks: Alignment of play and learning goal
- Severity hint: major when a goal is tested but never taught; minor for a missing debrief. Category: broken-promise
- Tool: by hand, one alignment row per goal (learning-games.md)
- Sources: learning-games.md; Kapp fieldbook ch. 2-4; Plass GDC 2012; Mangos and Ferraro ch. 3

### R-63 Reward shell
- Look for: Remove every point, badge and coin: would play continue? Pointsification, badge inflation (a badge earned in under a minute or many times a session), chocolate-covered broccoli. For child players, any variable-ratio reward, scarcity or countdown timer, or streak prompt.
- Breaks: Intrinsic motivation; ethical design for children
- Severity hint: major for a child-facing manipulative schedule; minor otherwise. Category: progression
- Tool: by hand
- Sources: learning-games.md; Chou ch. 2-3, 14; Kim et al. ch. 9

### R-64 Experience phase with no pull
- Look for: Walk discovery, onboarding, scaffolding and endgame; flag a phase with no stated reason to play, most often an endgame with nothing left once the main journey ends.
- Breaks: A reason to play on day one and day 100
- Severity hint: major for a live or long game; note for a short one-shot. Category: pacing
- Tool: by hand
- Sources: learning-games.md; Chou ch. 3

### R-65 One viable opening
- Look for: Of the early strategy families (for example rush, defend, build, mixed), fewer than several are viable, or one beats all others.
- Breaks: Meaningful early choice
- Severity hint: major when it settles the opening for all players. Category: dominant-strategy
- Tool: sim, each family against the others (design-drills.md 5)
- Sources: design-drills.md; Lockhart and Lang ch. 6

### R-66 Avoidable access barrier
- Look for: Information carried by colour or sound alone; text or key elements below WCAG 2.2 contrast (4.5:1 text, 3:1 large text and UI parts); flashing above three per second; required fast reflexes or drags with no option; things to remember that cannot be found again. Keep intended challenge apart from avoidable noise.
- Breaks: Players excluded by accident, not by design
- Severity hint: major when a group cannot finish; minor otherwise. State who the game excludes on purpose. Category: clarity
- Tool: by hand; simulate colour blindness, sound off, one hand
- Sources: ux-and-the-brain.md; WCAG 2.2 (1.4.3, 1.4.11, 2.3.1); Lockhart and Lang ch. 1

### R-67 No escape valve
- Look for: In a multiplayer or shared-world design, one player's action can remove other players' options with no route elsewhere (a blockade, a destroyed shared resource, a locked map). Kingmaking is uncertainty.md 19; this item is about being trapped, not about who wins.
- Breaks: Every player keeps a meaningful move
- Severity hint: major when a trapped player must sit out; minor when the trap is brief. Category: dead-choice
- Tool: by hand
- Sources: worldbuilding-and-lore.md; Robbins, Microscope p. 63, 72 (book rule, unverified)

### R-68 Optional authority favours the loud
- Look for: In co-op, social or co-creation play, quiet players contribute only by opting in (a free-for-all suggestion phase, a vote anyone may skip), so dominant players set every outcome. Prefer a turn where each player must add something alone.
- Breaks: Every player shapes the game
- Severity hint: minor; major when the design's promise is shared authorship. Category: broken-promise
- Tool: by hand; watch who speaks in a playtest
- Sources: worldbuilding-and-lore.md; Robbins, Microscope p. 73 (book rule, unverified)

### R-69 Knocked out early
- Look for: A rule that can leave a player with no real path to victory in the first third, or a zombie seat (mathematically out, still taking turns). By the end of the opening each player should be able to name a concrete route to win.
- Breaks: Belief in a chance to win until the end
- Severity hint: major; note in games under about 30 minutes. Category: uncertainty
- Tool: sim (walk), share of runs where a seat is out before a third of the turns
- Sources: uncertainty.md; Selinker (ed.), Kobold Guide to Board Game Design, 2011, ch. 1.3 p. 23-24, ch. 3.3 p. 99

### R-70 Endless endgame
- Look for: Once a leader pushes for the win, nothing ends the game in bounded turns; or a play loop (cards picked back up, a recycled pile) can repeat forever under good play.
- Breaks: A finite, tense last act
- Severity hint: major; critical if a normal game can stall. Category: pacing
- Tool: sim (walk) with a turn cap; `reached` below 100% is the no-end share
- Sources: Selinker ch. 1.3 p. 26; Parlett, Penguin Book of Card Games, ch. 18, ch. 21

### R-71 Kingchooser
- Look for: A rule that forces a player with no stake to pick the winner (worst), rewards a losing player for throwing the game (kingmaker), or lets them take the win from one player with a targeted card (kingbreaker, mildest). Fix the last with a random shared hazard.
- Breaks: The best player wins
- Severity hint: major for a kingchooser, minor for a kingbreaker. Category: uncertainty
- Tool: by hand
- Sources: uncertainty.md 19; Selinker ch. 3.3 p. 99-100

### R-72 Forced reverse
- Look for: A penalty that takes away score, position or owned things where a lost turn, a slowdown or an optional spend would do the same job. Losses hurt more than equal gains.
- Breaks: Setbacks that keep players in the game
- Severity hint: minor; major when it is the main interaction. Category: balance
- Tool: by hand
- Sources: Selinker ch. 3.3 p. 102-103

### R-73 Featured content bypassed
- Look for: A dumb fixed rule (buy only one thing, hoard, ignore the headline cards) matches or beats play that uses the game's featured content.
- Breaks: The promise of the featured content
- Severity hint: major. Category: dominant-strategy
- Tool: sim with a greedy policy that ignores the feature, against the intended policy
- Sources: playtesting.md; Selinker ch. 3.1 p. 87-88

### R-74 Free rest
- Look for: Waiting or resting costs nothing, so players spend every burst resource in each fight and then rest; or every encounter is hard, so players cannot learn to ration.
- Breaks: Resource choices across a run
- Severity hint: major. Category: degenerate-loop
- Tool: by hand; fixes are easy fights that basic moves win and a foreseeable clock that punishes resting
- Sources: Baur, Kobold Guide to Gamemastering, p. 135-136

### R-75 Failable must-know
- Look for: A fact the critical path needs sits behind a check, roll or optional search that can fail with no fallback.
- Breaks: Progress the player can always reach
- Severity hint: major; critical if it blocks the win. Category: onboarding-gap
- Tool: by hand; trace each must-know fact to a source that cannot fail
- Sources: Baur p. 113-114

### R-76 Health sponge
- Look for: Difficulty raised by enemy health while damage stays flat, so fights get longer, not harder; steps too small to notice; health values with no legible classes.
- Breaks: Difficulty the player can feel
- Severity hint: minor; major when it is the main difficulty lever. Pair damage raises with telegraphs (R-78). Category: difficulty-spike
- Tool: sim (walk), turns to kill before and after
- Sources: balance-and-economy.md; Runehammer, ICRPG Core, p. 78, 87

### R-77 Identical retry
- Look for: A failed attempt can be repeated at the same odds with no cost and no progress, so play becomes a reroll loop.
- Breaks: Failure that moves the game on
- Severity hint: minor. Category: dead-choice
- Tool: by hand; fix by making the retry easier or costly
- Sources: Runehammer p. 12, 77

### R-78 Arbitrary death
- Look for: A loss or death the player had no chance to see or react to. Change the rule before, never the roll after.
- Breaks: Consequences that follow choices
- Severity hint: major. Category: uncertainty
- Tool: `ldw.py telegraph` for timed attacks with a ground mark, else by hand
- Sources: uncertainty.md; Macris, Arbiter of Worlds, ch. 2 sec. 14

### R-79 Expendable-piece AI
- Look for: All foes share one aggression profile and fight to the last; none retreats, routs or surrenders; foes act on facts they could not know.
- Breaks: Readable, believable opponents
- Severity hint: minor; major when it makes every fight an attrition grind. Category: ai-behaviour
- Tool: by hand
- Sources: game-ai-for-designers.md; Macris ch. 5 sec. 25

### R-80 No outcome preview before committing
- Look for: A targeted action (attack, spell, a card dragged onto a foe) whose result the player must work out by hand: no forecast while aiming of the damage after modifiers and block, and the target's health before and after.
- Breaks: Informed choice
- Severity hint: minor; major when the action can be lethal either way. Show the forecast where the dragged item does not cover it. Category: clarity
- Tool: by hand (aim at a target and look for the forecast)
- Sources: ux-and-the-brain.md; Hodent 11.2; seen in a web card battler, 2026

### R-81 Known ending as the stake
- Look for: The main quest asks players to prevent an outcome the game has already shown or told them happens (a prologue, a known history, a prophecy played straight).
- Breaks: Stakes the player can move
- Severity hint: minor; major when the whole campaign hinges on it. Fix: make the doom backdrop and put the stakes on why and how. Category: broken-promise
- Tool: by hand
- Sources: worldbuilding-and-lore.md; Robbins, Microscope Explorer p. 77

### R-82 Buff stack with no rules
- Look for: Buffs or modifiers whose combined result depends on pickup order, no way to remove one buff from the middle of a stack, or every buff sharing one duration so a refresh is undefined.
- Breaks: Predictable power
- Severity hint: minor; major when an enemy or trap is meant to strip one buff. Fix: a flat modifier list recomputed on change, per-buff durations. Category: balance
- Tool: by hand
- Sources: balance-and-economy.md; Campos, Game Development Patterns with Godot 4, ch. 11

### R-83 Round trip that prints money
- Look for: a market that prices a whole lot at the current unit price, so buying a stack and selling it straight back (or selling in one lot what was bought one at a time) ends with more money than it started.
- Breaks: Economy has a sink on every loop
- Severity hint: critical when the loop repeats with no limit. Fix: price each unit along the stock change (integrate the curve), add a spread, drift stock back to its opening level over days. Test: simulate buy-all then sell-all and assert the result is a loss. Category: economy
- Tool: `ldw.py sim` or a short script over the price rule
- Sources: balance-and-economy.md; OSRS Wiki, Grand Exchange buy limits and shop stock pricing (paraphrased, harvest 2026-11-20; a colony sim measured +3,462 per loop before the fix)

### R-84 Rounding eats small bonuses
- Look for: per-tick or per-cycle output rounded down (integer cast) before small multipliers like +5% skill or +10% education add a whole unit.
- Breaks: Every upgrade is felt
- Severity hint: major when the game advertises percentage bonuses. Fix: carry the fractional remainder per producer to the next cycle. Test: run N cycles at a bonus and assert total output within one unit of the exact product. Category: balance
- Tool: by hand, or a loop over the output formula
- Sources: balance-and-economy.md; harvest 2026-11-20 (a colony sim lost 25 of the lines a +18% bonus should add)

### R-85 Shared resource with no claim
- Look for: two or more workers or buildings that can harvest the same tile, node or stock in the same cycle with no claim or reservation, or a node that refills all at once on a timer.
- Breaks: Placement choices matter
- Severity hint: major in builders and colony sims (one measured 17 to 42% lost cycles). Fix: a claim taken at assignment and released on finish or death; regrowth a little per tick instead of all at once (OSRS-style depletion timers). Category: systems
- Tool: by hand
- Sources: systems-and-loops.md; OSRS Wiki, resource depletion and respawn (paraphrased, harvest 2026-11-20)

### R-86 Disasters with no spacing
- Look for: random events or disasters drawn independently each day, so two can land back to back, or the first can land before a new player has a working base.
- Breaks: Pacing leaves room to recover
- Severity hint: major for new players; minor later. Fix: a cooldown after any disaster ends, a grace ramp for a new game, and a script that samples many runs and reports the shortest gap and first-hit day. Category: pacing
- Tool: `ldw.py sim`
- Sources: uncertainty.md; OSRS Wiki, random events (paraphrased, harvest 2026-11-20)

### R-87 Upcoming threat does not name its counter
<!-- harvestwright: 1y66rh1-play https://github.com/kevintngo/cinderwatch tier - 2026-11-28 -->
- Look for: a new or upcoming enemy, wave or hazard whose weakness the player can only learn by losing to it: no trait on hover, no forecast line, or first-sighting tips that queue up and drop.
- Breaks: New threats arrive paired with their answer
- Severity hint: minor; major when several kinds unlock at once. Fix: traits on hover and one line naming the next wave's counter. Category: onboarding-gap
- Tool: by hand; `ldw.py counters` shows which threats have few answers
- Sources: levels-and-space.md 10, 56; Cinderwatch (observed 2026-11-28, one game)

### R-88 Unreadable rate or absurd outcome
<!-- harvestwright: rimworld-source-things/world local study - 2026-12-02 -->
- Look for: a rate the player cannot break down into its factors; a generated event or hazard with no floor, cap or counterplay; randomness not seeded per object; traits that gate orders but not automatic behaviour.
- Breaks: The player can read and answer the system
- Severity hint: minor; major when the event can end a run. Fix: show the factor breakdown; give each event a precondition, budget, shape, floor, cap and counterplay. Category: clarity
- Tool: by hand
- Sources: balance-and-economy.md, systems-and-loops.md, game-ai-for-designers.md (RimWorld source study, 2026-12-02)

### R-89 Party held or moved without a say
<!-- harvestwright: five-keeps https://fivekeeps.com/ tier A 2026-12-08 -->
- Look for: in a co-op or party game, a countdown that starts the match or leaves the results screen without every player; a start only the host can press; a restart, replay or skip one player can force on all; a ready gate that does not name who it waits for, or has no answer for a player who never readies.
- Breaks: The party starts, ends and restarts together
- Severity hint: major when a player can be left out of a match or lose a run to someone else's click; minor when only the wait is unexplained. Fix: start on all ready with the waited-for names shown, votes for changes that hit everyone, a stated timeout for a silent player. Category: other
- Tool: by hand (list each session edge and who can trigger it)
- Sources: coop-sessions.md 2 to 4; Five Keeps public version history (read 2026-12-08, one game, not played)

### R-90 Downed with one way back or no readout
<!-- harvestwright: five-keeps https://fivekeeps.com/ tier A 2026-12-08 -->
- Look for: a co-op downed or knocked-out state whose only way back is a teammate's revive (ask what happens solo, or with the party spread out); no countdown shown to the downed player; no marker teammates can see at range; no progress shown to the reviver; ally bots that walk into the crowd to revive.
- Breaks: A downed player knows when and how they return
- Severity hint: major when a solo or last-standing player can be out for the rest of a level; minor when only a readout is missing. Fix: a second way back on a visible timer, a marker seen from far away, a short hold with a progress bar. Category: clarity
- Tool: by hand
- Sources: coop-sessions.md 8 to 10; Five Keeps public version history (read 2026-12-08, one game, not played)

### R-91 Events pile up faster than they end
<!-- harvestwright: sjrussell-longevitygame https://github.com/SJRussell/LongevityGame tier - 2026-12-15 -->
- Look for: events that last a while and play one at a time (shakes, storms, stressors, scripted barks) while the gap between them shrinks or their length grows; a list of incoming events that keeps getting longer; a late game with no quiet second.
- Breaks: Pacing leaves room to recover
- Severity hint: major when it starts before the advertised goal; minor past it. Fix: keep the gap's floor above the late mean duration, stop the duration growing, cap the line and say what was dropped, or let events overlap. Category: pacing
- Tool: `ldw.py backlog`
- Sources: balance-tables.md (backlog); a three.js survival minigame (read 2026-12-15, one game, method only)
