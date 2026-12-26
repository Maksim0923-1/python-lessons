def solve(*coefficients):
    if len(coefficients) == 0 or len(coefficients) > 3:
        return None

    if len(coefficients) == 1:
        return []
    if len(coefficients) == 2:
        b, c = coefficients
        if b == 0:
            return []
        return [-c / b]

    a, b, c = coefficients
    if a == 0:
        return solve(b, c)

    d = b ** 2 - 4 * a * c
    if d < 0:
        return []
    if d == 0:
        return [-b / (2 * a)]

    x1 = (-b - d ** 0.5) / (2 * a)
    x2 = (-b + d ** 0.5) / (2 * a)
    return sorted([x1, x2])


coefficients = [float(x) for x in input().split()]
roots = solve(*coefficients)
print(*[int(x) if x.is_integer() else x for x in roots])
