# Order intake

Reads a glass order and prepares a draft for a person to check. `intake.py` runs these checks on each line:

1. The quoted source text must be in the document.
2. Every number must appear in that text as a whole value.
3. Sizes and thicknesses must be within a realistic range.
4. If the customer has written an area, it must match the sizes.

Lines that fail a check are flagged with the reason. Values that could not be read are left empty, and the total is shown only when every line is complete.

```text
CHECK 12 mm clear toughened, 900 x 2100 mm, qty 6
        The order says 13.34 sqm but the sizes give 11.34 sqm.
CHECK 8 mm grey tinted, 1500 x 1000 mm, qty ?
        The quantity could not be read.
```

There are two readers. `rules_reader` works offline on structured text. `claude_reader` uses Claude for unstructured text and needs `pip install anthropic` and an `ANTHROPIC_API_KEY`. Both go through the same checks.

The Claude reader is tested with a mock client, not live API calls.
