from collections import Counter

nums = []
with open("input.txt") as f:
    for row in f:
        num = int(row)
        nums.append(num)
count = Counter(nums)

#Day 1 Part One
top = count.most_common(3)

top_nums = []
for number, frequency in top:
    top_nums.append(number)

result = top_nums[0] * top_nums[1] * top_nums[2]
print(result)


#Day 1 Part Two
ranking = count.most_common()

last = []
for i in range(3):
    last.append(ranking[-1])
    ranking.pop(-1)

last_nums = []
for number, frequency in last:
    last_nums.append(number)

result = last_nums[0] * last_nums[1] * last_nums[2]
print(result)
