# Changelog: ludowright

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: MAINTENANCE.md.

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:` (IDs or "user request"), `files:` (file and section), and a sentence on what changed. Cite section headings, not line numbers.

### C-20270102-1 · 2027-01-02 · Leaderboards: who stands beside the player, and boards where nobody competes (0.1.97)
- because: R-20270102-1
- files: kb/balance-and-economy.md (rule 29), version fields
- Rule 29 asked for near neighbours and had nothing behind it. Two experiments on one film recommender show that the neighbours matter and disagree on whether better or weaker ones help, so the rule asks for a test on the game's own players. For activities that are no contest the rule now names labels and thanks first, as a book rule. Triggers unchanged, so evals were not re-run.

### C-20270101-5 · 2027-01-01 · Why the hand goes wrong, before a confirmation (0.1.96)
- because: R-20270101-2
- files: kb/review-rubric.md (R-39), kb/ux-and-the-brain.md (principle 9), version fields
- R-39 knew one repair, a confirmation, and no cause. It now names four causes (a costly neighbour, something that moves or appears under the pointer, one press with two meanings, a control where nobody expects one) and the repair of each; undo or a confirmation comes after that. With the old text half of the first repairs two local models proposed for such slips were confirmations, with the new one 1 in 16 and 5 in 30. Triggers unchanged, so evals were not re-run.

### C-20270101-4 · 2027-01-01 · The random grid is rolled by a program, and drills are for a stuck design (0.1.95)
- because: R-20270101-1
- files: kb/design-drills.md (drill 2, note at the end), version fields
- Drill 2 asked for a roll with a stated seed and named no command, so a model rolled in its head, and rolled the same few cells. It now has the command. The claim that the grid breaks the first-idea habit is marked as not shown. A note says what four idea procedures did for the alternatives of design.md step 4: no better best one with either model, a worse one with the second. Triggers unchanged, so evals were not re-run.

### C-20270101-3 · 2027-01-01 · How bad a playtest issue is, and what 4 of 6 says (0.1.94)
- because: Barnum, Usability Testing Essentials (2011), ch. 5, 7 and 8. Three local models graded 20 invented issues twice each: with the new text they called "the player believed it worked" critical 11 times of 12, with the bare words 7 of 12. They agreed with each other no more often than before (0.69 of all grades, 0.72 before)
- files: kb/playtesting.md (How to apply steps 3 and 7, What a playtest cannot show), version fields, `VERSION` in ldw.py (it had stayed at 0.1.91)
- Step 7 named the grades critical, medium and low, which the findings file refuses; it now uses the grades of that file. New: what makes an issue critical, looking for its twins on other screens, counts in place of percentages, and help in steps for a tester who is stuck.

### C-20270101-2 · 2027-01-01 · What five testers can show, and a build real enough to react to (0.1.93)
- because: Knapp, Sprint (2016), ch. 12 to 17, held against Faulkner (2003, https://doi.org/10.3758/BF03195514), results section: the 85 percent for five testers is an average, single groups found 55 to nearly 100
- files: kb/playtesting.md (principles 29 and 30, What a playtest cannot show, How to apply step 7), version fields
- The file said "several testers" without a number and did not say what five will miss. No trial with an agent was run. Not taken: two competing prototypes, the book's line that the interviewer claims not to have made the design, and its talk of willpower that runs out.

### C-20270101-1 · 2027-01-01 · What calls the player back, one row each; part-filled meters (0.1.92)
- because: Eyal, Hooked (2014), ch. 1 to 5, read as a list of pulls to detect, and Pink, When (2018), ch. 4; the stamp-card rates come from the paper itself (Nunes and Dreze, 2006)
- files: kb/ux-and-the-brain.md (principle 32, How to apply step 6, Dark patterns), version fields
- Step 6 said to classify retention mechanisms and not how to find them. Three patterns were missing. No trial with an agent was run. Not taken: scarcity, varying rewards for learners, and the two-question test of the maker's own belief.

### C-20261221-1 · 2026-12-21 · Simulated players need checking against real play (0.1.91)
- because: a maker's account of simulated players that were too strong (https://news.ycombinator.com/item?id=50946057)
- files: kb/ai-as-design-tool.md (principle 22), version fields

### C-20261218-1 · 2026-12-18 · Review: persistent-loss rolls
- because: R-20261218-1
- files: references/review.md (Steps, "Every gamble")
- The gamble check now flags a single high-stakes roll whose loss carries over (campaign units, permadeath, persistent economy) and suggests many low-impact rolls.

### C-20261215-1 · 2026-12-15 · Critics push toward more (item 19) (0.1.91)
- because: technique harvest xikhar-papercraft (design lesson only)
- files: kb/ai-as-design-tool.md (Directing an AI builder, item 19)
- A critic's or a metric gate's "add more" is read against the level the brief sets. Triggers unchanged, so evals were not re-run.

### C-20261214-5 · 2026-12-14 · Event backlog check, rubric R-91 (0.1.91)
- because: technique harvest sjrussell-longevitygame (a three.js survival minigame; method only, no licence)
- files: scripts/ldw.py (backlog), kb/balance-tables.md (backlog), kb/review-rubric-more.md (R-91), kb/review-rubric.md, kb/INDEX.md, kb/balance-and-economy.md, references/balance.md
- `ldw.py backlog` checks events that play one at a time against a shrinking gap and a growing duration: utilization per step, busy share, waiting line, SATURATED@n, NO-CALM@n, DROPS. Triggers unchanged, so evals were not re-run.

### C-20261214-4 · 2026-12-14 · Barks rationed by time; Chatty AI failure pattern (0.1.91)
- because: R-20261214-4 (technique harvest realms-underfoot-goblin, method only)
- files: kb/game-ai-for-designers.md (principle 43, Failure patterns), RESEARCH.md
- A silence after each line by rank, a cap on passing remarks, a cooldown per trigger and a busy gate, with simulated numbers. Rubric and SKILL.md unchanged, so evals were not re-run.

### C-20261214-3 · 2026-12-14 · Build identity and separate saves for testers, fixture checks, play first and account later (0.1.91)
- because: R-20261214-3 (technique harvest bellroot)
- files: kb/playtesting.md (principles 27 and 28; What a playtest cannot show), kb/ux-and-the-brain.md (principle 31), kb/INDEX.md
- Three items and one bullet from one browser RPG playtest's public landing page and release notes, read and not played. No existing rule changed. Minor.

### C-20261214-2 · 2026-12-14 · A domain expert directs an AI builder: Directing an AI builder 16 to 18 (0.1.91)
- because: R-20261214-2 (harvest 1yg4ovc, r/aigamedev post on a coastal simulation sandbox)
- files: kb/ai-as-design-tool.md (Directing an AI builder 16 to 18), kb/production-and-scope.md (Failure patterns, Unbounded solo scope), RESEARCH.md
- Judge simulated behaviour by direction and order of magnitude against the expert's list; cap open decisions at three with a feature freeze until the next playtest; a fixed number of fix rounds per asset. Text only.

### C-20261214-1 · 2026-12-14 · Directing an AI builder 15: the designer's hand fixes become written rules (0.1.91)
- because: R-20261214-1 (r/ClaudeGameDev 1yj8lh0: a maker has the agent study his final edits to its sprites, talks through why, and has the agent write the lesson into the art rules file that every art request reads).
- files: kb/ai-as-design-tool.md (item 15, provenance line), RESEARCH.md (R-20261214-1).

### C-20261213-2 · 2026-12-13 · Moving walkable vehicles, auto mode (0.1.90)
- because: user request (technique harvest patch-wandering-house; design lessons only)
- files: kb/levels-and-space.md (principle 60), kb/core-loops-and-goals.md (principle 23)
- A travelling cabin with drive, walk and watch views; an auto mode that lets the player watch the system before driving it.

### C-20261213-1 · 2026-12-13 · Levels: ambient vehicles, dwell and platform safety, principle 59 (0.1.89)
- because: user request (lessons from the moving trains in gm_penn_modern 0.7.0)
- files: kb/levels-and-space.md (Principles)

### C-20261212-3 · 2026-12-12 · Narrative failure patterns from Story Genius (0.1.88)
- because: book harvest (Lisa Cron, Story Genius, ch. 8, 9, 13, 14)
- files: kb/narrative-design.md (Failure patterns)
- Three patterns: obstacle chain, one-quest hook (escalate, cost, deadline test) and quest card gaps with the three-whys test for NPC actions.

### C-20261212-2 · 2026-12-12 · Horde failure patterns (0.1.87)
- because: user request (Pixel Horde play test: zombies clumped, hung in the air, and stayed in their spawn animation until the player came close)
- files: kb/game-ai-for-designers.md (Failure patterns)
- Two failure patterns, stacked horde and stuck state, with the fix for each; text only.

### C-20261212-1 · 2026-12-12 · Web-app idioms in AI-built game UI (0.1.86)
- because: harvest rd-ugly-ui (r/aigamedev post 1yis0jr; opinion, verdict note)
- files: kb/ai-as-design-tool.md (Directing an AI builder, item 14)
- One review item: reject web-app idioms in agent-built game UI and prefer in-world resource display; text only.

### C-20261208-2 · 2026-12-08 · Tabletop rules on a screen, and five more items for directing an AI builder (0.1.87)
- because: R-20261208-2 (harvestwright Reddit thread harvest, item 1ydy11g)
- files: kb/tabletop-to-digital.md (new), kb/ai-as-design-tool.md (Directing an AI builder, 9 to 13), kb/game-ai-for-designers.md (42), kb/INDEX.md, RESEARCH.md (Findings log), tests/test_ldw.py
- A topic file for adapting a published tabletop ruleset to a video game (rules reference as the spec, a table-experienced tester, level-band scope, what the screen takes over), five items on directing an AI builder (questions before the build, pictures at in-game size, look before showing, small playable chunks, taste stays with the designer) and one on a language model that chooses from a ranked legal list. One maker's field report, unverified. Knowledge only; evals not re-run.

### C-20261208-1 · 2026-12-08 · Co-op sessions: a topic file and two review checks (0.1.87)
- because: R-20261208-1 (harvestwright web game harvest, item five-keeps)
- files: kb/coop-sessions.md (new), kb/review-rubric-more.md (R-89, R-90), kb/INDEX.md, kb/review-rubric.md (How to run, item 11), RESEARCH.md (Findings log), tests/test_ldw.py
- A topic file for co-op session flow (lobby, ready-up, queue fallback, bots in seats, rejoin, downed and revive, party votes, party-size scaling, shared purse) from one live game's public version history, read and not played. Two checks: R-89 for a party started, ended or restarted without every player's say, R-90 for a downed state with one way back or no readout. Knowledge only; evals not re-run.

### C-20261205-2 · 2026-12-05 · Budget counts only read text (0.1.85)
- because: user request (yellow size rows came from scripts and content that never enter the model's context)
- files: scripts/budget.py
- The size budget counts only what an agent reads. The installed-folder KB row is now "readable markdown in skills/, KB" (.md and .txt under skills/, evals and fixtures excluded; green 425, yellow 700, 325 KB today). Raw installed size, tracked repository size and the largest file under skills/ are info rows: printed, never yellow, red only past an accident ceiling (installed 5 MB, repository 20 MB, any file under skills/ 1 MB). No skill content changed.

### C-20261205-1 · 2026-12-05 · balance-and-economy.md split under its green line (0.1.84)
- because: size budget review (largest kb file 6,603 tokens against 5,500 green)
- files: kb/balance-and-economy.md (rules 42 to 62 moved), kb/rewards-and-loot.md (new), kb/INDEX.md, references/balance.md
- Rules 42 to 62 (reward tiers, quotas, renewable stock, loot, experience, crafting, selling, logistics) moved to kb/rewards-and-loot.md with their numbers kept, so rubric citations still match; balance-and-economy.md now 5,264 tokens. The installed folder (440 KB) stays yellow: it is the kb itself.

### C-20261204-1 · 2026-12-04 · Blog harvest: runtime choice-model generation, learnable per-round randomness
- because: user request (harvestwright blog harvest of the Sprite Fusion blog)
- files: kb/procgen.md (anti-patterns), kb/uncertainty.md (anti-patterns)
- procgen gains a rule for runtime model generation (enumerated choices, code builds, latency and cost budget per slice); uncertainty gains the learnable-conditions rule (hold wind-like forces fixed within a round, vary between rounds). Knowledge only; no version bump.

### C-20261203-1 · 2026-12-03 · Study-game play-test lessons: no refights, session budget (0.1.83)
- because: user request (harvest of the study RPG's 2026-12-02 play test, items sq-no-refights and sq-session-budget)
- files: kb/learning-games.md (Question-driven play), SKILL.md metadata.version (was 0.1.76)
- Two field rules: a missed question moves to a new foe that keeps the damage dealt, and a per-day question budget with a calm stop card.

### C-20261202-5 · 2026-12-02 · ldw.py timers, the countdown readability lint (0.1.82)
- because: harvest leftover (wildfrost, "a later ldw.py lint that flags timed events lacking a shown countdown"); kb rule 44
- files: scripts/ldw.py (timers), kb/balance-tables.md (timers), tests/test_ldw.py (TimersTest)
- `ldw.py timers TABLE` lists each timed threat with the plays that delay, pause or cancel it and flags HIDDEN, UNSTATED, NO-LEVER, ONLY-HASTEN. The timer field the leftover waited for is the table itself, not a card-doc column. Held-out SpaceDeckBuilder2 event_deck_v10 timed crises: 9 UNSTATED; with only the printed cancels, Debris Strike and Dust Storm Season are NO-LEVER.

### C-20261202-4 · 2026-12-02 · mood, grammar and director get their deferred halves (0.1.81)
- because: harvest leftover lo-rimworld-halves (the three RimWorld tools shipped in 0.1.49 without these parts)
- files: scripts/ldw.py (mood, grammar, director), tests/test_ldw.py, kb/balance-and-economy.md 35, kb/levels-and-space.md 24, kb/procgen.md 24
- `ldw.py mood`: `sources` plus `per_source_limit`, `nullified_by` plus `--trait`. `ldw.py grammar`: `include` (paths relative to the pack) and `entities` prefixes as caller-supplied symbols. `ldw.py director`: a `population` block (intent curve, fade days, kill chance) gates comps with `joins`, reports size by month, flags `POP-UNCAPPED`. Held-out tables: mood p50 9.5 to 44, grammar UNDEFINED cleared with 4 combinations, population p90 at day 120 10 (joiners were 7.5 per 30 days unchecked).

### C-20261202-3 · 2026-12-02 · procgen: ordered gapped steps and declared scatter rules (0.1.80)
- because: technique harvest leftovers (RimWorld local studies, ideas only; deferred as not edited in the first run)
- files: kb/procgen.md (after the room-graph worked example)
- One paragraph: generation as ordered named steps with gaps, scatter as per-feature rules (count per 10k cells, spacing, margin, validators), echo target against placed. Triggers unchanged, so evals were not re-run.

### C-20261202-2 · 2026-12-02 · `ldw.py inherit`: parent and child tuning rows (0.1.79)
- because: technique harvest leftovers (kb line 39 landed in the RimWorld pass, the lint it names was never built)
- files: scripts/ldw.py (inherit, cmd_inherit), tests/test_ldw.py (InheritTest), kb/balance-and-economy.md (line 39 names the command)
- Resolves rows with `id`, `parent`, `abstract` and an optional `used` list; flags MISSING-PARENT, CYCLE, ABSTRACT-USED, UNKNOWN-USED (exit 1) and OVERRIDE-SAME-AS-PARENT. Held-out: all 948 RimWorld Core ThingDefs (scalar fields) resolved with no missing parent or cycle and 517 redundant overrides; Gun_Revolver and Apparel_BowlerHat matched an independent hand trace of the XML. Triggers unchanged, so evals were not re-run.

### C-20261202-1 · 2026-12-02 · RimWorld kb pass: colony worker AI, hazards, event contracts, factor model, object-borne story, R-88 (0.1.78)
- because: technique harvest leftovers (rimworld-source-ai, -things, -world local studies; ideas only, kept in notes for a kb pass that never ran)
- files: kb/game-ai-for-designers.md (Colony and worker AI section, two failure patterns), kb/systems-and-loops.md (Worked example: object variety and hazards), kb/balance-and-economy.md (Multiplicative factors and budgets), kb/narrative-design.md (Object-borne story), kb/review-rubric-more.md (R-88), kb/INDEX.md, tests/test_ldw.py (range)
- Decide/commit/perform with claims, cheap visible failure, progress stored in the world object, an interruption checklist, the hazard checklist, the six-part event contract, budgets buying units with a knee, and grading alerts by outcome. Also new: `ldw.py runlength` (in-game time per action against a run cap, real minutes per run, HOG, SHORT-RUN, OVER-CAP exits 1, NO-END-WARNING), from the Slipways study, tests in RunlengthTest. Triggers unchanged, so evals were not re-run.

### C-20261129-1 · 2026-11-29 · ai-as-design-tool: directing an AI builder (0.1.77)
- because: harvest of r/ClaudeGameDev post 1y8ftyn (a designer directing coding agents across several games)
- files: kb/ai-as-design-tool.md (new section Directing an AI builder)
- Eight rules for designing when an agent builds: deepen before adding, pillars that rule things out, a rejection log in the designer's words, hard sections recorded as design, designer-run phase exit tests with out-of-scope lists, genre complaints as stage rules, naming the "only one" that will multiply, a stated priority order. Paraphrased; field report, unverified. Triggers unchanged, evals not re-run.

### C-20261128-5 · 2026-11-28 · procgen worked example: Delaunay plus MST dungeon (0.1.76)
- because: technique harvest (mm-dungeon-delaunay-mst, blender-game-skills, MIT, note verdict)
- files: kb/procgen.md (How to apply, worked example), plugin.json, .claude-plugin/plugin.json, scripts/ldw.py and SKILL.md (version)
- One worked example: loops only under 2.2x the mean spanning-tree edge, at least 3 dead ends, difficulty and room roles by depth fraction. Triggers unchanged, so evals were not re-run.

### C-20261128-4 · 2026-11-28 · Invented-name denylist check: `ldw.py names`, procgen 28 (0.1.75)
- because: technique harvest (local:design/*.json, one game's design data, ideas only)
- files: scripts/ldw.py (new `names` command), tests/test_ldw.py (NamesTest), kb/balance-tables.md (names), kb/balance-and-economy.md (tool table), kb/procgen.md (Principles 28), plugin.json, .claude-plugin/plugin.json, SKILL.md (version)
- `names` compares every word of every proposed name with a denylist: exact match, one edit off for words of five letters or more, and whole names reused across kinds. Held-out: 40 denylist words each changed by one letter were all flagged `NEAR` (none before, as no check existed); a shipped set of 391 names gave no false `NEAR` with the owner's allow list. Version 0.1.75 leaves 0.1.73 and 0.1.74 to the open PRs. Triggers unchanged, so evals were not re-run.
### C-20261128-3 · 2026-11-28 · First-hour beat map: `beatmap` command, id-bound beat chart (0.1.74)
- because: harvest hour-of-play-beat-map (a shipped plain-text design file read with the developer's permission, shape only, no data reused)
- files: scripts/ldw.py (new `beatmap` command), tests/test_ldw.py, kb/balance-tables.md (table shape), kb/levels-and-space.md (How to apply step 1)
- The beat chart had expected minutes but no check. `beatmap` reads rows of minute range, beat and content ids and flags uncovered minutes, overlaps, rows with no content, unknown ids, long stretches with no new element and a first session past the hour; a gap or unknown id exits 1. Tests: a three-row table with a two-minute hole and a bad id gives `GAP@7` and `UNKNOWN-ID`. Triggers unchanged, so evals were not re-run.
### C-20261128-2 · 2026-11-28 · XP budget closure: `xp-budget` command and balance rule 40 (0.1.73)
- because: harvest xp-budget-closure (a shipped plain-text design file read with the developer's permission, ideas only, no data reused)
- files: scripts/ldw.py (new `xp-budget` command), tests/test_ldw.py, kb/balance-tables.md (table shape), kb/balance-and-economy.md (rule 40, tool table)
- Rule 22 totalled points per level but nothing closed total XP against the curve. `xp-budget` sums faucets for best, typical and weak players, gives the landing level, XP over it and to the next, and the spread; `OFF-BAND` exits 1. Tests: a ten-level list curve with 2,670 XP lands at L9 with 170 over; a quadratic curve reproduces L12, L11 and L10 for three player cases. Triggers unchanged, so evals were not re-run.

### C-20261128-1 · 2026-11-28 · Technique harvest: counter table, bank-or-go-deeper ladder and dodge-window checks; self-play onboarding, wave budgets, R-87 (0.1.72)
- because: harvest: three MIT open-source games by kevintngo read on 2026-11-28, methods only, written fresh: Cinderwatch (https://github.com/kevintngo/cinderwatch), Lumenwake (https://github.com/kevintngo/lumenwake), Brushwild (https://github.com/kevintngo/procedural-rpg)
- files: scripts/ldw.py (new `counters`, `ladder`, `telegraph` commands), tests/test_ldw.py, kb/balance-tables.md (three table shapes), kb/balance-and-economy.md (tool table), kb/game-ai-for-designers.md (Principles 40-41, How to apply step 5), kb/ux-and-the-brain.md (30), kb/levels-and-space.md (55-56), kb/review-rubric-more.md (R-78 tool, new R-87), kb/INDEX.md and kb/review-rubric.md (range)
- `counters` fills the payoff-matrix row that had no command: answers per threat, cheapest answer by cost times seconds, `UNCOUNTERED`, `SINGLE-ANSWER`, `DOMINANT`, `DEAD-OPTION`. `ladder` gives break-even survival per step and the exact best stop for a growing haul with partial loss on a bust, which `stop` cannot model. `telegraph` turns the R-78 telegraph check into arithmetic. Held-out runs: a 4 by 20 counter table matched the hand count except one option the hand table called dead that is within 13 percent on one threat; a doubling ladder gave `NEVER-STOP` at 0.6 survival and stop after step 3 at 0.45, as worked by hand. Entries 0.1.68 to 0.1.70 moved to the archive for size. Triggers unchanged, so evals were not re-run.

### C-20261126-15 · 2026-11-26 · Slimmer install: eval cases to the repo root, changelog archived, Actions pinned (0.1.71)
- because: user request (installed folder 412 KB against a 300 KB green line)
- files: evals/cases (moved from skills/ludowright/evals/cases), CHANGELOG.md (0.1.67 and older to ai-docs/changelog-archive.md), .github/workflows/tests.yml
- Eval case folders now sit at the plugin root, where `claude plugin eval` expects them (it refuses an eval directory inside skills/); fixture.sh paths shortened. evals.json stays canonical beside SKILL.md. Workflow actions pinned to commit SHAs. Installed folder 412 KB to 377 KB; no kb text moved or cut. Triggers unchanged, so evals were not re-run.

Older entries (0.1.70 and earlier): [ai-docs/changelog-archive.md](../../ai-docs/changelog-archive.md).
