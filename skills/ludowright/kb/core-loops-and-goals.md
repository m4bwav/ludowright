# Core loops and goals

Answers: what is this game's core loop, what experience and promises does it make, and is the one-pager specific enough to build from. Load it for one-pagers, pitch critique and "what is this game about" reviews. Written 2026-10-29.

## Principles

1. Name the core loop as a verb: the action the player repeats most, which everything else must serve or be cut. [Rogers Level Up! ch. 4; Sellers ch. 7]
2. "Core loop" has no settled definition, so state the sense used: the most-repeated action, the fastest loop, or the most important one. Then list the loop's time scales (seconds, minutes, session, campaign) and check each has a decision. [Sellers ch. 7; Clark ch. 6]
3. Clark's three loops give a one-pager its skeleton: core (the repeated play), context (what changes it from session to session) and cultural (what players do around it). A pitch that fills only the first is a mechanic, not a game. [Clark ch. 6]
4. State the essential experience first, then dynamics, then mechanics (aesthetic target before rules), and test every feature against that experience. [Schell ch. 2-3; Gibson MDA]
5. Check the four elements (mechanics, story, look, technology) for harmony around one theme; a feature that fits none of them is a candidate for cutting. [Schell tetrad]
6. An experience goal is only useful when it names an observable: what players do, say or feel at which moment. "Tense" is a wish; "players hesitate before the last card" is a goal. [Wyman ch. 13; Schell]
7. Goals should be clear, concrete, at both short and long range, related to each other, and chosen by the player where possible. [Schell ch. 3]
8. A player promise is what the pitch, title, art and first minute imply the game will deliver. Review the middle and end against it. [Koster ch. 5; Gibson]
9. Fun as learning is one useful lens: list what the player learns at each stage and when that runs out. Boredom is the diagnostic, so separate too easy, arbitrary, too opaque and learning exhausted before touching numbers. [Koster ch. 3]
10. A good loop has the required parts: preparation, a space, a core mechanic, a range of challenges, real choices and a skill requirement. Scan for the missing one. [Koster ch. 7]
11. Meaningful play means actions are discernable (the player sees the result) and integrated (the result feeds what comes later). An activity whose result never feeds anything is an orphan. [Salen ch. 3]
12. A choice that never changes state is cosmetic, not a decision. [Gibson ch. 1; Salen ch. 6]
13. The first minute should contain a win in the core loop, and a new player should face two or three new things per stage, not all controls at once. [Sellers ch. 7; Rogers ch. 4]
14. Skill-chance and mental-physical positioning should match the audience, and uncertainty types should match them too: lean-forward players want performative challenge, lean-back players want analytic or hidden-information challenge. [Fullerton ch. 11; Costikyan ch. 5]
15. A pitch is specific when it names a verb, a constraint that bends that verb, and a hook that the nearest comparable game lacks. Abstract feature lists and "like X but better" fail that test. [Rogers one-sheet; AI-ideation research 2026-10-29]
16. Put numbers in the vision: session length, number of areas or levels, run length, share of time per activity. Vague visions drift and cannot be rechecked. [Wyman ch. 14; Rogers ten-pager]
17. Overscoping is the common killer. Scope to a vertical slice that proves the loop, and tackle the riskiest unknown first. [Gibson ch. 7; Schell risk list; Lemarchand]
18. Layer goals instead of a difficulty menu: shortcuts for the impatient, a main ending for most, a hidden harder goal for experts. Each player picks their own challenge inside the game. [Yu Part II]
19. Let the world be indifferent and teach through itself. Rewards handed out on a predictable schedule can weaken players' own reasons to play. [Yu Parts II, III]
20. Keep the in-game goal apart from the outcome the game is for (what players can do after play). If the game is not fun, check that its goal is a challenge to overcome, not a task to finish. [Boller and Kapp ch. 5]
21. Choose campaign or endless on purpose: skill training and habit building want a campaign with an end the player can reach and leave; a known outcome wants a scripted path, an unknown one an emergent play space. [Burke, Gamify, ch. 7; book rule, unverified]
22. Pay income only for what survived the threat: after each attack or night, buildings and units still standing pay out, so defence and economy are one decision and a loss shrinks the next turn's budget. Keep the payout readable before the threat starts, so the player can see what is at stake. [harvest: Thronefall, 2026-11-23]
23. A system the player drives can also run itself: an auto mode (auto-steer, autopilot, demo walk) lets the player watch the system work hands-off before taking control, and gives a lean-back player a way to enjoy the toy. Put it beside the few essential controls, off by default, and let any input take control back. [The Wandering House by blendi, patch.gg, Patch licence, read 2026-12-13; one game, design read only] <!-- harvestwright: patch-wandering-house https://patch.gg/blendi/the-wandering-house tier B 2026-12-13 -->

## How to apply

The one-pager fields (the engine-side template lives in the game-design references of the engine plugins; do not copy it here):

1. Working title, platform, audience, session length.
2. Core loop as one verb plus the cycle around it (verb, result, spend or upgrade, new situation). Give the loop's time scale.
3. Experience goal with its observable (principle 6).
4. Three or four player promises, each testable by a scene or a number.
5. Constraint and hook: what bends the verb, and what the nearest comparable lacks.
6. Progression and goals: short, mid, long, and who chooses them.
7. Systems list, each with a reason it serves the goal (an idle system is a cut candidate).
8. Scope: slice, content volume, riskiest unknown and how it is tested first.
9. Risks, and two or three contrasting alternatives that differ in verb or constraint, not in theme.

Specificity test for a pitch (run it on any one-pager, including ours):

