"""python3 order-intake/demo.py            offline rules
python3 order-intake/demo.py --claude   uses ANTHROPIC_API_KEY"""

import sys

from intake import read_order
from readers import claude_reader, rules_reader

ORDER = """Purchase order PO-2291
Please supply:
12 mm clear toughened 1,200 x 2,100 mm, qty 8, 20.16 sqm
10 mm frosted toughened 90 x 210 cm, qty 4
7 mm clear 600 x 600 mm, qty 10
12 mm clear toughened 900 x 2100 mm, 6 nos, 13.34 sqm
8 mm grey tinted 1500 x 1000 mm
"""

draft = read_order(ORDER, claude_reader() if "--claude" in sys.argv else rules_reader)
print(f"Order {draft.customer_ref}: {'ready to approve' if draft.ready else 'needs a person'}\n")
for line in draft.lines:
    qty = line.quantity if line.quantity is not None else "?"
    print(f"{'ok   ' if line.ready else 'CHECK'} {line.thickness_mm:g} mm {line.glass}, {line.width_mm:g} x {line.height_mm:g} mm, qty {qty}")
    for problem in line.problems:
        print(f"        {problem}")
total = draft.total_area_sqm
print(f"\nTotal area: {total if total is not None else 'not shown until every size and quantity is known'}")
