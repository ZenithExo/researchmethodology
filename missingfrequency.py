# Formula: Mean = (Σ(f * x)) / Σf

lower_limits = [10, 20, 30, 40, 50]
upper_limits = [20, 30, 40, 50, 60]
frequencies = [5, 8, None, 12, 6]  # 'None' represents the missing frequency
given_mean = 36.22

midpoints = [(l + u) / 2 for l, u in zip(lower_limits, upper_limits)]

known_fx = 0
known_f = 0
missing_x = 0

for x, f in zip(midpoints, frequencies):
    if f is not None:
        known_fx += f * x
        known_f += f
    else:
        missing_x = x

# Solving: given_mean * (known_f + f_missing) = known_fx + (f_missing * missing_x)
missing_f = (known_fx - (given_mean * known_f)) / (given_mean - missing_x)

print(f"Missing Frequency: {round(missing_f)}")