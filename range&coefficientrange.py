# --- 1. Ungrouped / Discrete Data ---
# (For discrete series, only the values 'x' matter, frequencies 'f' are ignored)
x = [15, 22, 8, 45, 60, 31]

max_val = max(x)
min_val = min(x)

data_range = max_val - min_val
coeff_range = (max_val - min_val) / (max_val + min_val)

print("Ungrouped / Discrete Data:")
print(f"Range: {data_range}")
print(f"Coefficient of Range: {coeff_range:.4f}\n")

# --- 2. Continuous Grouped Data ---
lower_limits = [10, 20, 30, 40, 50]
upper_limits = [20, 30, 40, 50, 60]

grouped_max = max(upper_limits)
grouped_min = min(lower_limits)

grouped_range = grouped_max - grouped_min
grouped_coeff = (grouped_max - grouped_min) / (grouped_max + grouped_min)

print("Continuous Grouped Data:")
print(f"Range: {grouped_range}")
print(f"Coefficient of Range: {grouped_coeff:.4f}")