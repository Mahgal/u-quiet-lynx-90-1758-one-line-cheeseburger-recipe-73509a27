#!/usr/bin/env python3
"""One-line cheeseburger recipe.

Draft was a generic brioche-and-cheddar burger. Revised toward the
classic fast-food build the judge brief asks for: soft toasted bun,
American cheese, pickles, diced onion, ketchup, mustard, and the
one-minute wrap that steams it into one bite.
"""
import os, sys
ENTRY = 'Toast a soft bun, sear a salted beef patty, melt American cheese on it, add pickles, diced onion, ketchup and mustard, then wrap one minute to steam.'
def audit(text):
    checks=[]
    checks.append(("one line", "\n" not in text))
    checks.append(("length <=160", len(text)<=160))
    for k in ["patty","american cheese","bun","pickles","mustard"]:
        checks.append((f"has {k}", k in text.lower()))
    return checks
def main(argv):
    if "--selftest" in argv:
        failed=[n for n,ok in audit(ENTRY) if not ok]
        for n,ok in audit(ENTRY): print(f"{'ok' if ok else 'FAIL'} {n}")
        print(f"chars={len(ENTRY)}")
        print("selftest failed: "+", ".join(failed) if failed else "selftest passed")
        return 1 if failed else 0
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
    p=os.path.join(out,"entry.txt")
    open(p,"w",encoding="utf-8",newline="\n").write(ENTRY+"\n"); print(p); return 0
if __name__=="__main__": raise SystemExit(main(sys.argv[1:]))
