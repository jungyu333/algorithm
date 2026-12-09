x1, x2, x3, x4 = map(int, input().split())

# Please write your code here.

line_a = [x1, x2]
line_b = [x3, x4]

result = 'nonintersecting'

for a, b in zip(line_a, line_b):

    if line_b[0] <= a <= line_b[1]:
        result = 'intersecting'
        break
    
    if line_a[0] <= b <= line_a[1]:
        result = 'intersecting'
        break
     
print(result)
