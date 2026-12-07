# Calculates Linear Regression (y = a + bx and x = c + dy) from scratch

x = [10, 20, 30, 40, 50]
y = [15, 25, 35, 45, 60]

n = len(x)
mean_x = sum(x) / n
mean_y = sum(y) / n

numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
sum_sq_x = sum((xi - mean_x) ** 2 for xi in x)
sum_sq_y = sum((yi - mean_y) ** 2 for yi in y)

# --- 1. Regression Line of Y on X (y = a + bx) ---
b_yx = numerator / sum_sq_x
a_yx = mean_y - (b_yx * mean_x)

print("Regression of Y on X:")
print(f"Slope (b_yx): {b_yx:.4f}")
print(f"Intercept (a): {a_yx:.4f}")
print(f"Equation: y = {a_yx:.4f} + {b_yx:.4f}x\n")

# --- 2. Regression Line of X on Y (x = c + dy) ---
b_xy = numerator / sum_sq_y
c_xy = mean_x - (b_xy * mean_y)

print("Regression of X on Y:")
print(f"Slope (b_xy): {b_xy:.4f}")
print(f"Intercept (c): {c_xy:.4f}")
print(f"Equation: x = {c_xy:.4f} + {b_xy:.4f}y\n")

# --- 3. Prediction Example ---
predict_x = 35
predicted_y = a_yx + (b_yx * predict_x)
print(f"Predicted y when x = {predict_x}: {predicted_y:.4f}")