import fileinput

keys = []

for line in fileinput.input():
    keys.append(int(line))

map = {}
for i in range(len(keys)):
    map[keys[i]] = map.get(keys[i], 0) + 1  ## the fuck is this

sorted_map = dict(
    sorted(map.items(), key=lambda item: item[1], reverse=True)
)  ## the fuck is this

result = 1
for key, val in list(sorted_map.items())[
    -3:
]:  ## the fuck is this, I know the -3: though XD
    result = result * key

print(result)
