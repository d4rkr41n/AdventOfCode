from collections import Counter

with open("../input.txt", "r") as fp:
  data = fp.read().strip().split('\n')

hashmap = {}
for line in data:
    hashmap[int(line)] = hashmap.get(int(line), 0) + 1

top_three = sorted(hashmap.items(), key=lambda item: item[1], reverse=False)[:3]

result = 1
for key, value in top_three:
    print(key)
    result *= key

print(result)
