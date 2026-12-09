N = int(input())

numbers = []

for i in range(N):
    numbers.insert(0, 1)

print(numbers[:100])
print("list length:", len(numbers))
