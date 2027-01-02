# Research: ludowright

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: MAINTENANCE.md.

Topic: game design craft: core loops, systems, balance and economy, levels, UX and onboarding, playtesting, uncertainty, procedural generation, game AI design, and AI-assisted design and critique. Tier `moderate`. Last refresh 2026-10-29; next due 2026-11-28.

## Current understanding

- The design canon (Schell, Fullerton, Salen and Zimmerman, Sylvester, Koster, Sellers, Romero and Schreiber, Adams and Dormans, Costikyan, Hodent, Elias and others, read for this plugin on 2026-10-29; notes outside this repo) agrees on the core: a game is a loop of meaningful decisions; balance is checked against a declared intent; economies need sinks that match their sources; uncertainty is a tool with distinct sources; onboarding teaches by doing. The kb records where the books disagree and which view the plugin takes.
- AI helps designers most at ideation and document structure, least at authorship. Generic output is the documented failure (R-20261029-2), so designs must name a verb, a constraint and a hook.
- LLM design critique turns sycophantic or misreads the design unless it restates intent and cites the rules text (R-20261029-3). Grounded critique traces rule, dynamic and experience, per player type (MeepleLM, ACL 2026).
- Simulated balance answers depend on the assumed player policy and the agent pool (R-20261029-4). Report distributions and name the policy. LLM playtesters find bugs and difficulty, not exploits.
- Tooling: no maintained skill, plugin or MCP server does design review with evidence, a findings contract or evals; the closest are broad orchestrators and checklists (R-20261029-5). Confidence: medium; the tooling pass read snippets, not repos.
- Testing: exact maths gets golden tests, Monte Carlo gets fixed seeds and a standard-error band, findings get a schema check (R-20261029-6).
- Linked everscout beat `game-design` (2026-10-29) watches the craft and AI-for-design communities between refreshes; its notes are leads only.

## Open questions

- The creation pass was thin (12 searches, 2 fetches in all): read the top game-design skills in full (davila7 game-development, jarrodmedrano game-design-theory), awesome-copilot's agents, hn.algolia.com and r/gamedesign.
- modl.ai's current product and Dominion-style simulators: no primary source yet.
- Is there a convention for declared balance tables (TSV, YAML, JSON) worth adopting over ldw.py's own?
- RL exploit-finding papers 2024-2026 not yet searched.
- Books not yet available to read: Carillo, Gupta, Baldwin, Steele, Game AI Pro 1, 2 and 4; Totten 2nd ed.

## Search plan

Four tracks; every refresh runs at least one query on each (scope each to the period since the last refresh; add the year). Protocol §4 explains the tracks and how tooling, practice and testing findings are judged.

Subject (the goal and the latest thinking on reaching it):

- `game design critique LLM OR "design review" 2026`
- `game balance simulation Monte Carlo OR self-play designers 2026`
- Official forums of each tool, platform or vendor this unit depends on (announcements, deprecations, breaking changes and known bugs often land there before the docs): no single vendor; r/gamedesign and r/truegamedev (practitioners), GDC Vault talks (gdcvault.com), Game Developer (gamedeveloper.com) design category; a vendor Discourse, community site or the tool repository's GitHub Discussions. Search announcements first, then known issues, since the last check (`site:<forum host> <terms> 2026-11`, or Discourse `/latest.json`, a category `.rss`, `search.json?q=<terms> after:<date>`). Staff posts are primary sources; user posts are leads to confirm.

Tooling (skills, plugins, MCP servers, scripts, knowledge graphs built for this subject):

