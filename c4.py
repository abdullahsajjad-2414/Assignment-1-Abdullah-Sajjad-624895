
def loaded_divider(vs, r1, r2, rl):
    unloaded_voltage = vs * r2 / (r1 + r2)
    r_parallel = (r2 * rl) / (r2 + rl)
    loaded_voltage = vs * r_parallel / (r1 + r_parallel)
    return round(unloaded_voltage, 2), round(loaded_voltage, 2)
print(loaded_divider(12, 1000, 1000, 500))
print(loaded_divider(9, 1000, 2000, 2000))
