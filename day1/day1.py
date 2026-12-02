from collections import Counter

nums = []
with open("input.txt") as f:
    for row in f:
        num = int(row)
        nums.append(num)

count = Counter(nums)
top = count.most_common(3)

top_nums = []
for number, frequency in top:
    top_nums.append(number)

result = top_nums[0] * top_nums[1] * top_nums[2]
print(result)
