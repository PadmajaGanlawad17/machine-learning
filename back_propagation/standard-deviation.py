data = [2, 4, 6, 8, 10]
mean = sum(data) / len(data)
variance = 0
for x in data:
    variance += (x - mean) ** 2
variance = variance / len(data)
std_dev = variance ** 0.5
print("Standard Deviation:", std_dev)
