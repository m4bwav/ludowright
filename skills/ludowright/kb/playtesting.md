# Playtesting

Answers: how to plan, run and read playtests, and what a playtest, a simulation or a review can and cannot show. Load when drafting a playtest plan, script or questionnaire, or when someone claims a balance or fun result.

## Principles

1. Test in order: functional (does it run), complete (can it be finished, any dead ends), balanced, then fun. Do not argue about fun while it is broken. [Fullerton ch. 10]
2. A plan answers: why, who, where, what, how. Set goals before the session (can they find the exit, read the objective, win the fight, use the UI). [Schell ch. 28; Rogers LevelUp ch. 19]
3. Ask about the experience, not about fixes. Testers describe problems well and design solutions badly; ignore suggestions freely. [Schell; Rogers LevelUp]
4. Do not lead, explain, defend or rescue. Silence is the method. Repeat feedback from several testers outweighs one voice. [Sylvester ch. 14; Gibson; Fullerton; Totten]
5. Fresh testers matter more than test count, because the team's sense of difficulty is skewed by hundreds of plays. Stop when experiences repeat. [Sylvester ch. 14; Bauer ch. 17; Hodent]
6. Stage the tests: solo (play as a player, push every knob to extremes, play backwards, play badly, try out-of-bounds), team (watch silently, test one or two features), fresh eyes (record screen and face, goals set), public events (marketing, not data). [Rogers LevelUp ch. 19]
7. Set up controlled situations so rare states are hit repeatedly, with test hooks (skip level, invincible, grant item). [Fullerton; Rogers LevelUp ch. 4]
8. Combine telemetry with observation. Start from a hypothesis, find death, quit and slow spots, tune, then retest on fresh players. Check the sample and bias before acting. [Hodent ch. 15; Wyman; Yannakakis]
9. Questionnaires: prefer ranked or pairwise answers to absolute scores, do not average Likert items as numbers, fix the gap between play and report, and use replay of the session as a prompt. [Yannakakis ch. 4-5; Shaker ch. 12]
10. Biases to design around: the remembering self differs from the experiencing self, peak-end weighting, unpleasant moments recalled worse, rater disagreement is itself a signal. [Yannakakis]
11. Paper prototypes suit spatial flow, simple balance and UI layout, and mislead on rhythm, physical controls and many-variable systems. [Gibson ch. 17]
12. Balance skill at stated points: test at the low-water and high-water skill marks and tune to the median. Decide which skill level you balance for. [Fullerton ch. 10; Sylvester ch. 6]
13. A daily whole-team play-and-fix-list is a cheap form of playtest, not a replacement for outsiders. [Wyman ch. 11]
14. Log deaths and positions; a heat map is a cheap observation. [Rogers LevelUp ch. 19; Wyman]
15. Read feedback like symptoms. Players are right about how a thing feels and often wrong about the cause: "too hard" can be many small control annoyances. Fix the friction before the difficulty. [Yu Part I]
16. Unmoderated surveys may now hold LLM-written answers. Prefer moderated sessions, or check free text for generic phrasing before trusting it. [Hodent 2e ch. 18]
17. Set a pass mark before the test (for example engagement at least 4 of 5 on both mean and mode). Act on consensus, on a missed mark, or on one unintended event that defeats the game's purpose. [Boller and Kapp ch. 9]
18. Budget hours per tester, not only testers: about 4 to 6 hours for a small game, 10 to 40 for a large one, with five or six target-like testers per round. Testing too little is the bigger risk. [Boller and Kapp ch. 9]
19. Do not write the tutorial before testing. Tests show what it must teach and what the design can make obvious instead. [Boller and Kapp ch. 8]
20. For a game meant to teach, check what players learned with a short test before and after play, not only by asking. A fun game that teaches nothing has failed. [Boller and Kapp ch. 3, 9]
21. Record the input events and the random seed of every playtest build, so a reported bug or balance oddity replays exactly instead of being described from memory. [Gregory, Game Engine Architecture 2e (2014), sec. 7.5]
22. Explain-back after play: ask each tester for a one-line summary of what the game is for. If it misses the intended purpose, the rules or goals are unclear; fix those before tuning anything else. [Ferro ch. 8; book rule, unverified]
23. After each fight, sort what happened into three tiers: what worked, what was unremarkable, what failed. The middle tier is where cuts and tuning hide. [Fast Combats]
24. A tabletop-style player feedback form works as a playtest survey: one short sheet per session, with balanced and fun asked as separate items so a fair but dull part shows up. [Campaign Planner collection p. 106]
25. Idle-player check: when players or units split, log how long each person had nothing to decide. Long idle stretches for one player mean the split or the turn order needs work. [Panshin p. 156-161]
26. Test the most dangerous cards or options first: rank them by rules complexity and by how far one play can swing the game, and put the top of that list in front of testers before the rest. [Selinker, Kobold Guide to Board Game Design p. 94]
27. Show the build where testers look: the version and a short commit on the title screen and the loading screen, beside a link to that build's dated release notes. A screenshot or a bug report then names its build without a question, which principle 21's replay needs. Write the values in at build time so they cannot drift. [Bellroot, a browser RPG playtest: landing page and release notes read 2026-12-15, not played; one game] <!-- harvestwright: bellroot https://www.bellroot.fun/ tier A 2026-12-15 -->
28. Keep a playtest build's saves apart from the live game's, and say so on the entry screen in one line (the source: progress stays on this browser and is separate from the live game). A broken save then points at one build. The reason is ours, unverified. [Bellroot, as 27]
29. Keep a grid: one column per tester, one row per part of the build or question, each cell good, bad or neutral, and draw no conclusion before the last session. Three of five with the same reaction is a pattern. Never use that line to dismiss a single severe event: a lost save, a dead end or a crash seen once is fixed. [Knapp, Sprint ch. 17; the exception is ours, for the reason in the list below]
30. A build that looks unfinished turns players into advisers, and their advice is worth less than what they do. Where the first impression is the question, make the tested ten minutes look final, let the rest be missing, and start at the store page or box beside a rival, not at the menu. The person who built it should not run the session. Rules and balance tests do not need this (principle 11). [Knapp, Sprint ch. 12 to 14; book rule, unverified]

