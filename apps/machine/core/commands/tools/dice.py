def dice_to_line(n: int) -> str:
    n -= 1
    digits = []
    while n > 0:
        digits.append(str(n % 4))
        n //= 4
    return ''.join(digits).ljust(3, '0')
