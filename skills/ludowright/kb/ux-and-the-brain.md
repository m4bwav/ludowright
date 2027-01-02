# UX and the brain

Answers: will a player see, understand, remember and want to continue, and is any mechanism manipulating them. Load when reviewing UI specs, onboarding, tutorials, feedback, accessibility, retention or monetisation.

## Principles

1. Perception, attention and memory limits frame every UI review. Players notice few things at once, forget what is not on screen, and recognise far better than they recall. Display what they would otherwise have to remember. [Hodent ch. 2-4, 11; Koster ch. 6]
2. Count cognitive load and say which load is the challenge. Extra load that is not the challenge (menus, unclear icons, hidden state) is removed; the intended load is kept. Nested rules and chunk limits cap how many interacting rules a player holds. [Hodent ch. 5, 11; Koster]
3. Give every feature a state list, and for each state a sign and a feedback. Every input gets an immediate response, including refused ones. [Hodent ch. 11; Schell feedback lens; Swink input and response]
4. Never carry critical information on one channel only (colour alone, sound alone, an auto-timed pop-up). Pair each sound cue with a visual twin. [Hodent ch. 5, 11.2.7; Rogers LevelUp ch. 17]
5. Form follows function. Test icons and metaphors by showing them to outsiders and asking what they would guess. Same look should mean same behaviour; a deviation needs a reason. [Hodent ch. 11; Swink on control ambiguity]
6. Information starvation and information glut both kill decisions; check what the player knows at the moment of choice. Mark each decision hollow, obvious, uninformed, informed, weighted or dramatic, and aim for weighted and informed. [Sylvester ch. 3-4; Fullerton ch. 11]
7. Teach by doing, in context, with a reason to act. Walls of text and teaching without a reason fail; invisible training and implicit difficulty choice are better. Do not stack two hard lessons in a row. [Hodent ch. 12-13; Sylvester ch. 10; Gibson ch. 14-15]
8. Plan onboarding as a spreadsheet: one row per thing taught, with the method, the reason, and difficulty. Sort it to find adjacent hard items and to count new systems, controls and rules in the first ten minutes. [Hodent ch. 13; Wyman tutorial as deliverable]
9. Plan for return after a break: remind goals and controls. Guard destructive actions (delete, sell, spend, quit) with confirmation or undo, and first ask why the hand went wrong: a neighbour, something that moved, or one press with two meanings (R-39). A confirmation is clicked away by somebody sure of the action, so it names the object too. [Hodent ch. 4, 11.2.6; Norman, The Design of Everyday Things ch. 5]
10. Errors are design signals. If many players make the same mistake, the design invites it. Players should blame themselves, not the game; when they blame the game, check presentation before lowering the challenge. [Hodent ch. 11; Bauer ch. 7]
11. Boredom is the diagnostic. Classify it: too easy, arbitrary, too opaque, or learning exhausted. [Koster ch. 2-3]
12. Read motivation as competence, autonomy and relatedness, and look for perceptible evidence of each in the game. Extrinsic rewards can help or hurt depending on type. [Hodent ch. 6; Schell] Which type: ask four things of each reward. Is the task something players already enjoy, or a chore? Is the reward announced before the act or a surprise after? Does it inform about skill or dictate what to do? What happens when it stops? Announced rewards on enjoyed or inventive play are the risky case: they can narrow play to the shortest paying route and may need to keep growing. On chores they do little harm, less still with a reason, honesty about the dullness and freedom of method. These come from work and school studies, not games, so test them in playtests by removing the reward. [Pink ch. 2, 2A]
13. Difficulty follows a sawtooth with rest after peaks, not a straight line. Failure should be quick, explainable and cheap; an unexplained loss or a failure that worsens control or view spirals. [Hodent ch. 12; Swink on failure states; Rogers LevelUp ch. 13]
14. Design out abuse early: whatever pays will be exploited. When an exploit ships, first undo what it earned (roll back the gains), then build the defence from the logs of how it was used, not from guesses. [Hodent ch. 12.2.1; Fullerton ch. 10; Zichermann and Cunningham, Gamification by Design ch. 4, book rule, unverified]
15. Ship defaults for the mainstream and settings for the rest: full control remap with reset, subtitles on by default, difficulty options, motion and flash limits. [Hodent ch. 11.2.7; Rogers LevelUp ch. 6]
16. Memory of an experience is peak-end weighted and unpleasant moments are recalled worse, so what you measure after play is not what happened during it. [Yannakakis ch. 4-5]
17. Praise real success with layered feedback and keep it for real achievements. [Rogers LevelUp ch. 13]
18. Show the lock before the key: tease the obstacle before handing over the tool. When a reward is earned, the player should be able to name what it lets them do. [Hodent 2e]
19. Tutorial text appears only while the player has not yet done the action, and a tooltip gallery lets returning players look things up. [Hodent 2e]
20. After a loss, show what the player did well (best combo, distance) to help reappraisal. Never add effects that cover the screen when the player is already losing. [Hodent 2e]

