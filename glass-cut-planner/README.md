# Glass cut planner

Plans how to cut an order from stock sheets and compares different sheet sizes.

Glass has to be cut from one edge of the piece to the other, so most layouts from a general packing library cannot be used.

## How it works

1. For each stock size, try four pane sequences and three ways of splitting the remaining glass.
2. Place each pane where it leaves the narrowest offcut, and split the rest into two rectangles.
3. Keep the layout that uses the most glass, and repeat until every pane is placed.

This is a greedy method. It is fast enough to update while someone types, but it does not guarantee the best possible layout.

```js
import { planCuts } from "./planner.js";

const plan = planCuts({
  panes: [{ id: "Shower door", w: 760, h: 2000, qty: 6 }],
  stock: [{ id: "3660 x 2440", w: 3660, h: 2440 }],
  trim: 20,
});
plan.totals.yield; // share of the bought glass that is used
```

Set `rotate: false` for printed or patterned glass. A pane that does not fit in its original direction is then rejected.

## Tests

300 random jobs check that every pane is placed once, that no panes overlap and that no cut passes through a pane.
