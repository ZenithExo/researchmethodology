# --- Ungrouped Data ---
data = [12, 45, 7, 89, 23, 56, 34]

maximum = max(data)
minimum = min(data)
data_range = maximum - minimum
coeff_range = (maximum - minimum) / (maximum + minimum)

print("Ungrouped Data:")
print(f"Range: {data_range}")
print(f"Coefficient of Range: {coeff_range:.4f}\n")

# --- Grouped Data (Continuous Class Intervals) ---
lower_limits = [10, 20, 30, 40, 50]
upper_limits = [20, 30, 40, 50, 60]

grouped_max = max(upper_limits)
grouped_min = min(lower_limits)
grouped_range = grouped_max - grouped_min
grouped_coeff = (grouped_max - grouped_min) / (grouped_max + grouped_min)

print("Grouped Data:")
print(f"Range: {grouped_range}")
print(f"Coefficient of Range: {grouped_coeff:.4f}")