
import math
# inputs
A = 200000  # annual demand (units)
B = 1000    # ordering cost per order (₹)
C = 2       # carrying cost per unit per year (₹)
lead_days = 5
avg_daily_demand = A / 300  # assume 300 working days
# EOQ formula
EOQ = math.sqrt((2 * A * B) / C)
# Reorder Point (ROP) without safety stock
ROP = avg_daily_demand * lead_days

print(f"EOQ: {EOQ:.0f} units")
print(f"Reorder Point (no safety stock): {ROP:.0f} units")

