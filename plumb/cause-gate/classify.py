import os, re, subprocess, sys
SETS = {"DPL3": ("~/selfcheck/v3/lean/DPL3.lean", "DPL3", "~/selfcheck/v3/lean/plants"),
        "Slots": ("~/selfcheck/slot/lean/Slots.lean", "Slots", "~/selfcheck/slot/lean/plants"),
        "Promote": ("~/selfcheck/promote/lean/Promote.lean", "Promote", "~/selfcheck/promote/lean/plants")}
def ns_of(src):
    m = re.findall(r"^end (\w+)\s*$", src, re.M); return m[-1]
for name, (main, _, pdir) in SETS.items():
    main = os.path.expanduser(main); pdir = os.path.expanduser(pdir)
    src = open(main).read(); ns = ns_of(src); body = src.rsplit(f"end {ns}", 1)[0]
    for f in sorted(os.listdir(pdir)):
        p = f"/tmp/cls_{name}_{f}"; open(p, "w").write(body + "\n" + open(os.path.join(pdir, f)).read() + f"\nend {ns}\n")
        r = subprocess.run(["lean", p], capture_output=True, text=True)
        out = (r.stdout + r.stderr).strip()
        first = re.split(r"\n(?=\S+\.lean:\d+:\d+: )", out)[0] if out else "(no error)"
        print(f"### {name}/{f}\n{first[:600]}\n")