- Can the core verb be said in one or two words, and is it not "explore", "manage" or "build" alone?
- Does the constraint make the verb costly or interesting (limited hand, shared resource, timer, risk)?
- Would swapping the theme leave the design unchanged? If yes it is generic.
- Does the hook differ from the comparable game in the mechanic, not the setting?

Review procedure for an existing game:

1. Write the loop as a verb and time scales from docs and code, not from the marketing text.
2. List the promises, then find the scene, card or system that delivers each. An undelivered promise is a finding.
3. Run the required-element scan (principle 10) and the learning runway: list what is newly learnable per stage and flag long stretches with nothing new.
4. Mark each player choice as state-changing or cosmetic.
5. State the experience goal's observable and whether any data or test could show it. If not, mark `needs-playtest`.

`ldw.py` does not help here; the numbers come in [balance-and-economy](balance-and-economy.md).

## Fundamental tension

Name the game's central tension in one sentence: the pull between two things the player wants and cannot both have. Then rate every mechanic against it: reinforces, neutral or weakens. Cut or defer each one that weakens it, and question the neutral ones when scope is tight. A design with no tension sentence is not ready for content work. Book rule, unverified. [Gary ch. 12]

## Loops versus arcs

- A loop is a cycle the player runs many times and keeps learning from; an arc is a cycle meant to be run once (a puzzle, a mission, a scripted scene) that delivers a payload and then goes stale. [Cook, Lost Garden "Loops and arcs" 2012]
- Strip-the-arcs test: mentally remove puzzles, missions and story beats. If the loops alone still hold attention, the core is sound; if nothing is left, the game is a content treadmill. Content that is dull on a second play was an arc. [Cook 2012]
- Skill chains for ordering: break each skill into small units of action, rule, feedback and learning, and draw which unit needs which. Unlock and tutorial order follows the graph; a unit needed before it is taught is an onboarding gap, a unit nothing builds on is a cut candidate. [Cook, skill atoms; read from secondary accounts only, the original essay was unreachable]

## Failure patterns

- Verb soup: the loop cannot be said as one verb; docs list five equal activities. Symptom: no cut rule, features pile up. [Rogers; Sellers]
- Mechanic without a game: only the core loop exists; no context or cultural loop, so session two looks like session one. [Clark ch. 6]
- Generic pitch: swap the setting and the doc still reads true; comparables carry the whole hook. [AI-ideation research]
- Wish goal: "feels epic" with no observable or number. [Wyman ch. 13]
- Broken promise: art or text sells one thing, mechanics teach another (dressing mismatch). [Koster ch. 5]
- Cosmetic choices: options that change only labels or looks and are presented as decisions. [Gibson ch. 1]
- Orphan mechanic: activity whose result never feeds anything. [Salen ch. 3]
- Idle system: feature players can skip with no effect on outcomes. [Sellers ch. 5]
- Stalled runway: the game continues after nothing new can be learned; the middle repeats. [Koster ch. 3; Sellers flat middle]
- Count inflation: updates add more of the same element with no new pattern. [Koster ch. 4]
- Front-loaded tutorial: every control shown at once, or a new rule introduced under danger. [Gibson ch. 12; Sellers]
- Overscope: content volume out of proportion to team, no slice, riskiest tech last. [Gibson ch. 7; Wyman]
- Audience mismatch: analytic-heavy design pitched at action or casual players, or the reverse. [Costikyan ch. 5]
- Wrong skill tested: a mechanic rewards a skill the game is not about (a timer in a knowledge game rewards fast readers). [Boller and Kapp ch. 5]
- Luck decides the winner: turn order or a lucky sequence settles results where the real task has no chance; players drop games they read as luck. [Boller and Kapp ch. 5]

## Where the books disagree

- What fun is: Schell says pleasure with surprise, Koster says learning, Sylvester separates emotion triggers. Ludowright treats them as lenses on one question and uses learning for runway checks, pleasure and surprise for moment checks. They disagree in vocabulary more than in advice.
- Fiction versus system: Koster says fiction dressing wears off and the system carries long-run value; Schell treats story as one of four equal elements. We weigh the system first in a review, and use the tetrad to check the dressing does not contradict it.
- Locked scope versus live change: Lemarchand wants scope fixed after preproduction, Wyman wants fast live changes in social games. Ludowright picks by game type: lock for premium single-player, allow change for live service.


## Shaping verb against a visible target

A pattern seen in a commercial web platformer demo (observed 2026-11-19, one game, unverified beyond it): the core verb reshapes the ground itself, and each beat asks the player to make the ground match a faint target outline.

- The target is drawn in the world, so the goal needs no text. The player compares shape to shape.
- Score the match as one continuous error, such as the mean height gap over the target span, not a pass or fail per point. Map it between two thresholds: below the good line counts as a full match, above the bad line as no match, and the band between gives partial credit or a "nearly" signal.
- Keep the thresholds forgiving. Free-hand shaping is imprecise, and a strict line turns a creative verb into a pixel hunt. Tune them by playtest, starting loose.
- Offer more than one input route to the same verb (drag with a pointer, hold a key to raise or lower, a body action like a stomp). Each route suits a device or a mood, and all feed the one error score, so levels never depend on the route.
- Review checks: is the target readable against the terrain; does the score move smoothly as the shape improves; can every route reach a full match; is any route strictly better (a dominant route, see [systems-and-loops](systems-and-loops.md)).

Related: [systems-and-loops](systems-and-loops.md), [balance-and-economy](balance-and-economy.md), [uncertainty](uncertainty.md), [production-and-scope](production-and-scope.md), [review-heuristics](review-rubric.md). Feel and juice go to game-juice's juice-scan and juice-principles. The one-pager, beat chart and playtest protocol templates live in the game-design references of unity-agent, roblox-agent and madnesswright; point to them rather than copying.
