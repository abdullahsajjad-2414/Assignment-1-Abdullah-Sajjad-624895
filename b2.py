# Adds up any number of resistors connected in series

count = int(input("How many resistors? "))
total_resistance = 0for i in range(1, count + 1):
    resistance = float(input(f"Enter R{i}: "))
    total_resistance = total_resistance + resistance
print(f"Total resistance = {total_resistance:.10g} ohm")
