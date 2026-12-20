# Cult mechanics, mapped as a bias loop

Asked by James (2026-12-20): find cult mechanics; his reading is a bootstrap onto an existing
parameter, blown out with a bias loop. Aim: recognise the loop and break it. Not a guide to running one.
Paired with Jax's narrative map (four conditions, claimed jointly necessary).

## Sources opened
- Lifton's eight criteria (Thought Reform and the Psychology of Totalism, 1961), as listed at
  https://en.wikipedia.org/wiki/Thought_Reform_and_the_Psychology_of_Totalism
- Festinger et al., When Prophecy Fails (1956), five conditions, plus the criticism and fabrication
  allegations: https://en.wikipedia.org/wiki/When_Prophecy_Fails
- Dawson 1999, review of 13 groups after failed prophecy: https://Www.Gwern.net/doc/sociology/1999-dawson.pdf
- Lofland-Stark conversion model and its test record: https://hirr.hartfordinternational.edu/articles/4219
- Björkmark, Nynäs & Koskinen 2021, 18 people leaving high-cost groups: https://pmc.ncbi.nlm.nih.gov/articles/PMC9569318/

## The mechanic, as operations (not as a thing a group "has")
1. Attach. The entry point is a parameter the person already holds and does not test: a strain or
   unmet need, a seeking stance, a fixed belief about self or world (Lofland-Stark's predisposing
   tension and seeker identity; Lifton's sacred science once inside). Affective bonds with members
   form first; bonds with outsiders thin (Lofland-Stark situational steps). The doctrine arrives
   riding on ties, so testing it costs a relationship.
2. Filter. Information in and out is controlled (milieu control); outsiders and leavers lose
   credibility (dispensing of existence). Against-evidence is not refuted, it is never read.
3. Read. Every event gets the group's reading: coincidences as omens (mystical manipulation),
   loaded language with thought-ending phrases, contrary experience reinterpreted (doctrine over person).
4. Rationalise. When a clear failure gets through, the reading is rewritten and the conclusion kept:
   spiritualisation, test of faith, followers' error (Dawson). Only 4 of 13 groups recruited harder
   after failure; most rationalised, and quick confident leadership mattered most. Only one collapsed.
5. Charge for leaving. Confession material, guilt and purity demands, shunning, and identity fused
   with the group make each round of staying raise the price of leaving (Lifton; Björkmark et al.).

## Toy test of Jax's four conditions (sealed in SEAL.md before code)
Encoding in SEAL.md; code loop.py (E1, E2) and coupled.py (E3, exploratory, written after E1).
72 parameter cells x 20 seeds (the seal said 108; 3x3x2x2x2 is 72, my arithmetic slip).

| conditions on | E1 RUNS | E3 RUNS | E3 RETAINED | E3 DISSOLVED |
|---|---|---|---|---|
| all four | 72 | 72 | 0 | 0 |
| any one off (worst) | 72 | 54 (C2 off) | 17 | 1 |
| C3 + C4 only (selection named, anchor tested) | 72 | 0 | 36 | 36 |
| C3 only | 72 | 0 | 0 | 72 |
| C4 only | 0 | 0 | 36 | 36 |
| none | 0 | 0 | 0 | 72 |

- K1 HELD: all four on, the loop runs in every cell; failures that get through are rationalised
  (1 to 60 per run, median 23.5) and belief does not fall.
- K2 KILLED: removing any single condition does not dissolve the loop, in either encoding. In an
  additive encoding the conditions substitute: the loop runs when the summed pull beats the world's
  drift (C2 alone runs iff a > 0.15). A strict conjunction needs each condition to gate the others,
  which is a claim about coupling, and real groups would have to show it.
- K3 HELD: the cost of turning back (C4) moves people between RETAINED and DISSOLVED and leaves
  belief alone. Staying and believing are two loops. Björkmark et al. report the same split in
  people: leaving in body came long before leaving in mind, and loss of family held people in.
- K4 KILLED: making commitment feed the rationalising (Festinger's condition 2) changed no verdict.
- E3 (coupled): procedure order: SEAL.md pushed, E1/E2 run (event 94), then I read those results and
  wrote E3 to test one coupling they pointed to, without a new seal (event 95). When the reading leans on the anchor, the fixed anchor is
  the carrier and hiding the selection is what shields it from test. Naming what was left out AND
  testing the anchor dissolves belief even with the reading still running; if leaving is costly,
  half the cells then stay in without belief.

## What breaks it (from the sources, matched to the operations)
- Filter off: new ties and contexts outside the group were described as vital (Björkmark et al.).
- Anchor tested: the fixed parameter is checked, not argued around.
- Price of leaving lowered: peer support, therapy, somewhere to go. In the toy this ends retention
  without belief, which the toy says is a separate job from ending belief.
- Disconfirmation alone is weak: Dawson's groups mostly absorbed it.

## Limits
Toy numbers chosen by me; every necessity result here is CONDITIONAL on encoding and magnitudes.
Festinger's case is disputed, including fabrication allegations; Dawson's review is the better base.
Björkmark et al. is 18 self-selected people. Lofland-Stark's predisposition steps tested poorly.
