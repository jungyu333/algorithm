N, L = map(int, input().split())
a = list(map(int, input().split()))

# Please write your code here.

a.sort(reverse=True)

# 1) 원래 H 점수
h = 0
for i in range(N):
    if a[i] >= i + 1:
        h = i + 1
    else:
        break

# 2) h+1이 되는지 판정
target = h + 1
c = sum(1 for v in a if v >= target)  # 이미 target 이상인 원소
d = sum(1 for v in a if v == h)       # 1만 올리면 target이 되는 원소

if c + min(d, L) >= target:
    h = target

print(h)