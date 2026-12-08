# Requires: Python 3.8+
# Separate zeros from a list using a comprehension and the walrus operator.
data = ["0", "5", "4", "0", "3", "2", "1", "0"]
print([res for n in data if (res := int(n)) != 0])  # convert once, filter and keep the result

# Equivalent loop
res_list = []
for n in data:
    if int(n) != 0:
        res_list.append(int(n))
print(res_list)
