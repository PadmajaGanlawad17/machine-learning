data = [2, 4, 6, 8, 10]
mean = sum(data) / len(data)
variance = 0.0
lr = 0.01
for epoch in range(1000):
    grad = 0
    for x in data:
        grad += (variance - (x - mean) ** 2)
    grad = grad / len(data)
    variance -= lr * grad
print("Variance:", variance)
