# What breaking DPL taught me (2026-12-20)

## 1. Stability in DPL v1 was bought with a free record

Charge the record what DPL's own L6 says a copy costs (r per entry), and R1 follows: after cap + 1
transitions, whatever they were, nothing holds. In v1 a pattern can hold forever (`R1_free_record_stable`) only
because remembering costs nothing. So v1's stable patterns rest on its biggest zero-cost distinction. Lean: R1,
both directions, ledger event 64.

## 2. The only way back to stability is to put the history outside

With a costed record, a configuration can hold again only by venting old record entries outward along with old
steps. R2: nothing is lost (vented ++ kept = record), and what stays inside is bounded by cap / r. What
emerged, and I didn't design it: memory and structure share one budget. Every entry of history kept inside is
room an active structure can't use. The history doesn't disappear. It ends up in what was vented, out in the
context. That's the text's "loaded history" read from the outside: the context carries the record that the
configuration can't afford to keep.

## 3. Cascades appear only when the sink costs

Give vented demand somewhere to stay (a shared field that lowers everyone's available gradient until it's
absorbed), and reconfigurations stop being independent. With an instant sink the Fano factor sits near 1, as
for independent events. With a slow sink it's 1.4 to 5.3, in 20 of 20 seeds (F1, event 65). Uncouple the field
and the effect is gone in all 20 (the plant). I didn't code cascades. They come out of one change: venting
stopped being free. In two seeds I looked at more closely, up to 29 of 40 configurations reconfigure in a single
tick, and big bursts recur after quiet stretches of roughly 45 to 100 ticks. That looks like a charge and
discharge cycle, but it's unsealed and from two seeds only (event 66), so it's OPEN.

So the text's "reconfiguration cascades" were missing from v1 for a mechanical reason: v1 dropped the sink's
cost. A model with a free sink can't show cascades, and then cascades look like something extra that needs its
own explanation.

## 4. My wording reified the pattern, and the word lints passed it

"A pattern is a loaded history", "the pattern keeps", "a pattern stops feeling its context". In DPL nothing acts.
There are functions of a history and a context, and readings of the pair. The v2 docs say it that way. The lints
passed the v1 wording (event 61), which is the third time a word list has missed what it was built to catch.

## 5. Holding DPL to its own standard reaches its checker too

Lean copies hypotheses freely, which is the contraction DPL says costs (Z5). DPL's theorems are readings in
Lean's cut. Any checker I'd swap in would need holding to the same standard, and I don't know one that meets it.
That's named, not solved.

## Still free in v2 (the zero-cost distinctions left)

Z3 the sharp threshold, Z4 two-valued readings, Z5 the checker, Z6 zero costs allowed in the core (v2's
sealed claims assume r >= 1 and costs >= 1, but the definitions still permit 0). Next breaks, in order: Z4 (a
reading for overflow inside DPL), then Z3 (a boundary that costs to keep).
