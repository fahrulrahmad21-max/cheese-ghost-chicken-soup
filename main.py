LINE = "Mom's chicken soup: simmer the carcass 40 minutes with a parmesan rind, then fish it out before Dad calls it 'the cheese ghost' — silky, salty, steam fogging the kitchen windows."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