21. Size text by its physical height on the smallest target screen, not by its pixels. Check a handheld or hybrid mode separately from the TV, and offer a text size option. Early HD console games and later Switch ports shipped unreadable text this way. [Omagari 2019, p. 264]
22. Review feel on three levels: first sight and sound (visceral), use in the hand (behavioural), and what the player tells themselves and others afterwards (reflective). Then check four kinds of pleasure: body, social, mind and identity. A game strong on one level but blank on another is a finding, not a style. [Norman, Emotional Design ch. 1-4; book rule, unverified]
23. Fear and danger need a safety signal the player trusts, and the scariest peak needs something to keep or show afterwards (a replay, a title, a stat). Without the signal it is just distress; without the keepsake the peak fades. [Norman ch. 1, 3; book rule, unverified]
24. Flow needs four things at once: a task the player can finish, a clear goal, feedback inside the action, and a challenge that matches the skill the player believes they have. A goal with no feedback until much later breaks it. [Csikszentmihalyi 1990, ch. 3]
25. The flow channel climbs. As skill grows the same challenge turns boring, so challenge must rise with it; past the skill it turns to anxiety. Plot intended challenge against expected skill over the game: a flat line over rising skill predicts boredom. Easing difficulty once a harder tier has been seen helps less than helping the player get better. [Csikszentmihalyi 1990, ch. 4]
26. Show each vital stock as time left (stock over recent average burn) against named thresholds, low and critical, with a little hysteresis. In one test this turned zero days of warning into a median of five before a food failure. [harvest: a colony sim, 2026-11-22]
27. Report each resource's gross in and gross out per period, not only the net. The net cannot tell falling supply from rising demand and hides churn; in one test players named the cause 97% of the time from the split against 50% from the net. [harvest: a colony sim, 2026-11-22]
28. Every system the player manages across the map gets a one-key map view: a gradient for continuous fields, categories for networks and states, and actions available from the view. In one test finding eight problem buildings among 150 took about 134 panel clicks and 9 with a lens. [harvest: a colony sim, 2026-11-22]
29. A game played for hours should rest its music: schedule a song, then a few minutes of world sound, so a short soundtrack repeats less. In one test a 2-5 minute rest cut repeats of a looping track by 45% while music still filled over half the hour. [harvest: a colony sim, 2026-11-22]
30. Self-play as onboarding: a rule-based player runs the game from the first frame, the first real input takes over at once with no prompt, and one key or plate hands control back. Mark the bot's actions as the bot's and brighten the affordances once the player is in charge. Limit seen: watching teaches the loop, not the counters, so those still need their own teaching. [Cinderwatch, open-source tower defence, observed 2026-11-28, one game] <!-- harvestwright: 1y66rh1-play https://github.com/kevintngo/cinderwatch tier - 2026-11-28 -->
31. Play first, account later. The entry screen asks only for a character name, shows the name rule while the player types and offers a button that suggests one, keeps progress on the device, greets a returning player by the saved character's name with a separate New character button, and offers an emailed sign-in link as a way to keep that hero, not as a gate before play. Review checks (ours): a sign-in before the first minute of play; a returning player who must type their name again; a New character button that drops a save without the guard of principle 9. [Bellroot, a browser RPG playtest: landing page markup read 2026-12-15, not played; one game] <!-- harvestwright: bellroot https://www.bellroot.fun/ tier A 2026-12-15 -->
32. A goal meter that starts part full is finished more often. In a field test a wash card with two of ten stamps was completed by 34 percent and an empty card of eight by 19 (150 cards each, 2004, no registered repeat, not a game). The head start there was a gift with a reason given; in a game credit what the player did already (the tutorial, the first win), never invented progress. [Nunes and Dreze 2006; Eyal, Hooked ch. 3] Long goals: whether "3 done" early and "2 to go" near the end beats one wording throughout, and whether players drop out in the middle, are questions for your own logs. [Pink, When ch. 4; book rule, unverified]

