n, k = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.

answer = float('inf')

for l in range(min(arr), max(arr) + 1):

    r = l + k
    cost = 0

    for num in arr:
        if num < l:
            cost += (l - num)
        
        if num > r:
            cost += (num - r)
    
    answer = min(cost, answer)

print(answer)