#!/usr/bin/env python3
import hashlib, os, re, sys

def main():
    if len(sys.argv) != 2:
        print("usage: verify_design.py CUSTOM_DESIGN.md"); return 2
    path = sys.argv[1]
    fails, warns = [], []
    if "/workspace/Republic/" in os.path.abspath(path):
        fails.append("staged under /workspace/Republic/; stage it outside that home")
    try:
        data = open(path, "rb").read()
    except OSError as e:
        print("FAIL cannot read %s: %s" % (path, e)); print("RESULT: FAIL"); return 1
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        print("FAIL file is not valid UTF-8"); print("RESULT: FAIL"); return 1
    if data.startswith(b"\xef\xbb\xbf"):
        fails.append("file starts with a UTF-8 BOM")
    if b"\r" in data:
        fails.append("file contains CR characters; use LF line endings")
    parts = re.split(r"(?:^|\n\n)===== SECTION ([^ ]+) =====\n", text)
    names = parts[1::2]
    bodies = parts[2::2]
    loose = len(re.findall(r"^===== SECTION ", text, re.M))
    if not names:
        fails.append("no section markers '===== SECTION <name>.md =====' found")
    elif parts[0] != "":
        fails.append("text before the first section marker")
    if loose != len(names):
        fails.append("%d section marker lines but only %d parsed; each marker after the first needs one blank line before it" % (loose, len(names)))
    dup = sorted({n for n in names if names.count(n) > 1})
    if dup:
        fails.append("duplicate section names: " + ", ".join(dup))
    secs = dict(zip(names, bodies))
    def pick(cands):
        hit = [c for c in cands if c in secs]
        return hit
    goal = pick(["goal.md", "081-skill-goal.md"])
    review = pick(["outside-review.md", "080-skill-outside-review.md"])
    capab = [n for n in names if "capability" in n or "platform-facts" in n]
    if len(goal) != 1:
        fails.append("need exactly one dedicated goal section (goal.md or 081-skill-goal.md); found %d" % len(goal))
    elif len(secs[goal[0]].strip()) < 20:
        fails.append("goal section is empty or too short")
    if len(review) != 1:
        fails.append("need exactly one outside-review section (outside-review.md or 080-skill-outside-review.md); found %d" % len(review))
    else:
        rb = secs[review[0]]
        if not re.search(r"^\s*\d+\.\s+\S", rb, re.M):
            fails.append("outside-review section has no numbered checklist items")
        if "PAYLOAD-SHA256" not in rb or "OVERALL:" not in rb:
            fails.append("outside-review section must state the reply form (PAYLOAD-SHA256 first line, OVERALL last line)")
    if not capab:
        warns.append("no capability-check section; Framer would fall back to the Republic platform-facts section")
    if not any(re.search(r"overview|bot|architecture|role|topology|decision|constitution|prompt", n) for n in names):
        fails.append("no overview, bots, architecture, roles, topology, decisions, or prompt section")
    for n, b in secs.items():
        if not b.strip():
            fails.append("section %s is empty" % n)
    ph = [r"\bTODO\b", r"\bTBD\b", r"\bFIXME\b", r"\bXXX\b", r"\?\?\?",
          r"<\s*(?:\.\.\.|(?![YMDHhmsS\-_]+>)[A-Z][A-Z0-9_\-]{2,40}|(?i:insert|your|placeholder|fill)[^>\n]*)\s*>",
          r"\{\{[^}\n]*\}\}", r"\[(?:INSERT|PLACEHOLDER|FILL)[^\]\n]*\]"]
    for p in ph:
        for m in re.finditer(p, text, re.I if p.startswith("insert") else 0):
            line = text.count("\n", 0, m.start()) + 1
            fails.append("unresolved placeholder %r at line %d" % (m.group(0), line))
    sec = [r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"\bgh[pousr]_[A-Za-z0-9]{20,}", r"\bgithub_pat_[A-Za-z0-9_]{20,}",
           r"\bsk-[A-Za-z0-9_\-]{20,}", r"\bxox[abprs]-[A-Za-z0-9\-]{10,}", r"\bAKIA[0-9A-Z]{16}\b",
           r"\bAIza[0-9A-Za-z_\-]{30,}", r"https?://\S*(?:webhook|hook)\S*[?&](?:key|token|secret)=[^\s&]+",
           r"(?i)\b(?:password|passwd|api[_-]?key|secret|token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-/+]{12,}"]
    for p in sec:
        for m in re.finditer(p, text):
            line = text.count("\n", 0, m.start()) + 1
            fails.append("possible secret at line %d (pattern %s)" % (line, p[:30]))
    sha = hashlib.sha256(data).hexdigest()
    print("FILE: %s" % os.path.abspath(path))
    print("BYTES: %d" % len(data))
    print("SHA-256: %s" % sha)
    print("SECTIONS: %d (%s)" % (len(names), ", ".join(names)))
    for w in warns:
        print("WARN " + w)
    for f in fails:
        print("FAIL " + f)
    print("RESULT: %s" % ("FAIL" if fails else "PASS"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
