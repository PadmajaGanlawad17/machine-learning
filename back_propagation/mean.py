data = [2, 4, 6, 8, 10]
mean = 0.0
lr = 0.01
for epoch in range(1000):
    grad = 0
    for x in data:
        grad += 2 * (mean - x)
    grad = grad / len(data)
    mean -= lr * grad
print("Learned Mean:", mean)