- `path:SKILL.md "game design"` on GitHub code search, sorted by recently updated; `npx skills find "game design"` and skills.sh for install counts
- `https://registry.modelcontextprotocol.io/v0/servers?search=game design`; fallback `"game design" mcp server site:glama.ai OR site:pulsemcp.com`
- `"game design" skill OR plugin OR "mcp server" 2026 site:github.com`
- Most used: skills.sh weekly and 24-hour installs for `game design` (never all-time; exclude meta and installer skills); `anthropics/claude-plugins-official` and `claude-plugins-community` searched for `game design` (record the tier)
- Practitioner test on every candidate: commit in the last 90 days, issues answered, no bundled `*.test.*` or `conftest.py` from an unknown author, author has other work in the area, ships `evals/` or paired results; `path:SKILL.md "game design" evals OR benchmark`
- Provenance tiebreaker: which model and reasoning setting wrote each candidate (`evals.json` / frontmatter `model`, README or changelog credit, commit messages); prefer the latest frontier model at its highest reasoning setting, read over inferred
- Supersession sweep: `"game design" skill deprecated OR superseded OR archived 2026`; archive flag on every tool already listed here

Most discussed and the converged thinking (comment volume over points; what the most-used and most-discussed sources agree on becomes a claim in Current understanding):

- `hn.algolia.com/api/v1/search_by_date?query=game design` and `site:reddit.com/r/ClaudeAI OR r/ClaudeCode "game design" 2026-11`
- OpenAlex `works?search=game design agent&sort=cited_by_count:desc&filter=from_publication_date:2026-10-29`; the two most-cited through Semantic Scholar

Practice (how others use AI agents on this goal, and everything in between):

- `"how I use" OR "my workflow" "game design" "claude code" OR codex OR cursor 2026`
- `site:arxiv.org "game design" agent "case study" OR empirical OR telemetry 2026`
- `"game design" site:simonwillison.net OR site:latent.space OR site:anthropic.com/engineering 2026`; hn.algolia.com `"game design" agent` sorted by date

Testing (how work on this subject is verified, and how skills for it are tuned):

- `"game design" verify OR validate OR "smoke test" OR checker agent 2026` (what evidence shows the job was done)
- `path:SKILL.md "game design" test OR eval OR evals` on GitHub; `"game design" evals OR "eval suite" OR regression "agent skill" 2026`
- `site:arxiv.org "game design" agent evaluation OR benchmark 2026`; promptfoo, Inspect or DeepEval docs for assertion types that fit this subject

Best sources (primary first): GDC talks and the State of the Industry survey; arXiv cs.AI and the FDG, CoG and AIIDE proceedings; the book canon in kb/; skills.sh, the MCP registry and the anthropics plugin catalogs for tooling. Sources that proved noisy: SEO MCP directories (enterprisedna, claudskills listings), sponsored modl.ai listicles.

## Findings log

Newest first. One entry per material finding; a quiet refresh gets one entry saying so. `Track` is subject, tooling, practice, or testing.

### R-20270102-1 · 2027-01-02 · Subject: which neighbours on a leaderboard make people give more (Crumlish and Malone; one experiment)
- Summary: Christian Crumlish and Erin Malone, *Designing Social Interfaces* (2009), ch. 6, want the kind of reputation chosen by how competitive a community is meant to be, and a leaderboard only where the activity is a contest. The book measures nothing. A pre-registered field experiment on a film recommender with more than 1,000 users (2019) does not bear the ban out: people there are no rivals, and how much they gave depended on whose scores they saw. It rose when the scores beside them were more spread out and when they were lower on average, and group size changed both. An earlier experiment on the same site (2010) points the other way for the weaker half: told the median number of ratings, members below it rated 530% more a month and members above it 62% less. Both abstracts read, not the tables; the rule therefore gives no seat order and asks for a test.
- Asked for a public top 10 on a friendly recipe site, two local models wrote the specification in 4 of 4 answers and asked in none whether a board fits there.
- Track: subject. Sources: the book; https://doi.org/10.1145/3290605.3300397; https://doi.org/10.1257/aer.100.4.1358
- magnitude 0.1 · applied: C-20270102-1

