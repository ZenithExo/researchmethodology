import statistics

data = [10, 15, 20, 25, 30, 35, 40]
n = len(data)

# --- 1. Mean Deviation about Mean ---
mean_val = statistics.mean(data)
md_mean = sum(abs(x - mean_val) for x in data) / n
coeff_md_mean = md_mean / mean_val

print("About Mean:")
print(f"Mean: {mean_val:.2f}")
print(f"Mean Deviation: {md_mean:.4f}")
print(f"Coefficient of MD: {coeff_md_mean:.4f}\n")

# --- 2. Mean Deviation about Median ---
median_val = statistics.median(data)
md_median = sum(abs(x - median_val) for x in data) / n
coeff_md_median = md_median / median_val

print("About Median:")
print(f"Median: {median_val:.2f}")
print(f"Mean Deviation: {md_median:.4f}")
print(f"Coefficient of MD: {coeff_md_median:.4f}")