## What a playtest cannot show

- That a problem is absent, from five testers. In one usability study of 60 people on one task, random groups of five found 85 percent of the problems on average and as few as 55; no group of twenty found less than 95. By plain arithmetic for independent testers, five will show a problem that hits half of all players 97 times in 100, one that hits a fifth 67 times, one that hits a tenth 41 times. Run two rounds of five with fixes between, and never write "no problem found" for a rare case. [Faulkner 2003, a timesheet application, not a game; arithmetic ours]
- A rate. 4 of 6 players fits a true share anywhere from 30 to 90 percent. Write 4 of 6 and each player's own time, never 67 percent or a mean time. [Barnum ch. 8; Wilson interval at 95 percent, arithmetic ours]
- Whether a design is good in general; it shows what these testers did in this build.
- Feel from a paper design. Findings that depend on feel are `needs-playtest` or go to game-juice. [Ink Splotch case in the ideation note]
- Long-term retention from a one-hour session.
- Balance from a simulation: a simulated or LLM player probes bugs and difficulty, not human fun. A balance claim names its player policy and agent pool, because balance found with one agent pool can break with another. Report the spread (p05, p50, p95), not an average. [Yannakakis; Short; AI playtesting note, RuleSmith and Machinations findings]
- A finished campaign from fixture checks. Checks that start from saved fixtures or jump between checkpoints can pass by the hundred and still say nothing about a continuous run at normal speed, balance across every class, or play on real devices. Put the pass counts next to that list, and give readiness as a range marked as a planning estimate. [Bellroot release notes, 2026-12-13: both endings passed 59 fixture checks each and a polish pass 225 region-gate checks, with exactly that list named as not covered and readiness given as ranges such as 65 to 75 percent; one maker's account]

## How to apply

1. Write the plan on one page: hypothesis, who and how many, build and platform, tasks, metrics, and what result would make you change the design. Before the test, list each possible outcome and the action it triggers, including rethink or stop the project; book rule, unverified. [Boeira ch. 10]
2. Pick the method: usability test (can they do the task), think-aloud (why they get confused), playthrough (engagement over a longer session), heuristic evaluation by two or more reviewers (cheap, before players), RITE (fix between sessions when the fix is obvious), survey (many players, shallow answers). [Hodent 2e ch. 14]
3. Script a session: a welcome with consent and the rule that you cannot help, timed phases (first play, free play, task prompts that give a goal and never a word that stands on the button or sign that solves it), a pause for think-aloud only if the test is about understanding, then the questionnaire. When a tester is stuck for good, help in steps and write down which one freed them: what have you tried, is this the right place, which part of the screen, one word. [Barnum ch. 5 and 7; the help steps are a book rule, unverified]
4. Question templates (own wording; adapt per game):
   - What did you think the goal was, in your own words?
   - Where did you get stuck, confused, bored or annoyed? What did you do next?
   - What was the moment you enjoyed most? The one you enjoyed least?
   - Was anything unfair, and how did you know?
   - What did you expect to happen when you did X? What happened?
   - How long did that feel, compared with a clock?
   - Which of these two versions would you play again? (ranked, not scored)
   - Would you play again, and what would bring you back?
   - Name your next goal, your goal for this session, and your long-term goal.
   - What does the reward you just got let you do?
   - Your top three likes and top three dislikes. Ask "why" after any rating.
   - One word for the experience. Where did your interest rise or fall, and why? What do you wish you had known? What did you learn? [Boller and Kapp ch. 9]
5. Metrics: completion rate, time to first success, deaths and quits by location, number of players failing at the same place, rate of use of each mechanic, errors per task. Each metric is tied to a question.
6. Machine passes first: `ldw.py sim` for seeded balance runs and `ldw.py ev` for expected values show which questions are worth a human's hour. Treat them as hypotheses.
7. After the session, write notes with date, build, tester count, observed behaviour apart from interpretation. Log each issue as headline, category, severity (critical, major, minor or note, as in the findings file) and the principle it breaks. Take the severity from three things: how many players met it, what it cost them, and whether they learned to avoid it. Needing your help to go on, losing progress, or believing something worked when it did not is critical even once. Mark each issue as one place or everywhere, and look for its twins on the other screens before you close it. Then review the list with the people who will fix it. Act on problems seen by several testers (principle 29) and on any single severe one. [Hodent 2e ch. 14; severity from Barnum, Usability Testing Essentials ch. 8]
8. Triage a bad result before proposing fixes: "works but not fun" (the mechanics run, the experience falls flat: a design question) or "fun but not playable" (the idea lands, but controls, levels or bugs get in the way: a fit or build question). They need different fixes. Book rule, unverified. [Boeira ch. 11]
9. Pitch fixes through the design, not the tester's suggestion. Change one variable at a time and retest.
10. Forgotten-rule test: a rule testers forget to apply, or apply wrong, more than once in a session is a cut or redesign candidate, even when they say they like it. Book rule, unverified. [Gary ch. 9]
11. Instinct check: record the line casual testers take without coaching. When it loses to the designer's own line, change the game so the natural play wins most of the time, unless that breaks the central tension. Book rule, unverified. [Gary ch. 13]
12. Sort each result as works, fails or mixed. Works: confirm with a second, less friendly group before building on it; testers asking to play again unprompted is the best sign. Fails: drop it and take the next idea. Mixed: retest once with one change, or park it with the rules, frame, core idea and idea list written down and a dated reminder to return. Never leave a mixed design idle with no note. Book rule, unverified. [Gary ch. 10]

Engine-side playtest protocol and the Level Up! questionnaire live in the game-design references of unity-agent, roblox-agent and madnesswright; point to them.

Developer first plays: learn only from the rules, log every question, look-up and winning strategy. Name the main strategies and have one tester play the suspected strongest every game; run extreme bots (buy one thing, hoard, ignore the featured content; R-73); stage rare perfect storms by hand. Home groups hide strategies; use blind testers. [Selinker (ed.), Kobold Guide to Board Game Design, ch. 3.1 p. 86-89]

## Failure patterns

- Test hygiene: the team tests itself, leading questions, intent inferred from watching. [Hodent ch. 14]
- Data without a hypothesis: events logged, no question attached; a metric read as cause. [Hodent ch. 15]
- Developer difficulty judgment: tuning against the team's own skill. [Bauer; Rogers LevelUp]
- Detailed tuning before content is complete. [Bauer 17.1.2.2]
- Rescuing the tester mid-session. [Totten]
- Likert averages and absolute scores presented as precise. [Yannakakis; Shaker]
- Balance claim with no named policy, agent pool or seed. [AI playtesting note]
- Single dramatic quote driving a change. [Gibson]

## Where the books disagree

- One tester repeated over time versus a fresh tester each time: Gibson resolves it by purpose. Ludowright uses fresh testers for onboarding and ending, and repeat testers to track whether a known fix worked.
- Human-like versus strong agents: Yannakakis and Short want imperfect, human-limited agents for experience questions, and strong agents are fine for exploit hunting. Ludowright requires the claim to say which.
- Level Up! uses open questionnaires; Yannakakis and Shaker favour rankings. Ludowright uses rankings for comparisons and open questions for causes.
- Paper first: Boller and Kapp prototype on paper even for digital games (ch. 8); Gibson warns paper misleads on rhythm. Ludowright uses paper for rules and flow, digital for timing.

Related: [levels-and-space](levels-and-space.md), [ux-and-the-brain](ux-and-the-brain.md), [procgen](procgen.md). Feel goes to game-juice (juice-scan, juice-principles). Engine playtest loops go to unity-agent, roblox-agent, madnesswright.
