import math
from itertools import islice

ids = []
with open('1_input.txt') as f:
    for line in f:
        this_line = line.split()
        ids.append(this_line[0])

#make a set of all the ids
set_ids = set(ids)

#create dict of occurences of each id
id_dict = {}
for id in set_ids:
    id_dict[id] = ids.count(id)

desc= {k: v for k, v in sorted(id_dict.items(), key=lambda item: item[1], reverse=True)}
#print("desc", desc)

three_most_common_multiplied = 1
for item in islice(desc.items(), 3):
    print("item", item)
    three_most_common_multiplied *= int(item[0])

three_least_common_multiplied = 1
for item in islice(desc.items(), len(desc)-3, len(desc)):
    print("item", item)
    three_least_common_multiplied *= int(item[0])

print("three_most_common_multiplied", three_most_common_multiplied)
print("three_least_common_multiplied", three_least_common_multiplied)
