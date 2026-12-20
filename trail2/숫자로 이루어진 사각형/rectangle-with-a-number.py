n = int(input())

# Please write your code here.

def print_sqare(n):

    current = 1

    for i in range(n):

        for j in range(n):
            print(current, end=' ')
            current += 1

            if current == 10:
                current = 1
        print()

print_sqare(n)