# AI as a design tool
<!-- harvestwright: post-1y8ftyn https://www.reddit.com/r/ClaudeGameDev/comments/1y8ftyn/what_ive_learned_making_games_with_ai_coding/ tier - 2026-11-29 (Directing an AI builder) -->
<!-- harvestwright: 1ydy11g https://www.reddit.com/r/aigamedev/comments/1ydy11g/im_a_pathfinder_tabletop_game_master_not_a/ tier - 2026-12-08 (Directing an AI builder, items 9 to 13) -->
<!-- harvestwright: rd-ugly-ui https://www.reddit.com/comments/1yis0jr/ tier - 2026-12-12 (Directing an AI builder, item 14) -->
<!-- harvestwright: 1yj8lh0 https://www.reddit.com/r/ClaudeGameDev/comments/1yj8lh0/how_im_building_my_game_with_claude_code_and_my/ tier - 2026-12-14 (Directing an AI builder, item 15) -->
<!-- harvestwright: 1yg4ovc https://www.reddit.com/r/aigamedev/comments/1yg4ovc/i_built_a_coastal_sandbox_game_with_claude_code/ tier - 2026-12-14 (Directing an AI builder, items 16 to 18) -->
<!-- harvestwright: xikhar-papercraft https://github.com/xikhar/papercraft tier A 2026-12-15 (Directing an AI builder, item 19) -->
<!-- harvestwright: hn-cateno-bots https://news.ycombinator.com/item?id=50946057 tier - 2026-12-21 (Principles, item 22) -->

Answers: where AI (procedural generation, player models, simulated playtests, automated balance, LLM ideation and critique) helps a designer, where it fails, and which guards ludowright applies. Load before using any of these in a one-pager, review, balance claim or playtest plan.

## Principles

