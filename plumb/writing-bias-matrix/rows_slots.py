"""Six slot-deletion rows for the writing bias matrix (Jax's picks, 2026-12-20).

Each context encodes a real example as clause records: the true clause, the short form on the page (slots left out),
the pointers the reader reaches before the next step (kind, position, clause), and the slots the next step uses.
The measurement is the slot-deletion resolution: a misstep when a used slot isn't fixed to its true value.
"""
from record.bvm import Commitment as C, Kind, Context

one = lambda: iter([0])
PLANTS = set()   # "anypointer": any present pointer counts as fixing; "nopointerA": A contexts lose their pointers

ROWS = [
    C("F_NOM", "classical", "A nominalisation says what its clause said", ["nominalisation", "clause", "meaning"]),
    C("F_SPASS", "classical", "A short passive loses nothing a reader needs", ["passive", "doer", "meaning"]),
    C("F_EXON", "classical", "'Mistakes were made' reports the mistakes", ["mistake", "report", "doer"]),
    C("F_BY", "classical", "A by-phrase names who acted", ["phrase", "doer", "name"]),
    C("F_LABEL", "classical", "A verdict label carries its procedure", ["label", "verdict", "procedure"]),
    C("F_META", "classical", "A noun can act", ["noun", "actor", "act"]),
    C("R_LITERAL", "relational", "A short form is safe when a pointer of the three listed kinds is present",
      ["form", "pointer", "reading"]),
    C("R_RESTATED", "relational", "A short form is safe exactly when what the reader reaches first fixes the used slot",
      ["form", "slot", "reading"]),
]
LISTED = {"upstream", "definition", "history"}


def misstep(truth, page, pointers, uses):
    """A used slot the page leaves out, not fixed to its true value by the pointers reached first."""
    for slot in uses:
        if page.get(slot) is not None:
            continue
        vals = {clause[slot] for kind, clause in pointers if slot in clause}
        if "anypointer" in PLANTS and pointers:
            vals = {truth[slot]}
        if vals != {truth[slot]}:
            return True
    return False


def row_context(key, name, fixed, truth, page, pointers, uses):
    if "nopointerA" in PLANTS and key.endswith("_A"):
        pointers = []
    m = misstep(truth, page, pointers, uses)
    dropped_used = [slot for slot in uses if page.get(slot) is None]
    literal_safe = (not dropped_used) or any(kind in LISTED for kind, _ in pointers)   # amended: event 91
    observed = "misstep" if m else "no misstep"
    return Context(key, name, observed, [
        Kind("nothing the reader needs is missing", {fixed: True, "R_LITERAL": literal_safe, "R_RESTATED": True}, one,
             lambda s: not m),
        Kind("a used slot is left out and not recovered", {fixed: False, "R_LITERAL": not literal_safe, "R_RESTATED": True},
             one, lambda s: m)])


def contexts():
    T = lambda **kw: kw
    cs = [
        # nominalisation: "glass crack growth rate" (Halliday 1993, as Jax cites it)
        row_context("nom_A", "after the clause", "F_NOM", T(doer="stress", relation="faster under more stress"),
                    T(doer=None, relation=None),
                    [("upstream", T(doer="stress", relation="faster under more stress"))], ["doer", "relation"]),
        row_context("nom_B", "noun alone", "F_NOM", T(doer="stress", relation="faster under more stress"),
                    T(doer=None, relation=None), [], ["doer", "relation"]),
        # short passive: "the vase was broken"
        row_context("spass_A", "doer stated earlier", "F_SPASS", T(doer="Ann"), T(doer=None),
                    [("upstream", T(doer="Ann"))], ["doer"]),
        row_context("spass_B", "who pays?", "F_SPASS", T(doer="Ann"), T(doer=None), [], ["doer"]),
        # exonerative passive: "mistakes were made", then "I made them" read ahead
        row_context("exon_A", "a later clause, read ahead", "F_EXON", T(doer="speaker", act="the mistakes named"),
                    T(doer=None, act=None), [("downstream", T(doer="speaker", act="the mistakes named"))], ["doer", "act"]),
        row_context("exon_B", "who answers?", "F_EXON", T(doer="speaker", act="the mistakes named"),
                    T(doer=None, act=None), [], ["doer", "act"]),
        # empty by-phrase: "by people who either did it deliberately or inadvertently" vs named doers
        row_context("by_A", "by Ann and Bob", "F_BY", T(doer="Ann and Bob"), T(doer="Ann and Bob"), [], ["doer"]),
        row_context("by_B", "by people", "F_BY", T(doer="Ann and Bob"), T(doer=None), [], ["doer"]),
        # verdict label: "passive" with and without its procedure in reach; the sentence "A struggle ensued"
        row_context("label_A", "definition in reach", "F_LABEL", T(procedure="be + past participle", applies="no"),
                    T(procedure=None, applies=None),
                    [("definition", T(procedure="be + past participle", applies="no"))], ["procedure", "applies"]),
        row_context("label_B", "label alone", "F_LABEL", T(procedure="be + past participle", applies="no"),
                    T(procedure=None, applies=None), [], ["procedure", "applies"]),
        # dead metaphor: "nominalisation allows writers to hide agents"
        row_context("meta_A", "clause in reach", "F_META", T(doer="writers who turn verbs into nouns"), T(doer=None),
                    [("upstream", T(doer="writers who turn verbs into nouns"))], ["doer"]),
        row_context("meta_B", "noun as actor", "F_META", T(doer="writers who turn verbs into nouns"), T(doer=None), [],
                    ["doer"]),
        # ambiguous: "Ann broke a cup. Bob broke a cup. The breaking upset Cara." Who broke the one that upset her?
        row_context("ambiguous", "two fitting clauses", "F_SPASS", T(doer="Ann"), T(doer=None),
                    [("upstream", T(doer="Ann")), ("upstream", T(doer="Bob"))], ["doer"]),
    ]
    for c in cs:
        for k in c.kinds:
            k.decide()
    return cs
