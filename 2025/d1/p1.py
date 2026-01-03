cur = 50
counter = 0

rotations = []

while True:
    rotation = input()
    if rotation != "end":
        rotations.append(rotation)
    else:
        break

for i in rotations:
    dir = i[0]
    temp_rot = i[1:]
    rot = int(temp_rot)
    if rot > 100:
        rot = rot % 100

    if dir == "L":
        temp_cur = cur - rot
        if temp_cur < 0:
            temp_cur = 100 + temp_cur
    else:
        temp_cur = cur + rot
        if temp_cur >= 100:
            temp_cur = temp_cur - 100

    print("Temp Cur:", temp_cur)
    if temp_cur == 0:
        counter += 1
    cur = temp_cur

print("final:", counter)
