# Game AI for designers

Answers: how should an opponent or NPC behave, how hard should it be, and which architecture fits. Load for enemy, ally, boss or bot design and for fairness reviews of AI.

## Principles

1. Success is fun and believability, not technique. Spend the smallest AI that meets the design goal. [Bourg ch. 1; Aversa ch. 1; Millington ch. 2]
2. Match depth to the perception window: how long and how closely the player watches the character. Incidental NPCs get two readable states. [Millington ch. 2]
3. The visible change of behaviour (spotted, alerted, fleeing) is what players notice. Animation, barks and gaze are a design deliverable, not decoration. [Millington ch. 2; Rabin ch. 1; Buckland]
4. Players read AI strategy, randomness and cheating poorly. Do not spend budget on subtlety they cannot perceive; build opposition from legible differences (health, speed, range). [Rabin ch. 4]
5. Players invent motives for accidental behaviour. Audit tie-breaks and target selection for biases they will read as hatred or favouritism. [Rabin ch. 4]
6. Sell fairness through senses: view cone, occlusion, hearing range, short-term memory of last-known position. Omniscient AI reads as cheating. [Buckland; Millington ch. 6, 11]
7. Difficulty levers, cheapest first: reaction delay (a few tenths of a second as a start), aim error, memory span, detection range, per-type bias. Expose them as data per enemy type. [Buckland; Millington ch. 14; Rabin ch. 1]
8. Visible error severity matters more than average error rate. A strong AI making a mistake no human would make breaks belief. [Rabin ch. 4]
9. Cheating is normal and acceptable when hidden, bounded and downward only. Quietly weaken the AI; never quietly strengthen it. Visible or upward cheating draws accusations. [Bourg ch. 1; Rabin ch. 4; Millington ch. 6]
10. Fairer than cheating: let the AI gather information (scout) and infer. [Bourg ch. 1]
11. Melee and action enemies are a timing design: telegraph, active, recovery, consistent response, light randomness. Learnable patterns are a feature. [Millington ch. 14; Yannakakis ch. 4]
12. Multi-enemy fights need a rate cap (attack tokens or a shared accuracy budget) so damage per second is tunable. Deliberate misses must look like pressure, not generosity. [Rabin ch. 33]
13. Both too-perfect and too-dumb opponents fail. Plan a mistake budget: where and how often the AI errs on purpose. [Aversa ch. 1; Buckland]
14. Add variety with light randomness around a deterministic core; isolate the nondeterministic part so it stays testable. Weighted choice among good options beats foolish moves. [Bourg ch. 1; Sutton ch. 2]
15. Avoid threshold cliffs and frame-by-frame oscillation between near-equal options: use smooth scores, a commitment bonus or a cooldown. [Buckland; Rabin ch. 13]
16. Learning AI is a testability and control risk. Constrain it to inspectable parameters and bound adaptation so tuned balance survives. [Millington ch. 7; Togelius ch. 8]
17. Companions fail more visibly than enemies (blocking, bad prediction). The player must stay the top decision-maker. [Millington ch. 6; Yannakakis ch. 4]
18. Turn-based and card opponents face unlimited human thinking time. Design rules so the AI can search or evaluate them, and give the AI distinct choices to make. [Millington ch. 6; Rabin ch. 4]
19. Make the AI legible when planning against it is the fun: visualise intent. AI-centred designs can use five patterns: visualised, role model, trainee, editable, guided. [Togelius ch. 8]
20. Ask whether a genre convention is deliberate design or a workaround for old AI limits before copying it. [Togelius ch. 8]
21. Cheap state machines go far: a shopkeeper with four states can feel alive. Several simple monsters attacking from different directions read as coordination with no shared planner. [Yu Parts I, III]
22. Behaviour trees handle success and failure well but cope badly with outside interrupts and threshold switches (an alarm, low ammo). The usual fix, a state machine over trees, means two authoring formats; budget the tooling for both. [Millington ch. 5]
30. State explosion: combined states (jump-attack, dash-hurt) mean one machine holds several aspects. Split it into parallel families (movement, damage, animation); an invulnerability buff then adds one damage state, not one per movement state. [Campos ch. 8]
23. Grow the enemy playable at every step: a minimal version first, then branches, shared sub-trees by name, rare-case sub-trees only when a playtest first needs them. [Millington ch. 5]
24. Path cost is a design lever. Mix distance with danger and exposure, weight it per unit type (a scout avoids open ground, a tank does not), and smooth paths so units do not zigzag. [Millington ch. 4, 6]
25. Favour data over code: techniques designers can tune in an editor win, and level knowledge comes from markup or an offline bake. Build AI inputs for flexibility first, because designers ask for new inputs late; optimise afterwards. [Millington ch. 12, 14]
26. Budget AI per frame and run each layer at its own rate: movement every frame, sensing less often, tactics every few seconds. A character that freezes while it plans looks dumb, so it moves on a rough answer first. Detail follows what the player would notice, not distance alone. [Millington ch. 10]
28. To make several chasers look coordinated without a squad planner, have each one raise the path cost of nodes the others already plan to use. Routes split and read as flanking. The nearest chaser plans first. [Palacios ch. 5]
29. An AI that reads the player's last two or three actions (an N-gram predictor) can punish repeated habits. Tell the player it adapts, cap how often it counters, and fall back to a shorter window while data is thin, or it feels like cheating. [Palacios ch. 8]
27. Give the player verbs that write into the AI's senses or memory: a knock, a thrown object, a decoy that sets the guard's last-known position and sends it to investigate. A stealth enemy with that memory becomes a puzzle the player plays, not just a hazard. Each lure needs a readable reaction and a cap, so it cannot loop a guard forever. [Cossu ch. 5]
31. A pacing director that adapts is a clamped counter, not a mood reader: it grows during calm, drops a fixed amount after a loss (a death drops it more than an injury), stays inside a floor and a ceiling, and maps to a points multiplier through a curve. Multiply event size by separate curves (time played, the counter, difficulty) so each knob is tuned alone, and let small threats drop out as the budget grows. Without the ceiling the budget runs away; `ldw.py director` flags `RUNAWAY`. [harvest: a colony sim's shipped data files, 2026-11]
32. When labour is scarce, let the player rank workplaces with a few coarse levels (low, normal, high), assign by rank, then pay, then distance, and never re-deal people already employed. In one test the lowest-paid farms filled 16% of slots under pay-only assignment and 94% with ranks. [harvest: a colony sim, 2026-11-22]
33. Agents may decide late but the frame may not stall: queue path and decision requests under a per-frame time budget (about 2 ms) and spread moments when everyone acts at once over several frames. In one test the worst frame fell from 164 ms to 9 ms at 300 agents, with walkers waiting at most 79 frames. [harvest: a colony sim, 2026-11-22]
34. Turn-based exact intents: show what each enemy will do next turn, with the final number after modifiers, before the player acts. Hidden information moves from the enemy turn into the draw, so each turn is a known threat answered with an unknown hand. Keep the intent types few and distinct so a glance reads the turn. [harvest: Slay the Spire 2, public rules, 2026-11-25]
35. An enemy that learns one lesson per encounter (it guards the door it lost through, avoids the trick that beat it) feels clever without feeling unfair; an enemy that focuses one target leaves room for the player to outwit it. Low confidence until playtested. [Posner, A Goblin's Tale DMG p. 67]
36. A variant of a known enemy changes one axis only (its role, how it moves, where its attack comes from, its magic or its loyalty) and keeps the family's look and the counter players already learned. When the change alters damage or adds an immunity, give it a cue players can see before it hurts them, and cap any effect it can repeat (uses per fight or a recharge). [New Twists on Familiar Monsters p. 2-8]
37. Build variants as a base unit plus an ordered list of modifiers, each with a difficulty delta and a tier gate (a modifier that needs a unit of some size or rank). Recompute the delta by hand when a modifier strips the unit's key attack, since the sum can then overstate it. Extends balance-and-economy 39, which stores the rows. [Tome of Templates p. 3, 6]
38. An opponent that profiles the players before striking: give it a short written rule list (take no risks, split the group, wait if time allows, attack from behind), let it probe with expendable units and watch the response, and give each member one weakness to watch for (the healer, terrain use, friction in the group). Later attacks use what it saw. Extends 10 and 35. [Deep Carbon Observatory p. 15]
39. An AI game master or narrator answers player proposals with yes-and, yes-but, no-but or no-and, never a bare no. Reuse an element already in play before inventing a new one, and never force a detail onto a character the player has refused. [Unframed p. 26, 46-47, 67]
40. A utility bot needs a save-up rule: when its best option is unaffordable it waits, and settles for an affordable one only if that scores near the best (about 80 percent, falling to about 45 percent after some nine seconds of waiting). A greedy bot that always buys the cheapest thing demonstrates bad play to whoever watches it. [Cinderwatch, open-source tower defence, observed 2026-11-28, one game] <!-- harvestwright: 1y66rh1-play https://github.com/kevintngo/cinderwatch tier - 2026-11-28 -->
41. Put numbers on every telegraph: the lead from mark to damage must exceed the reaction time plus the distance out of the mark over the player's speed, at every rank and difficulty multiplier. Under about 0.15 s of slack is tight; a lead three times the need is slack to spend elsewhere. `ldw.py telegraph` counts it ([balance-tables.md](balance-tables.md)). [Brushwild, open-source action RPG, observed 2026-11-28, one game] <!-- harvestwright: kevintngo-procedural-rpg https://github.com/kevintngo/procedural-rpg tier - 2026-11-28 -->
42. A language model that plays an enemy or runs the table chooses; it does not rule. Code lists every legal action for the turn and ranks them. A simple creature takes the top one with no model call. For a named foe the model picks one entry from the ranked list, and a late or off-list answer falls back to the top one. Dice, damage and whether a hit lands stay in code. The same shape as the runtime choice model in [procgen.md](procgen.md). [one hobby project's account, an AI game master on a virtual tabletop, in a comment on r/ClaudeCode post 1xd0fxy, 2026-10; unverified] <!-- harvestwright: 1ydy11g https://www.reddit.com/r/aigamedev/comments/1ydy11g/im_a_pathfinder_tabletop_game_master_not_a/ tier - 2026-12-08 -->
43. Ration barks by time as well as by pool. After a line ends, hold a silence that depends on its rank (one game holds about 9 s before the next passing remark, about 3 s before a notable one and half a second before an answer to the player), cap passing remarks per window (3 in 90 s there), give each trigger its own cooldown, and while the player is busy (typing, aiming, reading) allow only lines about that. In a five-minute simulated action session, pools and priorities alone kept one voice talking 61 percent of the time with 17 lines cut off; with these limits 31 percent and 3 cut off, while answers to the player fell only from 1.5 to 1.3 a minute. Extends game-juice P-28 (pools, no-repeat, priority). [Realms Underfoot web page, observed 2026-12-14, one game; simulation, not playtested] <!-- harvestwright: realms-underfoot-goblin https://github.com/SJRussell/realms-underfoot tier - 2026-12-14 -->

## How to apply

1. Write the behaviour list first, as what the player sees in the first ten seconds of the encounter. Then choose the cheapest architecture.
2. Architecture by design need, not fashion: state machine when designers must read and tune it; behaviour tree for layered reactive behaviour; utility scoring when designers should own preferences as data; planners only when sequences must emerge; search for turn-based with a clear score. Implementation (steering, pathfinding, sensors, trees) goes to unity-agent.
3. Run the fairness table: for each piece of information the AI reads, can the player know it? If not, is it disclosed, capped and downward?
4. List difficulty knobs per enemy type. Missing knobs mean tuning by rewriting code.
5. Check telegraphs: windup, active, recovery, reaction delay, consistent responses. Count the dodge window with `ldw.py telegraph` (principle 41).
6. Compute worst-case burst: all active enemies hitting at once. `ldw.py ev` gives expected damage per attack; `ldw.py sim` can run a fight model with fixed seeds. If worst case is a spike, propose tokens or a cap.
7. Compute streaks: chance of five misses in a row at the stated hit rate. If it hurts, propose a pity counter or streak cap.
   - Before reaching for the costly ones: a random or weighted pick before utility scoring; a fuzzy blend for gradual mood (bravery building up), with few inputs; smart objects that advertise what they offer before goal planning; scripted set pieces where a sequence must land, each with a fallback; blackboards rarely. Learning only after comparing its cost (data, validation, wrong lessons) with hand-authoring. Assistive AI that acts for the player can reuse enemy modules only when they work without a global strategy. [Millington ch. 2, 5, 7, 14]
8. Pick the test axes for a bot or test agent: win versus experience, player role versus non-player role. List the human limits it models (reaction time, errors, pauses). See [ai-as-design-tool.md](ai-as-design-tool.md).
9. Playtest questions: ask what players think the AI is trying to do and compare with the truth; ask whether anything felt like cheating. Do not ask players to state how the AI works.

## Failure patterns

- Over-engineered enemy. Symptom: learning or planning whose output looks like a two-state machine. [Millington ch. 2]
- Silent AI. Symptom: few animations, barks or reactions per behaviour. [Rabin ch. 1]
- Chatty AI. Symptom: a character remarks on most events: lines run back to back, minor remarks cut each other off, one trigger repeats within seconds, or a remark lands while the player is busy. Ration by time (principle 43). [Realms Underfoot, observed 2026-12-14]
- Relentless AI. Symptom: pursuit with no pause, back-off or hesitation. [Rabin ch. 1]
- Omniscient AI. Symptom: code reading hidden player state with no sense or delay. [Buckland; Millington ch. 6]
- Instant reactions. Symptom: zero reaction delay, perfect aim, frame-perfect parry. [Millington ch. 14; Rabin ch. 1]
- No memory. Symptom: enemy drops all knowledge once the player leaves sight. [Buckland]
- Stacked horde. Symptom: a group spawned in one spot shares one position, or agents stand on each other; it reads as one clump and the player cannot count threats. Spread spawns, and give agents a separation push or let them pass through each other. [Pixel Horde playtest 2026-12-12]
- Stuck state. Symptom: a spawn, hurt or attack state that ends only on an observed event (an animation frame wrapping, a sound ending), so an agent the engine updates rarely stays in it. Give every transient state a time limit too. [Pixel Horde playtest 2026-12-12]
- Hard-coded skill. Symptom: accuracy and reaction values inline rather than per-type data. [Buckland]
- Unreadable telegraph. Symptom: attacks without windup or with inconsistent responses. [Millington ch. 14]
- Damage spike from crowds. Symptom: no cap on simultaneous attackers. [Rabin ch. 33]
- Visible generosity. Symptom: obviously deliberate misses. [Rabin ch. 33]
- Accidental story. Symptom: tie-break by name, order or position. [Rabin ch. 4]
- Decision oscillation. Symptom: no commitment bonus or cooldown. [Rabin ch. 13]
- Opaque cheating. Symptom: AI income, vision or rolls differ from the player's with no disclosure or cap. [Bourg ch. 1; Yannakakis ch. 4]
- Unconstrained learning. Symptom: online adaptation with no replayable learned state. [Millington ch. 7; Bourg ch. 1]
- Unbounded adaptation. Symptom: difficulty drift outside the tuned balance. [Togelius ch. 8]
- Teammate overrules player. Symptom: squad plans that fight the player's movement. [Millington ch. 6]
- Undifferentiated choices. Symptom: all AI options give about the same outcome, so sophistication is invisible. [Rabin ch. 4]
- Opaque AI mechanic. Symptom: the design says outsmart the AI but gives no way to read it. [Togelius ch. 8]
- Streaky randomness. Symptom: 50 percent chances with no streak protection. [Aversa ch. 3]
- Missing alarm beat. Symptom: a designer-authored tree with no visible disposition change (alerted, panicked) between calm and attacking. [Millington ch. 5]
- Scripted sequence with no fallback. Symptom: a set piece that stalls or breaks when the player blocks, kills or skips part of it. [Millington ch. 5]
- Learners that fight each other. Symptom: several learning parts tested alone, each one task, never together. [Millington ch. 7]
- Agents fighting over one resource. Symptom: several workers walk to the same item and all but one turn back. Fix: claims with capacity, checked before start, released on end. [RimWorld source study]
- Traits gate the menus only. Symptom: a trait blocks an order but the agent still does the same thing on its own. Fix: traits gate automatic behaviour too. [RimWorld source study]

## Colony and worker AI (many agents, one map)

Pattern from RimWorld 1.6 decompiled source, studied for ideas only (harvest 2026-11-2x).

- Decide, commit, perform. One pass picks a job (decide), the job claims what it needs (commit), then a short list of steps runs it (perform). Steps may jump back locally (fetch more, retry the walk) without re-deciding.
- Claims, not races. Before a job starts it claims each target with a capacity (one worker per bed, a stack count per pile); the claim is checked before starting and released when the job ends for any reason. Without claims many agents walk to one resource and all but one fail.
- Cheap, visible failure. Each job declares its end conditions (target gone, claim lost, forbidden), scoped to the phase they apply to. A failed job ends quietly and the agent picks fresh next tick; nothing tries to repair a broken plan.
- Store progress in the world object. Half-built walls and half-cooked meals hold their own progress, so any interruption loses nothing. Guard the exploit this opens: a skill-gain cap per work unit so cancel-and-restart does not farm experience.
- One veto flag beats direct control. Give the player a forbid/allow flag on objects and zones rather than orders to individual agents; autonomy stays, the player steers.
- Every job writes a one-line report ("hauling steel to stockpile") and every long step shows progress, effect and sound from the same step.

Interruption checklist, per activity: who may interrupt it (player order, a casual job, sleep, damage); can it resume; minimum commitment before an override (RimWorld: about 3,000 ticks, then a re-check every 1,000); how often it re-checks for something better.

## Level-AI handoff checklist

Level design and AI are one job; hand the level team this list. [Millington ch. 4, 6]

- Passages wide enough for the AI that must move through them, in groups where it moves in groups.
- Cover, sniper and other tactical points placed and tagged by hand, with a debug view that draws them.
- Jump, drop and climb links marked where the navigation cannot find them.
- Simple tags (cover, sniper, ambush) first; runtime tactical analysis only when tags fail a playtest.

## Where the books disagree

- Predictable (Millington) versus adaptive enemies (director systems). Ludowright defaults to predictable for action and platform games, where learnable patterns are the skill, and allows a director only when it tracks one validated signal and is bounded. [Yannakakis ch. 4, 10]
- Cheating: Millington and Buckland warn it gets caught, Rabin ch. 4 suggests quiet help. Ludowright allows it downward only and invisible, and never upward.
- Players cannot identify AI strategy or cheating (Rabin ch. 4) versus perception fidelity (Buckland). Ludowright keeps fair senses for stealth and shooters, where players judge them, and spends nothing on hidden subtlety elsewhere. Rabin's study was about a dozen students and one game: a strong anecdote.
- Research favours learning (Yannakakis); industry uses trees and machines. Ludowright does not recommend learning for enemy behaviour by default.
- Lose more often than win (Buckland) is a default, not a law for hard-challenge games.

Related: [production-and-scope.md](production-and-scope.md), [ai-as-design-tool.md](ai-as-design-tool.md), [feel-handoff.md](feel-handoff.md). Telegraph animation, miss presentation, startle cues and gaze go to game-juice (juice-scan, juice-principles). Steering, pathfinding, behaviour trees, utility, sensors and tokens implementation go to unity-agent, roblox-agent, madnesswright. Dice and streak maths: ldw.py ev; uncertainty theory lives in the uncertainty kb file when present.
