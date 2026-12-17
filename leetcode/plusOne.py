def plusOne(digits: list[int]) -> list[int]:
    i = len(digits) - 1
    while i >= 0:
        if digits[i] != 9:
            return digits[:i] + [digits[i] + 1] + digits[i + 1:]
        while digits[i] == 9:
            digits[i] = 0
            i -= 1
    return [1] + digits


def plusOne_old(digits: [int]) -> [int]:
    if digits[-1] == 9:
        if len(digits) == 1:
            return [1, 0]
        return plusOne_old(digits[:-1]) + [0]
    digits[-1] += 1
    return digits

if __name__ == '__main__':
    res = plusOne([9,9])
    res