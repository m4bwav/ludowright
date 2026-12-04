# Uncertainty and randomness

Answers: where does the game's uncertainty live, is there too little or too much, and is randomness designed or just present. Load it for "feels flat", "feels unfair", dice and card odds, luck versus skill, hidden information and catch-up mechanics. Written 2026-10-29.

## Principles

1. Play needs uncertainty somewhere, not only in who wins. Ask where it lives: outcome, score, path, solution, or other players. A game whose uncertainty is gone is solved for that player. [Costikyan ch. 3]
2. Contingency (if A then B) is not uncertainty. A static puzzle is full of contingencies and its only uncertainty is the solver's ability. [Costikyan ch. 3]
3. Interface clarity is a goal; challenge clarity is not. Keep rules and state legible, keep outcome uncertain, and separate friction that serves the challenge from friction that merely obstructs. [Costikyan ch. 3; Hodent]
4. Costikyan's eleven sources work as a checklist: performative, solver's, player unpredictability, randomness, analytic complexity, hidden information, narrative anticipation, development anticipation, schedule, perception, semiotic. It is one author's lens, not a standard. [Costikyan ch. 5]
5. Randomness has five jobs: moment-to-moment tension, symmetry breaking, variety, drama, and simulation. Name the job before adding a roll. [Costikyan ch. 5]
6. Many small rolls average out and reward skill; one big roll dominates and gives drama. Choose by what the game is for. [Costikyan ch. 5; Schreiber ch. 17]
7. Certainty, risk and uncertainty differ: only risk (known odds) is fully computable by the designer. Perfect or imperfect information and randomness are independent axes. [Salen ch. 15; Schreiber ch. 2]
8. Luck and skill are separate from determinism. Judge by the decisions available and the information visible, not by whether dice exist. [Schreiber ch. 2, 19; Fullerton ch. 11]
9. Chance still needs choices around it. Pure-chance passivity (outcomes with no stake or influence) is a failure. [Salen ch. 15; Costikyan ch. 5]
10. Preparation before the challenge (loadout, hand-building, positioning) turns chance into skill. [Koster ch. 7]
11. Pair every risky option with a safe one (triangularity) and check reward against odds; surface the odds where fairness feel matters. [Schell ch. 11; Sellers ch. 9]
12. Players misread probability: they trust streaks, fear small chances and overvalue long shots. Players' sense of fairness trumps true probability. Price designs for the misreading. [Salen ch. 15; Schreiber ch. 20; Sellers ch. 9]
13. Where fairness feel matters, smooth random draws (shuffle bags, pity counters, streak caps) and clustering so long minimum streaks cannot occur. Note it changes the true odds. [Clark ch. 10; Schreiber ch. 20]
14. Randomness inside a growth engine amplifies early luck but can break a dominant strategy. Strip randomness first, then add it back one place at a time. [Adams ch. 6, App. B]
15. Information structure (open, hidden, mixed, dynamic) is a design choice. Hidden information supports exploration and variety but hurts when the player has no basis to infer from. [Fullerton ch. 11; Costikyan ch. 5; Sylvester ch. 5]
16. Too little uncertainty: perfect information plus symmetry gives an obvious best move. Remedy by adding hidden information, asymmetry, randomness or interaction. Too much: paralysis, outcomes unrelated to actions, external helper tools. Remedy with information design, not by deleting the source. [Costikyan ch. 6]
17. Changing difficulty usually turns the dial on one source. A step change comes from adding a different source (random levels to a platformer, puzzle logic to a shooter). [Costikyan ch. 6]
18. Match uncertainty to the audience: performative suits core action players, analytic and hidden information suit lean-back players. [Costikyan ch. 5]
19. Positive feedback kills endgame tension (a winner is evident early). Offer negative feedback, a way for the loser to matter, or a visible end. Kingmaking, sandbagging and turtling arise from specific conditions: list the conditions and break one. [Costikyan ch. 5; Schreiber ch. 12]
20. Catch-up must be bounded: a trailing bonus larger than the skill gap makes outcomes independent of play, and hidden adaptation reads as cheating. [Adams ch. 4; Salen ch. 18; Schell ch. 13]
21. Time gates and energy are schedule uncertainty and a retention tool. Flag absence-punishing mechanics and treat them with an ethics caution. [Costikyan ch. 5; Gibson ch. 8; Clark ch. 13]
22. Lowering legibility is a difficulty lever. An accessibility review separates intended perceptual challenge from avoidable noise. [Costikyan ch. 5]
23. Randomness from pseudorandom sources should be seeded and saved, so runs replay and save-scumming is a known choice. [Schreiber ch. 21]
24. A timer turns collecting into a risk decision: every extra treasure costs time against a known threat. Keep runs short so a loss costs minutes. [Yu Part II]
25. A seeded daily run (one attempt, same seed for everyone) turns randomness into a shared, comparable event and feeds streams and talk. Fix all loot at generation so the seed fixes the run. [Yu Part III]
26. Change odds by how many cards or dice are drawn, keeping the best, rather than by modifiers. Odds stay readable without arithmetic. [Lambshead 2024, Introduction; Cards]
27. A random turn end (a trigger card such as a Joker in either player's deck) makes turn length unknown. It adds local chaos and evens out over a game. [Lambshead 2024, Player phase]
28. The reshuffle point trades fairness against counting. Playing out the deck equalises luck between players but rewards card counting; reshuffling each turn hides the count but brings trigger cards up more often, so turns get shorter. [Lambshead 2024, When to shuffle the pack]

29. Input randomness is revealed before the decision (a dealt hand, a rolled map) and asks players to adapt; output randomness decides after the decision (a hit roll) and feels looser and more comic. Label each random element one or the other. Randomness helps newcomers and keeps scores close but takes pride out of a win, and a random loss of earned progress always stings. [Lockhart and Lang ch. 6]
30. Tools that reduce randomness without removing it: deal several and discard, a budget of rerolls, bidding for turn order or items, an intransitive swap, a known pre-stacked deck. Try one before cutting a luck-dominated loop. [Lockhart and Lang ch. 6]
31. Dead hands: a player with the worst draw should still have a goal worth playing for. Exact-bid scoring (bid the number of tricks you will take, zero included) turns a weak hand into a plan; a hand-size ramp that starts at one card teaches the rules before the decisions arrive. Compare results against a no-decision baseline (a pure-luck game like Beggar my neighbour): if they match, the decisions are dead. [Brookes, Card Games, Oh hell and Beggar my neighbour]
32. A stop-or-continue loop (settle on this option or search for a better one) needs moving on to cost something the payoff depends on. Spread that cost over named subsystems, each tied to one part of the final result, so every hit has a distinct meaning and damage reads as lost capability rather than a smaller number. Check with `ldw.py stop` that settling at once is not always best and that waiting to the end is not either. [Ayliff, Seedship (2015 web game)]
33. Let damage blind as well as weaken: a damaged sensor reports its reading only some of the time, in proportion to its condition, and shows an unknown otherwise. A limited item that reveals the truth then has a price the designer can measure (`ldw.py stop`, noisy on versus off). Upgrades that narrow which options appear, instead of raising stats, keep the stop decision central. [Ayliff, Seedship (2015 web game)]
34. Event deck pacing for a run: a fixed opening pool, a few quiet beats each used once, rare events drawn without replacement so each appears at most once per run, no immediate repeat, and a breakdown share that rises with distance as a soft clock. End with a named outcome built from two short tables (a level name plus a society name) and an itemised score, so runs are memorable and comparable. [Ayliff, Seedship (2015 web game)]
35. A failed check should change the situation, not stop it: give a failed roll outside combat a setback or complication (noise, cost, a new threat) that moves play on, rather than a dead end the player can only retry. [Lankhmar Gamemaster's Guide p. 30]
36. Narrowing the spread (2d10 for 1d20, or a hand of cards the player times) widens the gap at the extremes and favours the stronger side. A target that was hard becomes near unbeatable, so check the hit odds at the top and bottom of the range after any change of dice. [Advanced Gamemaster's Guide ch. 2 p. 35]
37. Let the player set the risk of each use: they choose the power, the cost scales with it, and the cost is paid only when the attempt succeeds. A miss is then cheap, and big plays are a choice rather than a default. [Runehammer, ICRPG Magic p. 19]
38. Scale failure with ambition: a small attempt fails safely, a large one can go badly wrong. Players then size their reach to the stakes instead of always swinging at full power. [Runehammer, ICRPG Magic p. 22]
39. A bankable charge that grows each turn it is held but backfires on a fumble makes patience the risk: waiting raises both the payoff and the cost of a bad roll. [ICRPG Altered State p. 7]
40. Let information come from a contested roll that can return lies, so scouting has a cost and reports are judged rather than trusted. [Autarch, Domains at War Campaigns p. 62]
41. In a chase or event deck, make about half the cards blank or quiet. Pace stays quick, and the bad cards are felt because they are not every draw. Give each complication card a cost. [Trail of Tyranny p. 18-19]

## How to apply

Uncertainty census:

1. List the sources present, with an example moment for each. Mark the primary one.
2. Ask the four questions: what uncertainties does the player face, are they enough for the intended challenge, are they the kind the audience wants, would adding, removing or changing one source help.
3. For a design that feels flat, look for inherited uncertainty that was weakened in a port or cut-down. For one that feels overwhelming, look for noisy information tools and uncontrollable inputs (camera, controls).

Randomness audit, per random event:

1. Name its job (principle 5). No job means no roll.
2. Does the player influence it, risk something, or respond to the result? If none, flag no-stake randomness.
3. Run `ldw.py ev` on the declared outcome table: mean, spread and odds. Compare spread to the draws a player will see; a high spread over few draws is variance-dominated.
4. Run `ldw.py sim` with `draw` or `deck` (declare hand size and card counts) to see streak risk, the p05 to p95 band and how often each card appears. Fix the seed and the number of runs.
5. Note the player policy beside the result (always take the safe option, always take the risky one). A luck claim without a policy is not a claim.
6. Check whether a single roll can override many skilled decisions.

Information audit: for each decision, list what is visible, hidden and inferable. A hidden fact that cannot be inferred from earlier play is a fairness finding. A visible fact that removes the thinking is a glut finding.

Catch-up and end-state audit: find the positive loops in [systems-and-loops](systems-and-loops.md), then ask what keeps the trailing player in the game, and whether the bonus is visible and bounded.

Table shapes for `ev` and `sim` are in [balance-tables](balance-tables.md). Findings that depend on how randomness feels (screen reaction, near-miss timing) are marked `needs-playtest`.

Fudge test: if the result were narrated with no roll, would any player lose a meaningful choice or see a different world? If yes, do not change it; fix an arbitrary loss in the rules instead (R-78). Three acts: by the end of the opening each player names a route to win, the lead changes hands in the middle, and the push for victory is neither inevitable nor endless (R-69, R-70). [Macris ch. 2 sec. 14, ch. 16; Selinker ch. 1.3]

## Verifiable runs

Idea from spookery by legend-of-alan (GitHub; idea only, no code): roll every die from a seeded generator and append each roll and player action to a replay journal where every entry carries a hash of the previous one. The same seed plus the journal replays the run exactly, and any edited entry breaks the chain. Use it when runs are shared, ranked or disputed (leaderboards, daily seeds, play-by-post), and for bug reports a tester can attach. Review check: does any randomness bypass the seeded generator (frame time, unordered iteration)? Then the replay drifts.


## Failure patterns

- Solved or symmetric: perfect information, symmetric positions, no random element, obvious best play. Symptom: strategy guides list one line. [Costikyan ch. 6]
- No-stake randomness: random outcomes the player cannot influence and risks nothing on. [Costikyan ch. 5; Salen ch. 15]
- Single huge roll: one random event overrides many skilled decisions. [Costikyan ch. 5]
- Luck compounding: random early production amplified by an engine. [Adams App. B]
- Snowball ending: winner obvious long before the end; loser has no lever. [Costikyan ch. 5; Schreiber ch. 12]
- Mind-reading puzzle: solutions that depend on guessing an arbitrary designer order, with unhelpful failure messages. [Costikyan ch. 5]
- Analysis paralysis: many options and no way to prune. [Costikyan ch. 6; Sylvester ch. 5]
- Hidden but unfair: hidden information that cannot be inferred. [Costikyan ch. 5]
- Fallacy exposure: designs that need players to read odds correctly, or reward the long shot over the safe bet. [Salen ch. 15]
- Rigged-feeling odds: a chance below about 50 percent that gates progress, with no safeguard or displayed odds. [Sellers ch. 9]
- Unclustered payouts: long streaks of the minimum possible. [Clark ch. 10]
- Uncertainty from controls: camera, input or physics the player cannot predict. [Costikyan ch. 6]
- Static content as only source: all challenge in hand-made content with little replay value. [Costikyan ch. 5]
- Skill gap isolation: performative challenge with no matchmaking or tiers. [Costikyan ch. 5]
- Rubber band opacity: invisible adaptation. [Salen ch. 18]
- Arbitrary punishment: bad random events that erase long investment without warning. [Fullerton ch. 11]
- Mismatch of audience and source. [Costikyan ch. 5]

- Slot-machine variety: content shuffles over shallow systems. Randomness pays only when the systems under it are worth learning. [Yu Part III]
- Unlearnable aim conditions: a random force (wind, drift, recoil) rerolled every shot, so the last attempt teaches nothing. Hold it fixed within a round so players correct from the previous shot, and change it between rounds; show it on screen. [Sprite Fusion blog, 2026-09-07, artillery duel build]
- Unlimited looting with no time or space pressure, so collecting holds no dilemmas; a soft, telegraphed timer turns it into decisions. [Yu Part II]

## Where the books disagree

- Is uncertainty of outcome the key feature: Costikyan disputes Salen's quantifiable-outcome view. For ludowright it is enough that uncertainty must live somewhere; we ask where, not which definition wins.
- Hidden information fairness: Costikyan values it for exploration; Sylvester warns about starvation. We allow it when the player can infer or learn it, and flag it when not.
- Smoothed randomness: Clark and Schreiber endorse streak smoothing for fairness feel; purists say it changes the game. We allow it where it is declared and disclosed in the odds, and require the true distribution to be reported.
- Adaptive difficulty: see [systems-and-loops](systems-and-loops.md). Taxonomy limits: gendered audience generalisations in Costikyan are dated, and we do not use them; test with real players instead.

Related: [core-loops-and-goals](core-loops-and-goals.md), [systems-and-loops](systems-and-loops.md), [balance-and-economy](balance-and-economy.md), [balance-tables](balance-tables.md), [procgen](procgen.md), [game-ai-for-designers](game-ai-for-designers.md), [review-heuristics](review-rubric.md). Feel of chance beats (near-miss, reveal, loot burst) goes to game-juice's juice-scan and juice-principles. Engine-side implementation goes to unity-agent, roblox-agent and madnesswright.
