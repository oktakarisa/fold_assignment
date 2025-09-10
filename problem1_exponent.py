# Problem 1 & 2: exponentiation method + unit conversion
THICKNESS = 0.00008               # meters
t43_m = THICKNESS * (2 ** 43)
t43_km = t43_m / 1000.0

print("Thickness after 43 folds: {:.6f} m ({:.2f} km)".format(t43_m, t43_km))

moon_km = 384400
if t43_km >= moon_km:
    print("Yes â€” it reaches or exceeds the Moon ({} km).".format(moon_km))
else:
    print("No â€” it does not reach the Moon ({} km).".format(moon_km))