1. Fix an agent's purpose on two axes before using it: win or experience, player role or non-player role. An agent that wins by exploit says something different from one that mimics a human. [Yannakakis ch. 4]
2. An optimiser is an exploit detector. If a search or learning agent finds one dull dominant tactic, assume humans will, and log it as a balance finding. [Yannakakis ch. 4; Sutton ch. 3]
3. Reward hacking is the formal twin of a degenerate strategy: an agent maximises the stated score, not the intent. Audit every score or progress signal for what an optimiser could do to raise it without advancing the real goal. [Sutton ch. 3]
4. An agent that finds nothing has not shown nothing exists. Any "automated playthrough found no exploit" claim must say how the agent explored. [Sutton ch. 1-2]
5. Human-like testing needs human limits: reaction time, mistakes, pauses, exploration habits. List which a test agent models, and compare its output with a few human sessions. [Yannakakis ch. 4, 9]
6. Describe each target player as weights on goals (a persona) and run one agent per persona. Report distributions across personas, not an average. [Yannakakis ch. 4; research 2026-10-29 playtesting note]
7. A balance claim names its player policy and agent pool. Balance found against one pool can collapse against another. [RuleSmith, 2026-02-05]
8. A trained agent shows what is exploitable for that agent, not what is fun. Pair every simulation with human playtests. [Sutton; Yannakakis ch. 9]
9. Headless, fast-forwardable game logic is the enabling condition for simulated playtests, automated balance and search-based generation. [Yannakakis ch. 5, 9]
10. Scripted heuristic bots or tree search are usually cheaper than reinforcement learning for small card or strategy games. [Sutton caution; Yannakakis ch. 4]
11. Classify any generator before judging it: necessary or optional content, functional or decorative, constructive or generate-and-test, runtime or offline, autonomous or mixed-initiative. [Yannakakis ch. 7; Shaker ch. 1]
12. Necessary content needs an automatic completability check; decorative content needs taste. Generated levels are not playable until a solver says so. [Yannakakis ch. 7; Shaker ch. 1; research 2026-10-29 playtesting note]
13. Judge a generator on quality and diversity separately and show its reach with an expressive-range plot over designer-chosen metrics that are not the inputs. Sample until the distribution stops changing. [Shaker ch. 12; Short ch. 22]
14. Three evaluators: direct features, simulated agents, human ratings. Match the agent's skill to the question (playable versus enjoyable). [Shaker ch. 2; Yannakakis ch. 8]
15. Give a generator a control surface (parameters, feature vector, sketch), not just a seed. [Shaker ch. 2, 12; Yannakakis ch. 7]
16. Mixed-initiative is the realistic form: the machine proposes variants and checks constraints, the designer owns the objective. Reuse the validity checker as a machine playtester. [Shaker ch. 10; Yannakakis ch. 7]
17. Adaptive systems need a player model, a visibility policy and an off switch for comparison. Start with one tracked dimension (a director) and validate it against player reports. [Shaker ch. 10; Yannakakis ch. 10]
18. Playtest instruments: prefer ranked or pairwise judgments over absolute ratings, fix the time between play and report, expect peak-end bias, and triangulate with behaviour logs (where players stall, quit, which path they pick). [Yannakakis ch. 2, 10; Shaker ch. 12]
19. LLMs help most at ideation and first drafts of text-like content. They are weak at spatial planning and guaranteed correctness: treat output as input to a checker. [Yannakakis ch. 5; research 2026-10-29 ideation note]
20. Player modelling for adaptation or monetisation raises consent and data-ownership issues. Flag them; do not design them without a privacy note. [Yannakakis ch. 15]
21. A generative world model (a learned simulator or interactive video model, such as Google DeepMind's Genie line) can stand in as a quick prototype or playtest world. Agents and players will find exploits of the model's hallucinated dream that the real game does not have, so verify every finding in the real build. Access is perishable: as of 2026-01-30 Genie 3 was open only as Project Genie, a Google Labs prototype for US AI Ultra subscribers with 60-second sessions (Google DeepMind launch coverage, techbriefly.com, 2026-01-30). [Foster ch. 12]
22. Simulated players built from the maker's own play are too strong. The maker of the puzzle game Cateno balanced 15 levels on the win rates of simulated casual, regular and expert players, and then got stuck on level 9 of their own game. Describe each simulated player by numbers you can check: how often it finds the best move, how many moves it looks ahead, how often it blunders. Then compare those numbers and the win rate with a few real sessions before trusting a curve. Cateno's settings (best move 20, 35, 50 or 65% of the time; casual players blunder about 2%) are its maker's guesses, not measurements. [maker's account, https://news.ycombinator.com/item?id=50946057]

## Directing an AI builder
When an agent writes the game and the designer only plays it, the design risks change. A designer's account of years of such projects (r/ClaudeGameDev post 1y8ftyn, 2026-11) gives these rules; field report, unverified.

1. Adding is cheap now, so the risk flips from "can we build it" to many shallow systems. Deepen before adding: a new system waits until the current loop is deep enough to play for its own sake. Flag a design with more systems than playtested loops.
2. Each pillar names what it rules out ("every upgrade is found, never bought" rules out shops and currencies for upgrades). A pillar that kills no proposal is decoration.
3. Keep a decision log with rejections: the idea, the date, the designer's own words and why. The agent checks it before proposing anything; new ideas go to an ideas list for the designer to pick from, never straight into the build.
4. A deliberately hard section is written down as design, or the agent keeps reporting it as a balance problem and softening it.
5. Every phase has an exit test the designer runs by playing (three ten-minute sessions on each input device, say "the flying is fun"), a measured number, and an out-of-scope list (no menus, story or final art in phase 0). Some stages are stop-and-play points: nothing after them starts until the designer has played.
6. Turn genre complaints from reviews and forums into rules no stage may break ("loot depends on the place, never the player's level"; "every survival meter can be switched off").
7. Name early which "only one" will not stay one (one level, one player, one currency); code written for the single case keeps assuming it.
8. State the priority order (features, looks, performance, balance) so tuning does not burn stages before numbers settle.

A second account agrees with 3 and 5 and adds the items below: a tabletop game master who does not program, seven months of directing agents on a rules-heavy tactics game (r/aigamedev post 1ydy11g, 2026-12, and the same maker's r/ClaudeCode post 1xd0fxy, 2026-10; field report, unverified, game unreleased). Rules taken from a published ruleset: [tabletop-to-digital.md](tabletop-to-digital.md).

9. Questions come before the build. The agent first reads the code, the design notes and the rules entry involved, and says what those already settle. It asks only what is left and would change the build or the play, then builds nothing until answered. The maker traces most bad builds to the agent guessing.
10. Ask a look question with pictures. Each option gets a small drawing, mock-up, screenshot or short animation, side by side, at the size it has in the game: an enlarged option is judged as a different thing. Mark one suggested pick, offer "neither" and room for a note, and copy the picks word for word into the task record (3).
11. The agent looks before it shows. It opens every picture or page itself first, and shows the look before building it. The maker enforces this with an automatic block, because the written rule alone was not kept.
12. Build in chunks that can be played in one sitting. The agent reports "built, try it" and never "fixed" until the designer has played (5).
13. Taste stays with the designer: looks, feel, and every line a character says. The agent may start a map and the designer revises it. A commenter's agent-made test stages used every feature and still played flat.

14. Review an agent-built UI for web-app idioms before it ships: a logo header top left, a settings gear (games use an Esc menu), save and trash icons, search filters, dark glass panels, popups for goals and construction, walls of numbers. Prefer showing resources in the world (stockpiles, a filling granary), sidebar build menus, and few on-screen numbers; design the UI from the gameplay out, and pull reference screenshots from a game-UI library before prompting. Opinion with screenshots from one r/aigamedev post (1yis0jr, 2026-12); unverified.
15. Turn the designer's hand fixes into written rules. When the designer reworks what the agent made (a sprite, a level, a line of dialogue), the agent compares the two versions, asks why for the biggest changes, and writes each agreed reason as a rule in the project's own style or rules file, which every later request of that kind reads first. The rules then come from real corrections, not guesses. For sprites, pixelwright's `pxw.py touchup` lists what the edit changed. One solo maker's account of a pixel-art game built with an agent (r/ClaudeGameDev post 1yj8lh0, 2026-12); unverified.

A domain expert's account adds 16 to 18: a hydrographer who does not program built a coastal simulation sandbox with an agent over 13 weeks, judging the physics himself (r/aigamedev post 1yg4ovc, 2026-12, and its comments; field report, unverified).

16. Judge a simulated system by direction and size, not exact numbers. For each behaviour the expert names the way it must move and its rough size (a storm cuts the beach back, by about this much; water runs downhill; sand builds on the inside of a river bend), and checks each build against that list by playing. A result that moves the wrong way blocks the build; one within an order of magnitude passes. The agent was often confidently wrong about its own tests, rarely about the subject itself, so the expert's list is the check and the agent's own claims are not.
17. Cap open work when adding costs one prompt: at most three open design decisions at a time, and no new feature until the next playtest. Write the cap where the agent reads it, so it flags a fourth decision or a new feature before building. The maker broke his own cap several times (1 and 5).
18. Give each asset or effect a fixed number of fix rounds, then accept it or cut it. The maker signed off each model from a sheet of renders by feel and found the polish loop eats credits and time; a commenter caps effects at two fix rounds. Put the cap in the task, not in the designer's patience.

A style skill distilled from a shipped browser pop-up game adds 19 (xikhar/papercraft, MIT, its SKILL.md gotchas and motion notes, 2026-12; the owner's account, unverified).

19. Critics and metric gates push toward more: more idle bob, more sound, more detail. Discount a critic's "add more" until the designer has felt it. In that game the owner kept asking for calmer, quieter, subtler, and cut critic-requested bob to a third or a half; yet the same owner rejected a film for being small, sparse and slow. Write the level the work wants (calm or busy) in the brief, read a critic's request against it, and when in doubt take something away.

## When reinforcement learning is worth it

Principle 10 still holds: try scripted bots and search first. If RL is chosen, these apply. Sources: Lapan, Deep RL Hands-On 3rd ed.; Graesser and Keng, Foundations of Deep Reinforcement Learning; Morales, Grokking Deep Reinforcement Learning.

1. The reward is the design. Pay for per-step changes the agent causes (a kill, a death), not the HUD running score, and check how long the payoff is delayed. [Lapan ch. 1]
2. Record a few player demonstrations before training. A handful of demos beats hours from scratch on tasks that are hard to discover. [Lapan ch. 14]
3. Many fast headless copies of the environment matter more than a bigger model. [Lapan ch. 9, 12]
4. Start with PPO and compare over several seeds. A single run misleads. [Lapan ch. 16]
5. Sparse key-then-door goals need curiosity or count bonuses. [Lapan ch. 18]
6. Judge self-play by round-robins between saved checkpoints, not by the loss. [Lapan ch. 20]
7. When the wanted style cannot be written as a reward, learn one from pairwise clip preferences, in rounds. The agent exploits flaws in the reward model, so refresh it. [Lapan ch. 19]
8. Before reading any learning curve, check the agent beats a random agent's average reward. If it does not, nothing is learning yet. [Graesser and Keng, Foundations of Deep RL, sec. 10.2.1]
9. Log every reward during training, look for extreme values and replay the episodes behind them. An exploit the agent found is a design bug: patch the game, not the agent. [Graesser and Keng sec. 14.3]
10. Reward signs: good earns a positive value, neutral zero, bad a negative one, and no huge magnitudes. Side scores (gold, kills) may shape learning, but reaching the end condition must still pay the most. [Graesser and Keng sec. 14.3]
11. Train one agent per well-defined task (the shopkeeper, the boss, the scout). A trained agent does not carry its skill to a new task or ruleset. [Morales ch. 1]
12. A one-step choice with no later state, such as which shop offer or difficulty to show, is a bandit, not full RL. Start with optimistic initial values or epsilon-greedy with a decaying epsilon, and compare strategies by regret (reward lost against always picking the best option). [Morales ch. 4]
13. The discount (gamma) and dense versus sparse rewards are design dials: low gamma plays greedy and short-sighted, high gamma plans ahead, and dense rewards push the agent toward whatever they pay for. Playtest each setting as a separate play style. [Morales ch. 2]

## How to apply

Guards ludowright adopts, run on its own output:

1. Specificity. A one-pager names a specific verb, a constraint and a hook, not a few-word guideline. If it reads like any game, rewrite it.
2. Restate intent first. Before any critique, write the design's own stated intent in one or two sentences and check it with the user if unsure. Critique against that intent, not against a generic ideal.
3. Cite the rules text. Every finding quotes or points to the location (file, section, line) it rests on, and traces rule, then dynamic, then player experience, and names which persona it hurts.
4. A no-issue path. A review may say "no issue found" for a check. Never invent a flaw to fill a rubric.
5. Feel-dependent findings are marked `needs-playtest` or handed to juice-scan ([feel-handoff.md](feel-handoff.md)). Paper cannot show feel.
6. Balance claims name the policy (random, greedy, heuristic, search, persona weights) and the agent pool. No "balanced" without both.
7. Seeded simulations are reported as distributions: p05, p50, p95 and the seed range, never a single run. Exact maths gets golden tests; Monte Carlo gets fixed seeds and a tolerance band.

Procedure:

1. Decide the question: exploit hunt, winnability, difficulty band, economy drift, or generator coverage. Each calls for a different agent.
2. Pick the cheapest agent: closed-form first (`ldw.py ev`, `ldw.py curve`, `ldw.py economy`), then seeded Monte Carlo (`ldw.py sim`), then a search or heuristic bot, then RL only if the game justifies a simulator and reward.
3. For deckbuilders, sample hands and report per-step value and how often each card is seen; a best-line search is a separate step and not yet built into `ldw.py sim`. A bot that fights a punching bag misses enemy interaction.
4. For an LLM player, treat it as a probe for bugs and difficulty, not as a search for exploits.
5. For generators, fill in a generator card: role, content type, control surface, evaluator, validity guarantee, expressive-range plan.
6. Compare any simulation against at least a few human sessions before trusting a balance verdict.

## Failure patterns

- Generic ideation. Symptom: one-pager that fits any game; no verb, constraint or hook. [research ideation note; LLMs and Games survey]
- Sycophantic critique. Symptom: review praises, misreads core principles, cites no rules text. [research ideation note]
- Invented flaws. Symptom: every rubric line has a finding. [research ideation note]
- Pool-bound balance. Symptom: win band reported with no agent pool; collapses when the pool changes. [RuleSmith]
- Single-run claim. Symptom: one simulated result, no spread or seed range. [research playtesting note]
- Exploration-blind test. Symptom: "no exploit found" with no description of agent exploration. [Sutton ch. 1]
- Missing per-step cost. Symptom: a task with no time cost, so an agent (or player) idles or farms. [Sutton ch. 3]
- Proxy reward. Symptom: scoring that pays for kills, combos or resources as ends in themselves. [Sutton ch. 3]
- Superhuman test bot. Symptom: bot spec has instant reactions, never fails or idles, never compared to humans. [Yannakakis ch. 4]
- Generator without a verifier. Symptom: necessary content with no completability check. [Yannakakis ch. 7, 9; Shaker ch. 1]
- Seed-only generator. Symptom: tuning means rerolling. [Yannakakis ch. 7]
- Unmeasured diversity. Symptom: no coverage metric; repeated-feel worlds. [Yannakakis ch. 8]
- Proxy-free level quality. Symptom: levels judged by eye only. [Togelius ch. 7]
- Absolute-score survey. Symptom: averaged 1 to 5 ratings with no baseline. [Yannakakis ch. 2]
- Late-recall survey. Symptom: feedback long after play, dominated by the ending. [Yannakakis ch. 2]
- Unvalidated director. Symptom: adaptive difficulty tracking a signal nobody checked against player reports. [Yannakakis ch. 10]
- Uncalibrated AI judge. Symptom: an LLM grader or reviewer scores work with no check against human labels on the same anchor set; agree the standard first, then measure agreement before its scores count. [Mangos and Ferraro ch. 9]
- Runaway weighted-sum fitness. Symptom: one objective dominates a generator's score. [Shaker ch. 2]

## Where the books disagree

- Research favours learning agents; practice favours scripted bots and tree search for small games. Ludowright starts with the cheapest agent and escalates only when it cannot answer the question.
- Ratings versus ranks (Yannakakis, Shaker) against common Likert practice. Ludowright offers ranks as the better default and does not forbid ratings; it asks for a baseline and a sample size.
- The 20 to 40 percent cost saving claim for simulated playtesting comes from a vendor-linked source (Yannakakis ch. 7). Ludowright does not quote it.
- LLM-written GDDs scored well in one small panel study (hyper-casual game), while designers report derivative output. Ludowright trusts structure and drafts, not originality or critique, and applies the guards above.
- Capability claims date from mid-2025 (Yannakakis ch. 5) and early 2026 (RuleSmith, MeepleLM, board games only); treat tooling claims as perishable and recheck before relying on them.

Related: [game-ai-for-designers.md](game-ai-for-designers.md), [production-and-scope.md](production-and-scope.md), [feel-handoff.md](feel-handoff.md). Headless harnesses, batch generation and metric export to CSV are engine work for unity-agent and roblox-agent. Feel goes to game-juice (juice-scan, juice-principles). The one-pager, beat chart and playtest protocol templates live in those plugins' game-design references.
