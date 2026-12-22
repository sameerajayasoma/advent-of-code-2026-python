from pathlib import Path
from collections import Counter

def load_input(path: str = "input.txt") -> list[int]:
    """ Read integers, one per line"""
    return [int(line) for line in Path(path).read_text().splitlines() if line]

def multiply_three_least_common_nums(nums: list[int]) -> int:
    freq = Counter(nums)
    result = 1
    for num, _count in freq.most_common()[-3:]:
        result = result * num
        print(num)
    return result

def multiply_three_most_common_nums(nums: list[int]) -> int:
    freq = Counter(nums)
    result = 1
    for num, _count in freq.most_common(3):
        result = result * num
        print(num)
    return result

if __name__ == "__main__":
    nums = load_input("input.txt")
    print(multiply_three_most_common_nums(nums))
    print(multiply_three_least_common_nums(nums))
