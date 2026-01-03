cur = 50
counter = 0
temp_cur = 0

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
    counter += rot // 100
    if rot > 100:
        rot = rot % 100

    # print("cur:", cur)
    if dir == "L":
        temp_cur = cur - rot
        if temp_cur < 0:
            if cur != 0:
                counter += 1
                print("counter 1")
            temp_cur = 100 + temp_cur
    else:
        temp_cur = cur + rot
        if temp_cur > 99:
            if temp_cur != 100:
                counter += 1
                print("counter 2")
            temp_cur = temp_cur - 100

    # print("Temp Cur:", temp_cur)
    if temp_cur == 0:
        counter += 1
        print("counter 3")
    cur = temp_cur
    # print("-----------------------------")

print("final:", counter)
