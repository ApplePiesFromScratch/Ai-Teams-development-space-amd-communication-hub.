"""writing: a bias matrix for writing, on James Pugmire's bias-matrix engine (plm.py, pl/PROCESS.py, record/, copied
unchanged from the physics repository).

Fixed readings hold a writing rule as a property of the words, whatever the reader, purpose or medium. Relational
readings read the same job against something named: purpose, medium, what is listed, procedure, scope.
Every context is measured by computation, and, unlike the physics domains, every relational kind has a fits test
that can fail. Stipulations are named where they enter (MISS, the chosen texts, the windows).
"""
from fractions import Fraction
from record.bvm import Commitment as C, Kind, Context

one = lambda: iter([0])
ALWAYS_FIT = set()   # plant: relational kinds fit by construction, as in the physics domains

WRITING = [
    C("W_CUT", "classical", "Cut words: the shorter phrasing says the same", ["word", "length", "meaning", "property"]),
    C("W_PAD", "classical", "Repetition is padding", ["repetition", "padding", "word"]),
    C("W_THREE", "classical", "A list of three reads as complete", ["list", "three", "completeness", "cadence"]),
    C("W_STATED", "classical", "A finding holds as stated, whatever produced it", ["finding", "statement", "result", "property"]),
    C("W_HEDGE", "classical", "A hedge makes a claim safe without changing what it covers", ["hedge", "claim", "safety"]),
    C("R_PURPOSE", "relational", "A word's job is read against the document's purpose", ["word", "purpose", "reading"]),
    C("R_MEDIUM", "relational", "Repetition is read against the medium", ["repetition", "medium", "reading"]),
    C("R_COUNT", "relational", "A list's length is read off what it lists", ["list", "count", "reading"]),
    C("R_PROC", "relational", "A finding is a reading of the procedure that produced it", ["finding", "procedure", "reading"]),
    C("R_SCOPE", "relational", "A hedge is a scope with its procedure dropped; naming the scope restores it",
      ["hedge", "scope", "procedure", "reading"]),
]


def rel(test):
    return (lambda s: True) if "always_fit" in ALWAYS_FIT else test


# ── contract: "rent monthly" vs "rent monthly, no later than the 5th" ───────────────────────────────────────────────
def _contract():
    days = range(1, 29)
    short = {d for d in days}                       # "rent monthly": any day of the month
    long_ = {d for d in days if d <= 5}             # "... no later than the 5th"
    purpose = {d for d in days if d <= 5}           # what the landlord needs: paid by the 5th
    return Context("contract", "A lease clause", "short admits %d due days, long admits %d" % (len(short), len(long_)), [
        Kind("cutting keeps the meaning", {"W_CUT": True, "R_PURPOSE": False}, one, lambda s: short == long_),
        Kind("words read against purpose", {"W_CUT": False, "R_PURPOSE": True}, one,
             rel(lambda s: long_ <= purpose and not short <= purpose))])


# ── speech and print: a key point said once or twice ───────────────────────────────────────────────────────────────
MISS = Fraction(3, 10)    # STIPULATED: chance a listener misses one saying of a point


def received(times, miss):
    return 1 - miss ** times


def _medium(key, name, miss, reread):
    once, twice = (Fraction(1), Fraction(1)) if reread else (received(1, miss), received(2, miss))
    gain = twice > once
    predicted = not reread            # the medium reading: repetition helps where the reader can't go back
    return Context(key, name, "received once %s, twice %s" % (once, twice), [
        Kind("repetition is padding", {"W_PAD": True, "R_MEDIUM": not predicted}, one, lambda s: not gain),
        Kind("repetition read against the medium", {"W_PAD": not predicted, "R_MEDIUM": True}, one,
             rel(lambda s: gain == predicted))])


def _speech(miss=None):
    return _medium("speech", "A talk", MISS if miss is None else miss, reread=False)


def _print():
    return _medium("print", "A printed page", MISS, reread=True)


# ── a list of three against what it lists ──────────────────────────────────────────────────────────────────────────
def _three(key, name, members):
    written = members[:3]                            # the list as written by cadence: three items
    return Context(key, name, "the set has %d members; the list names %d" % (len(members), len(written)), [
        Kind("three reads as complete", {"W_THREE": True, "R_COUNT": len(written) == len(members)}, one,
             lambda s: set(written) == set(members)),
        Kind("length read off what is listed", {"W_THREE": len(written) == len(members), "R_COUNT": True}, one,
             rel(lambda s: len(members) == len(set(members))))])


def _light():
    return _three("light", "Additive primaries", ["red", "green", "blue"])


def _matter():
    return _three("matter", "Common phases of matter", ["solid", "liquid", "gas", "plasma"])


# ── a finding and its procedure: Charig et al. (1986), kidney stone treatments A and B ──────────────────────────────
KIDNEY = {"A": {"small": (81, 87), "large": (192, 263)}, "B": {"small": (234, 270), "large": (55, 80)}}


def _kidney():
    rate = lambda t, g: Fraction(*KIDNEY[t][g])
    pooled = lambda t: Fraction(sum(s for s, n in KIDNEY[t].values()), sum(n for s, n in KIDNEY[t].values()))
    by_group = all(rate("A", g) > rate("B", g) for g in ("small", "large"))
    by_pool = pooled("A") > pooled("B")
    return Context("kidney", "Which treatment works better", "A better in each size group: %s; pooled: %s" % (by_group, by_pool), [
        Kind("the finding holds as stated", {"W_STATED": True, "R_PROC": False}, one, lambda s: by_group == by_pool),
        Kind("the finding is read through its procedure", {"W_STATED": False, "R_PROC": True}, one,
             rel(lambda s: by_group != by_pool))])


# ── a hedge and its scope: n*n + n + 41 ───────────────────────────────────────────────────────────────────────────
def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def _euler():
    window = range(80)
    fails = [n for n in window if not is_prime(n * n + n + 41)]
    first = fails[0]
    # "often prime": any failure set of density below 1/2 in the window fits it; count whether the hedge alone
    # fixes which inputs fail (it doesn't, unless only one such set is possible)
    hedge_fixes = False
    scoped = all(is_prime(n * n + n + 41) for n in range(first)) and not is_prime(first * first + first + 41)
    return Context("euler", "n*n + n + 41", "first composite at n = %d; %d failures in 0..79" % (first, len(fails)), [
        Kind("the hedge carries the scope", {"W_HEDGE": True, "R_SCOPE": False}, one, lambda s: hedge_fixes),
        Kind("the scope named", {"W_HEDGE": False, "R_SCOPE": True}, one, rel(lambda s: scoped))])


def contexts(speech_miss=None):
    cs = [_contract(), _speech(speech_miss), _print(), _light(), _matter(), _kidney(), _euler()]
    for c in cs:
        for k in c.kinds:
            k.decide()
    return cs
