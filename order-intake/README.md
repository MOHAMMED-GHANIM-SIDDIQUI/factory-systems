# Order intake

Reads a messy glass order and gives a person a checked draft.

The reader only suggests. `intake.py` decides what can be trusted:

1. The words a line came from must be in the document. This catches a row that a model invented.
2. Every number must appear in those words. "80" does not pass because "8" is there.
3. Sizes and thicknesses must be possible.
4. If the customer wrote an area, it has to agree with the sizes.

Anything doubtful is flagged with the reason. A value that could not be read stays empty, and the total stays hidden until it is known.

```text
CHECK 12 mm clear toughened, 900 x 2100 mm, qty 6
        The order says 13.34 sqm but the sizes give 11.34 sqm.
CHECK 8 mm grey tinted, 1500 x 1000 mm, qty ?
        The quantity could not be read.
```

There are two readers. `rules_reader` works offline on tidy text. `claude_reader` uses Claude for messy text and needs `pip install anthropic` and an `ANTHROPIC_API_KEY`. Both go through the same checks.

**Tests.** The Claude reader is tested with a stand-in, not with live calls.
