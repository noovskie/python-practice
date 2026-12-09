N = int(input())

numbers = []

for i in range(N):
    x = int(input())
    numbers.append(x)

sorted_numbers = sorted(numbers)

print("unsorted list:", numbers)
print("sorted list:", sorted_numbers)