## How to apply

1. Take the UI spec or the screens and build the state table (feature, state, sign, feedback, channels). Empty cells are findings.
2. Walk the first ten minutes as a new player and count new controls, systems and rules. More than the player can chunk (Koster, Hodent) is first-session overload.
3. For each tutorial item note the type: doing in context, reading, or watching. Flag reading and watching items that teach a high-priority hard mechanic.
4. List every piece of information the player must remember across screens or sessions that could be shown instead.
5. For every irreversible action find the guard. For every currency, check the true price is computable at a glance.
6. List everything that calls the player back (login reward, notice, timer, streak, invite, debt to a guild), one row each: what cues it, what the player does, gets and leaves behind, whether they switched it on, and what one missed day costs. Classify each row, and each money request, against the dark-pattern list below. [rows after Eyal, Hooked ch. 2-5, turned into a check; unverified]
7. Findings that need real players (does the icon read, is the tutorial clear) become playtest questions; see [playtesting](playtesting.md).

## Dark patterns to avoid

Sort each pressure mechanism four ways: dark pattern, nudge, bad UX or good UX. Name the pressure type (temporal, monetary, social capital), then test it: does the pressure serve play, and can the player see it? [Hodent 2e ch. 17]

- Login punishment: streaks that reset hard or punish absence. [Hodent ch. 12.2.2, 17]
- Currency obscuring cost: several virtual currencies so the real price is hard to compute. [Hodent ch. 17]
- Arbitrary punishment: a random event that erases long investment without warning. [Fullerton ch. 11]
- Exploitable reward: a behaviour that pays but harms other players or the game. [Hodent ch. 12.2.1]
- Fake urgency or a hidden odds table in a purchase path. [Hodent ch. 12, 17]
- Disguised currency, insidious pay-to-win, predatory ads. [Hodent 2e ch. 17]
- Switched on in silence: the game shows a player's activity to others, or messages their contacts, before they said yes. [Eyal ch. 2, 4]
- Priced by attachment: the first request for money waits until the player is hooked, not until they have seen what they buy. [Eyal ch. 1, where it is advice]
- Lock-in: stored things (rank, collection, guild debt) whose only effect is that leaving hurts. Stored value should make play better. [our reading of Eyal ch. 5]
- Confusion on purpose: a layout or flow made disorienting so the player must ask for help or pay for a guide. [Norman ch. 3; book rule, unverified]

## Failure patterns

