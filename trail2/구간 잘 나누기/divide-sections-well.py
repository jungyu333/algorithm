n, m = map(int, input().split())
a = list(map(int, input().split()))

# Please write your code here.

def count_groups(a, x):
    if max(a) > x:
        return float('inf')

    cnt = 1
    cur = 0

    for num in a:
        if cur + num > x:
            cnt += 1
            cur = num
        else:
            cur += num
    
    return cnt

result = 0

for sum_val in range(1, 100 * n + 1):
    
    group_count = count_groups(a, sum_val)
    
    if group_count <= m:
        result = sum_val
        break

print(result)
