f = open("input.txt")

table = {}

for i, line in enumerate(f):
    if line not in table :
        table[line] = 1

    else:
        table[line] += 1
print(f"Most frequent: {table["815\n"]}")
maximum_values = []
minimum_values = []

topThree = []
bottomThree = []

table_copy = table.copy()
for i in range(3):
    maximum_values.append(table_copy.pop(max(table_copy, key = table_copy.get),None))
    minimum_values.append(table_copy.pop(min(table_copy, key = table_copy.get),None))

    print(f"Table length: {len(table_copy)}")

topThree = [key for key,value in table.items() if value in maximum_values]
bottomThree = [key for key,value in table.items() if value in minimum_values]

for i, item in enumerate(topThree):
#    topThree[i] = item.replace("\n","")
    pass
print(topThree)
print(bottomThree)
