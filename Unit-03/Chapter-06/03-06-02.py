grid_size = int(input())


for i in range(1, grid_size + 1):
    for j in range(1, grid_size + 1):
        print(i * j, end=' ')
    print()
