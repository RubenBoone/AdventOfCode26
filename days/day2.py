from fileReader import FileReader

waypoints = "roygbv"

def part1() -> None:
    data = FileReader("../data/d2.txt").read()
    data = data[0].strip()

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


def part2() -> None:
    ...


if __name__ == "__main__":
    part1()
    part2()