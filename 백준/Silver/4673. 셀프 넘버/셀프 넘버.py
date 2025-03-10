nums = set(range(1, 10001))
self_nums = set()

for i in range(1, 10001):
    for n in str(i):
        i += int(n)
    self_nums.add(i)

organized = sorted(list(nums-self_nums))
[print(i) for i in organized]