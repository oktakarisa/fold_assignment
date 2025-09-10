# Problem 4: Compare execution times (repeat to amplify)
import time

REPEATS = 10000

# exponentiation timing
start = time.time()
for _ in range(REPEATS):
    _ = 0.00008 * (2 ** 43)
elapsed_exp = time.time() - start
print("Exponentiation method ({} repeats): {:.6f} s".format(REPEATS, elapsed_exp))

# loop timing
start = time.time()
for _ in range(REPEATS):
    thickness = 0.00008
    for _ in range(43):
        thickness = thickness * 2
elapsed_loop = time.time() - start
print("Loop method ({} repeats): {:.6f} s".format(REPEATS, elapsed_loop))

if elapsed_exp > 0:
    print("Ratio (loop/exp): {:.2f}".format(elapsed_loop / elapsed_exp))
