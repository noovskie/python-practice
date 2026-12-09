N = int(input())

numbers = []

for i in range(N):
    x = int(input())
    numbers.append(x)

numbers.sort(reverse=True)

print(numbers)
