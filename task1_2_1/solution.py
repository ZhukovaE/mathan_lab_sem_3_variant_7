# Вариант 7. Подынтегральные функции и численные методы.

def f(x, y):
    return x**2 + x*y + y**2


def midpoint(func, a, b, n):
    hx = a / n
    hy = b / n

    total = 0

    for i in range(n):
        for j in range(n):
            x = (i + 0.5) * hx
            y = (j + 0.5) * hy
            total += func(x, y)

    return hx * hy * total


def trapezoid(func, a, b, n):
    hx = a / n
    hy = b / n

    total = 0

    for i in range(n + 1):
        for j in range(n + 1):
            x = i * hx
            y = j * hy

            wi = 0.5 if i == 0 or i == n else 1
            wj = 0.5 if j == 0 or j == n else 1

            total += wi * wj * func(x, y)

    return hx * hy * total


def g(xi, eta):
    return (3 * xi + 2 * (1 - xi) * eta) * 6 * (1 - xi)


def g_rotation(u, v, w):
    return u**2 + v**2 + w**2


def midpoint_3d(func, a, b, c, n):
    h1 = a / n
    h2 = b / n
    h3 = c / n

    total = 0

    for i in range(n):
        for j in range(n):
            for k in range(n):
                u = (i + 0.5) * h1
                v = (j + 0.5) * h2
                w = (k + 0.5) * h3

                total += func(u, v, w)

    return h1 * h2 * h3 * total


def g_volume(u, v, w):
    return 1
