# Problem 3: for-loop doubling method (no **)
thickness = 0.00008
for _ in range(43):
    thickness = thickness * 2

print("Thickness after 43 folds (loop): {:.6f} m ({:.2f} km)".format(thickness, thickness/1000.0))

# Optional equality check with exponentiation result
t_exp = 0.00008 * (2 ** 43)
print("Matches exponentiation result:", abs(t_exp - thickness) < 1e-12)
