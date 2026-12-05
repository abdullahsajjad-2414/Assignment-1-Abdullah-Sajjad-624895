
def parallel_resistance(resistors):
    reciprocal_total = 0
    for resistance in resistors:
        reciprocal_total = reciprocal_total + 1 / resistance
    return round(1 / reciprocal_total, 2)
print(parallel_resistance([10, 10]))
print(parallel_resistance([100, 200, 300]))
print(parallel_resistance([60, 30]))
