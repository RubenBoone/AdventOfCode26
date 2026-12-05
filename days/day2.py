from fileReader import FileReader

waypoints = "roygbv"

def part1(data) -> None:
    score = 0
    new_position = waypoints[1:] + waypoints[0]
    for c in data:
        position = new_position
        for i, v in enumerate(position):

            if c == v:
                prev_positions = position[:i + 1]
                next_positions = position[i+1:]
                new_position =  next_positions + prev_positions
                score += 1
                break
            else:
                score += 1

    print(score)


def part2(data) -> None:
    count = {}
    for c in data:
        count[c] = count.get(c, 0) + 1

    rearranged_data = ""
    new_position = "oygbvr"
    for _ in range(len(data)):
        position = new_position

        for c in position[::-1]:
            if count.get(c, 0) > 0:
                rearranged_data += c
                count[c] -= 1

                i = position.index(c)
                prev_positions = position[:i + 1]
                next_positions = position[i + 1:]
                new_position = next_positions + prev_positions
                break

    part1(rearranged_data)


if __name__ == "__main__":
    data = FileReader("../data/d2.txt").read()
    data = data[0].strip()

    part1(data)
    part2(data)