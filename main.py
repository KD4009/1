a = int(input())
b = int(input())
l = [0, 1]
i = 1
c = 2
while i < b:
    c += 1
    l.append(i)
    i = l[c-1] + l[c-2]
if a not in l:
    print('В заданном диапазоне нет чисел Фибоначчи')
else:
    r = l.index(a)
    print(', '.join(map(str, l[r::])))