from fileReader import FileReader

def part1() -> None:
    data = FileReader("../data/d1.txt").read()
    ids = count_ids(data)

    sorted_ids = sort_counted_ids(ids, True)
    answer = multiply_ids(sorted_ids, 3)

    print("PART 1:", str(answer))


def part2() -> None:
    data = FileReader("../data/d1.txt").read()
    ids = count_ids(data)

    sorted_ids = sort_counted_ids(ids, False)
    answer = multiply_ids(sorted_ids, 3)

    print("PART 2:", answer)


def count_ids(data) -> dict:
    ids = {}

    for line in data:
        try:
            ids[int(line)] += 1
        except KeyError:
            ids[int(line)] = 1

    return ids


def sort_counted_ids(ids: dict, reverse: bool) -> list[tuple]:
    return sorted(ids.items(), key=lambda x: x[1], reverse=reverse)


def multiply_ids(sorted_ids: list[tuple], n: int) -> int:
    answer = 1

    for val in sorted_ids[:n]:
        answer *= val[0]

    return answer

if __name__ == "__main__":
    part1()
    part2()