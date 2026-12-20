"""Q4/Q5: hand-encoded cases. Edge (a, b): a was produced from b. Encoding fixed in SEAL.md."""
import sys

def has_cycle(edges):
    nodes = {n for e in edges for n in e}; adj = {n: [] for n in nodes}
    for a, b in edges: adj[a].append(b)
    state = {}
    def dfs(n):
        state[n] = 1
        for m in adj[n]:
            if state.get(m) == 1 or (m not in state and dfs(m)): return True
        state[n] = 2; return False
    return any(n not in state and dfs(n) for n in nodes)

def reify(t, edges): return [e for e in edges if e[0] != t]
def promote(t, x, edges): return edges + [(x, t)]

PLANT = sys.argv[1] if len(sys.argv) > 1 else None

# name: (provenance edges, term promoted, what it is promoted over, or None for a control)
CASES = {
  "higgs_gives_mass": ([("yukawa", "m_measured"), ("yukawa", "SM_lagrangian"), ("yukawa", "vev"),
                        ("m_measured", "detector_frame"), ("vev", "SM_lagrangian")], "yukawa", "m_measured"),
  "the_top_mass": ([("top_mass", "raw_events"), ("top_mass", "scheme"), ("top_mass", "MC_calibration"),
                    ("raw_events", "detector_frame")], "top_mass", "raw_events"),
  "proton_as_binding_of_quarks_gluons": ([("quarks_gluons", "QCD_lagrangian"), ("m_proton_lattice", "QCD_lagrangian"),
                    ("m_proton_lattice", "lattice_spacing_extrapolation"), ("m_proton_lattice", "input_masses")],
                    "quarks_gluons", "QCD_lagrangian"),
  "lean_proof_as_prior_truth": ([("theorem", "proof_term"), ("proof_term", "kernel_rules"),
                    ("proof_term", "stipulated_axioms")], "theorem", "kernel_rules"),
  "ctl_yukawa_fitted": ([("yukawa", "m_measured"), ("yukawa", "SM_lagrangian"), ("yukawa", "vev")], "yukawa", None),
  "ctl_top_pole_scheme": ([("top_mass", "raw_events"), ("top_mass", "scheme")], "top_mass", None),
  "ctl_lattice_reproduces": ([("m_proton_lattice", "QCD_lagrangian"), ("m_proton_lattice", "input_masses")], "m_proton_lattice", None),
  "ctl_kernel_accepted": ([("theorem", "proof_term"), ("proof_term", "kernel_rules")], "theorem", None),
}

ok = True
for name, (edges, t, x) in CASES.items():
    full = promote(t, x, edges) if x else edges
    erased = promote(t, x, reify(t, edges)) if x else reify(t, edges)
    reify_alone = reify(t, edges)
    if PLANT == "noprov":  # plant: the check reads the erased graph even when the chain is kept
        full = erased
    f, e, r = has_cycle(full), has_cycle(erased), has_cycle(reify_alone)
    want_f = x is not None
    good = (f == want_f) and not e and not r
    ok &= good
    print(f"{name:36s} full:{'FLAG' if f else 'ok  '}  erased:{'FLAG' if e else 'ok  '}  reify-alone:{'FLAG' if r else 'ok  '}  {'as sealed' if good else 'KILL LINE FIRES'}")
print("Q4/Q5:", "HELD" if ok else "FIRED"); sys.exit(0 if ok else 1)
