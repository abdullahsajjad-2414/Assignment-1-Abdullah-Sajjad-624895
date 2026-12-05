# Functions for current and power dissipated in a resister
    return 
def power_dissipated(i, r):
    return i ** 2 * r
current = ohms_current(12, 6)
power = power_dissipated(current, 6)
print("Current =", current, "A")
print("Power =", power, "W")
current = ohms_current(24, 8)
power = power_dissipated(current, 8)
print("Current =", current, "A")
print("Power =", power, "W")