### R-20270101-2 · 2027-01-01 · Practice: why people press the wrong control, and what a review proposes against it (Norman; counted and tested)
- Summary: Don Norman, *The Design of Everyday Things* (revised 2013), ch. 5, names kinds of slips: the right act on a look-alike neighbour, a familiar sequence that takes over, one control with two meanings. A confirmation comes when the person is already sure of the act and does not look at the object. The book has no counts.
- Counted: issues of public GitHub repositories with a slip in the title, two draws with different search words, sorted by gemma4:26b (a second reading of 40 by eye agreed in about five of six). First draw, 244 reports in 238 repositories, 144 with a reason: the wrong control beside the right one 38 percent, something that moved or appeared under the pointer 22, one press with two meanings 22, an active area nobody expects 4. Second draw, 167 reports, 94 with a reason: 27, 11, 38 and 17. The order follows the search words; the four kinds cover 85 and 93 percent. Where a neighbour or a moving layout was the reason, most asked for just that to be changed; a confirmation was asked for mostly where no reason was given. Most of the reports are about web and desktop programs, not games.
- Tested: R-39 as it was and as it is, on invented playtest notes, "the one change you would make first". Notes with a cause for the slip: the first change was or held a confirmation in 8 of 16 with the old text and 1 of 16 with the new (gemma4:26b), 14 of 30 and 5 of 30 (qwen3-coder:30b; 14 of the 30 had been used to write the text). Notes on a plain choice that cannot be undone: a confirmation in 6 of 6 each time, with both texts. Not tested: whether players slip less.
- The half second: a card game client gave its Done button a short delay and then asked for 0.5 seconds on the next costly one (https://github.com/SWU-Karabast/forceteki-client/issues/349, closed as done). No measurement behind it; everywhere else a pause costs fast players.
- Track: practice. Sources: the book; GitHub issue search, 2027-01-01
- magnitude 0.25 · applied: C-20270101-5

### R-20270101-1 · 2027-01-01 · Practice: procedures for a second idea did not make the alternatives differ more (de Bono; tested)
- Summary: Edward de Bono, *Lateral Thinking* (1970), ch. 7, 8, 12 and 18, and *Think! Before It's Too Late* (2009), ch. 2, teach named steps for getting past the first good idea: a number of alternatives fixed beforehand, the shared idea written down and challenged, a word from chance, a statement that is impossible on purpose. Neither book gives a measurement.
- Studies: reading random encyclopedia pages brought no benefit to 592 people on three tasks (Malthouse and others 2021). Groups that brainstorm aloud produce fewer and poorer ideas than the same people alone (Mullen and others 1991). Creativity training helps by about 0.3 standard deviations once publication bias is taken out, 0.53 before (Sio and Lortie-Forgues 2024). For GPT-4, a long list first, then making it bold, then writing it out gave the most varied pool of 35 ways to ask (likeness 0.255 against 0.377 without; people 0.243), and a prompt from creativity tools none (0.387) (Meincke and others 2024). That pool had 100 ideas; step 4 asks for three.
- Tested on the step itself: ten briefs, two local models (gemma4:26b, qwen3-coder:30b), one draft per brief, then three alternatives by the step as it stands and by it plus one of four additions. Likeness of what the player does (1 to 5, gemma4:26b rated each set by itself): 1.87 as it stands and 1.80 to 1.95 with the additions for the first model; 2.63 and 2.38 ("as different as you can") to 3.88 (a long list first, after which it repeated its draft) for the second. Best alternative: 6.9 against 6.9 to 7.1, and 7.6 against 5.8 to 7.4. Embeddings of verb and loop show no gain over 0.03 for any addition. So step 4 stays as it is. Not tested: a stronger model, and a drill for a design that is stuck.
- Rolls: asked to roll four columns of six with a stated seed, qwen3-coder:30b gave 12 different grids in 40 (one option of one column 34 times), gemma4:26b 40 of 40 but the last option of the first column never. Python gives 39 different grids for the seeds 1 to 40, and the same ones again tomorrow.
- A trap of the test: asked which of two sets is more varied, both judges named the first 156 times in 164. Ratings of one set at a time were used instead.
- Track: practice, testing. Sources: the two books; https://doi.org/10.1016/j.cognition.2021.104937 ; https://doi.org/10.1207/s15324834basp1201_1 ; https://doi.org/10.1037/bul0000432 ; https://arxiv.org/abs/2402.01727
- magnitude 0.15 · applied: C-20270101-4

### R-20261218-2 · 2026-12-18 · Testing: score self-improving playtest agents on frozen runs, not on gain (RSIGames-PlayBench)
- Summary: PlayBench (arXiv 2612.17023, 2026-12-10) recomputed 324 episode scores of learner-revised rules on Super Mario Bros.; a 39.8% mean gain mostly came from swapping the executor, not the revised rules, and the learner-level interval was wide (p=0.0625). Recommends ranking by frozen scores. Supports the existing contract rule that agent playtest numbers need a control and a sample size; no edit. Via beat game-design.
- Track: testing. Sources: https://arxiv.org/abs/2612.17023
- magnitude 0.15 · applied: none (note)

### R-20261218-1 · 2026-12-18 · Subject: law of large numbers fails where losses persist (campaign carry-over)
- Summary: in a campaign whose surviving units carry over, a short run of bad luck that kills a levelled unit hurts for the rest of the campaign while the AI gets fresh units; the law of large numbers stops protecting the player. Fix: keep each roll low-impact and roughly equal; adding randomness to a few high-stakes objectives does not help. Via beat game-design (Wesnoth campaign designer, 2026-12-09). Tooling and practice: the 2026-12-14/17 harvest entries already cover this period; nothing further new.
- Track: subject. Sources: https://blog.kobold-cave.eu/the-trap-of-the-law-of-the-big-numbers
- magnitude 0.3 · applied: C-20261218-1

### R-20261214-4 · 2026-12-14 · Subject: how often a talking mascot may speak, from a game's web page
- Summary: the Realms Underfoot web page has two talking goblins that comment on what the visitor does (scrolling, idling, hovering, typing, poking them). Its code was read for method only (no licence file); not played as a game. Its line scheduler adds time limits on top of pools, no-repeat and priority: a silence after each line that depends on the next line's rank (about 9 s, 3.2 s and 0.5 s), at most 3 passing remarks in 90 s, a cooldown per trigger, and a busy gate (while the visitor types, only lines about typing). A simulation written for this harvest (300 s sessions, five seeds each) compared pools and priorities alone with the limits added: a visitor trace went from 36 to 20 percent talk time and 4.3 to 1.3 passing remarks a minute; a held-out action-game trace from 61 to 31 percent talk time, 17 to 3 lines cut off and a longest run of talk from 24 s to 5 s, with answers to the player 1.5 to 1.3 a minute. New to the kb: game-ai-for-designers 43 and the Chatty AI failure pattern. Already covered: pools, no-repeat and priority (game-juice P-28), and the Silent AI pattern. Its idle states (bored after about 24 s, asleep after about 70 s, a startle on return) were not recorded: one page, no measured effect. The audio-driven jaw went to threewright as a kb recipe.
- Track: subject
- Sources: https://github.com/SJRussell/realms-underfoot (read 2026-12-14, code for method only); harvest notes realms-underfoot-goblin
- Magnitude: minor (one principle and one failure pattern added; no existing rule changed)
- Applied: C-20261214-4

### R-20261214-3 · 2026-12-14 · Subject: entry screen and playtest hygiene of a browser RPG playtest, from its public pages
- Summary: Bellroot, a storybook fantasy RPG with a free browser playtest, read from its landing page markup and its release notes (release candidate v2026.12.13-rc.1). Not played; page scripts and styles not read. New to the kb: playtesting 27 (version and short commit on the title and loading screens, linked to that build's release notes) and 28 (a playtest build's saves kept apart from the live game's, said on the entry screen); a bullet under What a playtest cannot show (fixture checks that pass by the hundred, 59 per ending and 225 region gates in the source, do not show a continuous normal-speed run, class balance or real devices; readiness as a range marked an estimate); ux principle 31 (play first, account later: name only, rule shown while typing, a name suggestion, a Welcome back card with a separate New character button, an emailed sign-in link as a way to keep the hero). Already covered: replayable input logs (playtesting 21), a guard on destructive actions (ux 9), return after a break (ux 9). Its chapter outline (a hub town, a mentor, a calling chosen in chapter one, a choice-aware ending with a return to exploration) is the maker's description only and was not recorded. One game, the maker's account; no measured outcome.
- Track: subject
- Sources: https://www.bellroot.fun/ and https://www.bellroot.fun/release-notes.html (read 2026-12-15); harvest notes bellroot
- Magnitude: minor (three added items and one bullet; no existing rule changed)
- Applied: C-20261214-3

### R-20261214-2 · 2026-12-14 · Practice: a domain expert directs an agent to a simulation sandbox
- Summary: a hydrographer's post on a coastal sandbox game (a GPU shallow-water solver, tides, waves, sediment, erosion) built with Claude Code in 13 weeks, and its 90 comments. Read, not played; the numbers in the post are the maker's own. New to the kb as Directing an AI builder 16 to 18: judge a simulated system by direction and order of magnitude against a list the expert writes; cap open design decisions at three and freeze features until the next playtest; cap fix rounds per asset (a commenter uses two). Already covered: a design doc and plan before each feature (3, 9), stop-and-play points (5), taste stays with the designer (13). The measurement lesson (compare two builds in alternating runs, distrust gaps under the run-to-run noise) went to threewright as `tw perf --ab`. Not recorded: the engine workflow (the agent drives Unity from the command line, runs a test suite inside the built game, type-checks scripts against the engine's compiled assemblies), which belongs to the engine plugins.
- Track: practice
- Sources: https://www.reddit.com/r/aigamedev/comments/1yg4ovc/i_built_a_coastal_sandbox_game_with_claude_code/ (read 2026-12-14 through a public archive of Reddit; the video and the store page were not opened)
- Magnitude: minor (three added items; no existing rule changed)
- Applied: C-20261214-2

### R-20261214-1 · 2026-12-14 · Practice: the designer's hand fixes become the agent's written rules
- Summary: one solo maker's post on a Unity pixel-art game built with Claude Code, and its 13 comments. Read, not played; no measured result. The maker keeps a lore file and a pixel-art rules file that every art request reads, finishes each sprite by hand, then has the agent study the changes, talks through why, and has the agent write the lesson into the rules file. New to the kb: that loop, as Directing an AI builder 15. The maker also credits a clean architecture laid down first for a small monthly plan lasting the week (unmeasured, not recorded). The comparison step for sprites was built in pixelwright as `pxw.py touchup`.
- Track: practice
- Sources: https://www.reddit.com/r/ClaudeGameDev/comments/1yj8lh0/how_im_building_my_game_with_claude_code_and_my/ (read 2026-12-14 through a public archive of Reddit; the trailer video and the store page were not opened)
- Magnitude: minor (one added item; no existing rule changed)
- Applied: C-20261214-1

### R-20261208-2 · 2026-12-08 · Practice: a tabletop game master directs agents to a rules-heavy tactics game
- Summary: two posts by one maker and their comments. The maker runs Pathfinder 2e games for a living, does not program, and reports about 930 hours over seven months on an unreleased turn-based tactics game built by coding agents. Read, not played; no measured result. New to the kb: the ruleset's public archive as the spec (the entry is read before a rule is built or asked about, and checked before it ships), the table-experienced maker as the second check, questions before the build asked as pictures at in-game size, the agent opening every picture before showing it, taste and dialogue kept by the designer, and viewer requests for what a screen should take over from the table. A second maker's comment gives the model-picks-from-a-ranked-legal-list pattern for an AI game master. Recorded as kb/tabletop-to-digital.md, ai-as-design-tool.md (Directing an AI builder, 9 to 13) and game-ai-for-designers.md 42. Already held and left alone: toy first, decision log, stop-and-play points. Open: the licence terms the ruleset is used under, and whether any of this holds once players have the game.
- Track: practice
- Sources: https://www.reddit.com/r/aigamedev/comments/1ydy11g/im_a_pathfinder_tabletop_game_master_not_a/ and https://www.reddit.com/r/ClaudeCode/comments/1xd0fxy/ (both read 2026-12-08 through a public archive of Reddit; the posts' videos and the store page were not opened)
- Magnitude: minor (one new topic file, six added items; no existing rule changed)
- Applied: C-20261208-2

Entries R-20261029-1 to R-20261029-6 (the creation pass) are in [ai-docs/research-archive.md](../../ai-docs/research-archive.md), moved out to keep the installed folder small.

### R-20261208-1 · 2026-12-08 · Subject: session rules of a live co-op browser game, from its public version history
- Summary: Five Keeps (one to four players, wave defence) publishes what each of its 25 releases changed. Read, not played. The changes that replaced an earlier design: countdown and host start gave way to start on all ready with the waited-for player named; the queue pick became a preference with a fallback after about ten seconds; the downed state gained a large countdown, a far-visible marker and a reviver's progress bar in separate releases. Recorded as kb/coop-sessions.md and rubric items R-89 and R-90. One game and the maker's account: no measured outcome. Open: what a ready gate should do with a player who never readies; the source does not say.
- Track: subject
- Sources: https://fivekeeps.com/versions and the menu text of https://fivekeeps.com/ (read 2026-12-08; page scripts and styles not read)
- Magnitude: minor (new topic file, two rubric items; no existing rule changed)
- Applied: C-20261208-1

### R-20261217-1 · 2026-12-17 · Procedural Content Metageneration via Program Search and Continual Abstraction Discovery
- Summary: LLM-evolved Python level generators (Sokoban, Zelda, Lode Runner) improve when reusable primitives are pulled from high-fitness programs into a helper module (CAD); the learned libraries keep rediscovering validation and reachability helpers. For a generator a game ships: give the LLM a helper module of checks (reachability, solvability) and evolve generators, not levels.
- Track: subject
- Sources: https://doi.org/10.1109/cog67430.2026.11778816
- Magnitude: minor
- Applied: none (note from the institutions backfill, technique-harvest candidates/inst-2026-backfill-keepers.json)

### R-20261217-2 · 2026-12-17 · Mortar: Evolving Mechanics for Automatic Game Design (and RuleSweeper, doi 10.1109/cog67430.2026.11778650)
- Summary: Mortar scores an evolved mechanic by whether games built with it keep a skill ordering (stronger players reliably beat weaker ones). RuleSweeper adapts it to Minesweeper and shows a fixed solver fails once rules change, so the evaluating agent must adapt too. Usable as a flaw-review check: does a proposed mechanic preserve skill ordering in simulated play with bots of graded strength?
- Track: subject
- Sources: https://doi.org/10.1145/3795095.3805100
- Magnitude: minor
- Applied: none (note from the institutions backfill, technique-harvest candidates/inst-2026-backfill-keepers.json)

### R-20261219-1 · 2026-12-19 · LLMs are the Ideal Candidate for Mixed-Initiative Game Design Pillar Workflows
- Summary: Formal definition of game design pillars and a prototype (SPINE) for LLM-assisted writing and checking of pillars. For ludowright: a structure for pillar statements and checking features against them.
- Track: subject
- Sources: https://doi.org/10.1145/3815598.3815653
- Magnitude: minor
- Applied: none (note from the institutions backfill, technique-harvest candidates/inst-2026-backfill-b2-keepers.json)

### R-20261220-1 · 2026-12-20 · A2Z GameSpec-Bench: How Faithfully Can Coding Agents Generate Games from Game Design Specifications?
- Summary: Benchmark of long game design documents with interdependent requirements across logic, rendering and input, scoring how faithfully coding agents build the game. For ludowright: how to write a GDD an agent can build from, and which requirements agents drop.
- Track: subject
- Sources: https://arxiv.org/abs/2609.39564
- Magnitude: minor
- Applied: none (note from the institutions backfill, technique-harvest candidates/inst-2026-backfill-b3-keepers.json)
