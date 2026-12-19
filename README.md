# Republic

Republic is a constitutional multi-agent starter design for Grok Bot. It sets up an AI team with one front door, separated branches (executive, legislature, court, and record keeping), a single sovereign owner who approves changes, a weekly ballot cycle, and usage limits. It locks down the constitution and hard safety and durability guarantees, and leaves storage formats, folder layouts, and helper scripts to the running system.

This design is installed by **Founder**.

- `REPUBLIC_PUBLIC_STARTER_DESIGN.md` — the complete starter design (44676 bytes, SHA-256 `b3145c3fb27f83fdb0288a93f983ada2a1307d32aa2f07a130fdd9e743107450`)
- `verify_design.py` — checks a design file against the Founder/Framer custom starter design contract
- `SHA256SUMS` — checksums for the files in this repo

## Install via Founder

1. Install **Founder** from the Grok Bot Marketplace and open it.
2. At Step 0, choose the default Republic starter design. Founder fetches this design from the pinned commit of `wlamberson1/republic` and checks its byte count and SHA-256 before using it.
3. To install a local copy instead, choose your own custom design (Framer) at Step 0 and supply the path to `REPUBLIC_PUBLIC_STARTER_DESIGN.md`. After Step 1, check that `CUSTOM-DESIGN-SHA256` in `/workspace/Republic/build/SETUP-LOG.md` equals `b3145c3fb27f83fdb0288a93f983ada2a1307d32aa2f07a130fdd9e743107450`.

## Verify

```
python3 verify_design.py REPUBLIC_PUBLIC_STARTER_DESIGN.md
sha256sum -c SHA256SUMS
```

The first command should print `RESULT: PASS`.