- Single-channel cue: colour-only or sound-only critical information. [Hodent]
- False affordance or look-alike, act-different elements. [Hodent 11.2.3-11.2.4]
- Recall demand with no display; no return-after-break reminder. [Hodent]
- Unguarded destructive action. [Hodent 11.2.6]
- Same-error pile-up in logs at one spot. [Hodent 11.2.6]
- Text-wall tutorial, or two hard lessons back to back. [Hodent ch. 13]
- Interface text kept at its TV size in a handheld port. [Omagari 2019, p. 264]
- Static tutorial text for an action the player already did. [Hodent 2e]
- Flat difficulty, spiral failure, unexplained loss. [Hodent ch. 12]
- Test hygiene faults: team tests on itself, leading questions, intent inferred from behaviour. [Hodent ch. 14]
- Control ambiguity: simultaneous inputs the player cannot tell apart. [Swink]
- Data without a hypothesis: analytics events with no question. [Hodent ch. 15]

Citations: "Hodent" with a chapter number is the 2017 first edition; "Hodent 2e" is the 2026 second edition, where chapters moved (ethics ch. 17, AI ch. 18). Recheck a first-edition chapter number before quoting it against 2e.

## Where the books disagree

- Hodent aims at clarity and low friction; Costikyan says challenge needs uncertainty and opacity of outcome. Ludowright applies clarity to rules, interface and feedback, and leaves outcome uncertainty alone.
- Neuroscience framing: Hodent warns about neuro-hype, yet cites memory and attention findings that come from general psychology. Ludowright treats them as heuristics to check, not proofs.
- Extrinsic rewards: the literature is mixed. Ludowright asks which kind and what it does to the intrinsic motivation, and does not ban them. Pink presents undermining as settled and reports a blood-donor effect that held only for women; Cerasoli et al. 2014 (183 studies) find both matter, with intrinsic motivation stronger for quality and incentives for quantity.
- Retention benchmarks come from one mobile report. Ludowright does not apply them to premium games.


## Staged stuck-hints

An onboarding pattern seen in a commercial web platformer demo (observed 2026-11-19, one game, unverified beyond it). Each teaching beat carries its own hint plan instead of one global help button.

- Per beat, store a stuck config: patience (how long without progress before help starts), a title, a hint text, and a separate text for touch input. Store a wait config too: whether this beat may show a pointing hand and whether it may outline the target.
- Escalate one stage at a time, each after another patience interval: first just wait, then a pointing hand, then an outline on the thing to act on, and only last the text. The player gets the chance to find it alone, then a nudge, then the answer.
- Reset the timer on real progress, not on any input, so flailing does not hide that the player is stuck.
- Word the text for the input in use: "drag" or "tap" on touch, key names on keyboard. Detect the last input device, not the platform.
- Review checks: a beat with no stuck plan; text shown first; hints that fire while the player is still making progress; keyboard wording shown on a phone.

## Light-touch onboarding and a daily find

Patterns read from one browser game's shipped scripts (2026-11-21, one game, unverified beyond it; no licence, so numbers and methods only).

- First task as a character's note: one short status line from a named character, placed beside the very target it names, fading in over about 0.35 s, firing 0.7 to 0.9 s after the player enters, and closing itself after about 12 s or on a click. Mark the target as due. The player learns one action and where it is, not the system.
- A tour that cannot break: each step names a target; wait up to about 0.9 s for targets, then run on whichever exist and skip the rest. Store seen-state per tour id (on the account when signed in) and give a replay link that ignores it. Light the current target the same way hover does.
- Hidden daily find: a small glint at low opacity (about 16%) that rises to near full for a short window of its loop (about 0.55 s visible in 4.6 s). It pays once a day; a second find gets an in-fiction refusal, not an error. A light retention hook with no penalty for missing it.
- Review checks: a tour that stalls when one target is missing; a first task given as a wall of text away from its target; a daily reward that punishes a missed day.

Related: [levels-and-space](levels-and-space.md), [playtesting](playtesting.md), [procgen](procgen.md). Feel and feedback juice go to game-juice (juice-scan, juice-principles). Engine UI work goes to unity-agent, roblox-agent, madnesswright.
