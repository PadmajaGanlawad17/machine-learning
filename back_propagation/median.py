Predicted = [0, 0, 1, 0, 0, 1]
Actual = [1, 1, 1, 0, 0, 1]
all_values = Predicted + Actual
sorted_values = sorted(all_values)
n = len(sorted_values)
median_all = (sorted_values[n//2 - 1] + sorted_values[n//2]) / 2
print("Median (Average of median values):", median_all)
