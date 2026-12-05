#  Ohm's law table for a 10 ohm resistor from 1 V to 10 V
resistance = 10
for voltage in range(1, 11):
    current = voltage / resistance
    print(f"V = {voltage} V, I = {current} A")
