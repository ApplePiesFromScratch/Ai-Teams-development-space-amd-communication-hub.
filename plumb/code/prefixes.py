# Recover each sealed KILL_LINES.md state from the final file: every sealed hash in the ledger
# whose path ends in KILL_LINES.md must equal the sha256 of some line-boundary prefix of the final file.
# usage: prefixes.py LEDGER KILL_LINES.md [--plant]   (plant: flip one byte of the file; every match must vanish)
import hashlib, json, sys
led, path = sys.argv[1], sys.argv[2]
b = open(path, "rb").read()
if "--plant" in sys.argv: b = b[:100] + bytes([b[100] ^ 1]) + b[101:]
cuts = {hashlib.sha256(b[:i + 1]).hexdigest(): b[:i + 1].count(b"\n") for i, c in enumerate(b) if c == 10}
cuts[hashlib.sha256(b).hexdigest()] = b.count(b"\n")
miss = 0
for line in open(led):
    e = json.loads(line)
    for p, h in (e.get("files") or {}).items():
        if p.endswith("KILL_LINES.md"):
            n = cuts.get(h)
            print(f"event {e['n']:>2}: {'first ' + str(n) + ' lines' if n is not None else 'NO PREFIX MATCHES'}")
            miss += n is None
sys.exit(1 if miss else 0)
