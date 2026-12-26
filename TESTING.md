# Testing

## Command

```bash
MAKEFUN_OUTPUT_DIR=/tmp/morning-lie-test python3 main.py
cat /tmp/morning-lie-test/entry.txt
```

## Output

```text
wrote 140 chars to /tmp/morning-lie-test/entry.txt
I'll buy milk on the way home, I say to my black coffee, putting the empty carton back in the fridge like it might refill itself by tonight.
```

## Checks

- Character count: 140 (limit ≤240) — PASS
- Exactly one sentence: one terminator (`.`) at the end, none elsewhere — PASS
- Entry text matches the intended sentence exactly — PASS

Result: PASS
