# Glass cut planner

Plans how to cut an order out of stock sheets, and compares which sheet sizes are worth keeping.

Glass is scored and snapped, so a cut has to run edge to edge across the piece you are cutting. That rules out most of the layouts a general packing library gives you.

**How it works**

1. Start a new sheet. For every stock size, try four orderings of the panes and three ways of splitting what is left.
2. Place each pane where it leaves the thinnest strip, then cut the leftover into two pieces that are still rectangles.
3. Keep the layout that uses the most glass. Repeat until every pane is placed.

This is a greedy method. It is quick enough to re-plan while someone types, but it does not promise the best possible answer.

```js
import { planCuts } from "./planner.js";

const plan = planCuts({
  panes: [{ id: "Shower door", w: 760, h: 2000, qty: 6 }],
  stock: [{ id: "3660 x 2440", w: 3660, h: 2440 }],
  trim: 20,
});
plan.totals.yield; // share of the bought glass that is used
```

Set `rotate: false` for printed or patterned glass. The planner then refuses a pane that does not fit, and never turns it quietly.

**Tests.** 300 random jobs check that every pane is placed once, nothing overlaps, and no cut runs through a pane.
