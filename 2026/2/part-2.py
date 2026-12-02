target = "brgvvbbrbvgbgbrggoogrrrgvborrbrrrogrvbgobrrrgrbgrbvgrvrrgbbbrgrvgbrgbbgoogbrgggrvrrrrrrvrbbogbbbvroovgrggvobrgbrorbogorbbbovoorogrrbgvrgrrroobrvrorrgggvbovbrbgrgbroovrogogrbgbvgoggvobgrvbvgoogroorgbrrvvrbgrgvovbgggvooorgrrvbbrbgbgbbrogogbovrrbborvrgogrogovrrbvrgrbggrrggggrbgbrvogbggrvgvrrbobrovgvbrvgbrobrrrrrbgrrbvrogrboogrorrbvbgrggrrbrrbborrrbgvgrbrgogvorrgbbgbgobvgrgbbggrrbrrbggrvgggvrovrroggrorrrvgrvovvvrrbbbrbrvbbvrrorgborbbgrggrbvvgvbbbgrbgoovvbgbvgogovrvrgggbggrorgggrrbboboobogrbbrrvgrbgbbvrbrogogbgrbbgvgorogbvgrgobvrvgooovrgovgrvgrgvbbbvggggrrrggoobvvvvrorvbgogrrbgbbrgvgrvbvggogbogvrrgrvobborvbrorborbrvgrrrroggggvggvgggbgbvbbrooggvgbbovrovrbrrroogobvobrvrggvgogororbggoobggbbooboovrvogorvvbggrbgrbrbgoggbbvrogoorogrgbbggorgbggggogbovrrgrbrobrgroobbggbgbrrgrrrbgbrgbbrvggrbvgroogrrrrrbbrgvgvgorovvvobbgoobovvrvgobroggbgbgbbbvrggbgorogogvrgggoboogvvvrrbbogorgrgrrorrrgrrrrvrgbrbbgrrgvggvogogbvororrrobggrrogovbbrobogbbovrrgrgvgrrrorvgbrbbgbgrvorrrbvoovrggbvbgrgvrorvobvgrrgvgrrovbrbgvbbobgrggogbborrrrbrrbbgogovrrrogoggrovrrgrrvgvggvgrobbobvoovrggo"
waypoint = "roygbv"

r = 0
v = 0
b = 0
g = 0
y = 0
o = 0

for i in target:
    if i == "r":
        r += 1
    if i == "v":
        v += 1
    if i == "b":
        b += 1
    if i == "g":
        g += 1
    if i == "y":
        y += 1
    if i == "o":
        o += 1

new_target = "r" * r + "v" * v + "b" * b + "g" * g + "y" * y + "o" * o

j = 1
final = 0
count = 1
for i in range(len(new_target)):
    while True:
        if j == len(waypoint):
            j = 0
        if new_target[i] == waypoint[j]:
            final += count
            count = 1
            j += 1
            break
        j += 1
        count += 1

print(final)
