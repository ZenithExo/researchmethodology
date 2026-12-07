import math

x = [10, 20, 30, 40, 50]
y = [15, 25, 35, 45, 60]

n = len(x)
mean_x = sum(x) / n
mean_y = sum(y) / n

numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
sum_sq_x = sum((xi - mean_x) ** 2 for xi in x)
sum_sq_y = sum((yi - mean_y) ** 2 for yi in y)

r = numerator / math.sqrt(sum_sq_x * sum_sq_y)

print(f"Karl Pearson's Correlation Coefficient (r): {r:.4f}")