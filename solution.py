# Вариант 7. Подынтегральные функции и численные методы.
import math

# Параметры варианта 7 для задания 3
LAMBDA = 360.
MU1, MU2 = 40., 60.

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

def midpoint_cylinder(n, volume=False):
    def g(r, z):
        result = (1 + r**2 + z) * r
        return result
    r_min= 0
    r_max = 2
    theta_min = 0
    theta_max = math.pi
    z_min = 0
    z_max = 3
    h_1 = (r_max - r_min)/n
    h_2 = (theta_max - theta_min)/n
    h_3 = (z_max - z_min)/n
    I = 0
    if volume == True:
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    r_i = r_min + (i + 1/2) * h_1
                    I += r_i
    else:
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    r_i = r_min + (i + 1/2) * h_1
                    z_k = z_min + (k + 1/2) * h_3
                    I += g(r_i, z_k)
    I = I * h_1 * h_2 * h_3
    return I

def midpoint_sphere(n, volume=False):
    def g(r, phi):
        result = r**4 * (math.cos(phi))**2 * math.sin(phi)
        return result
    def g_volume(r, phi):
        result = r**2 * math.sin(phi)
        return result
    r_min= 0
    r_max = 2
    theta_min = 0
    theta_max = 2 * math.pi
    phi_min = 0
    phi_max = math.pi / 2
    h_1 = (r_max - r_min)/n
    h_2 = (theta_max - theta_min)/n
    h_3 = (phi_max - phi_min)/n
    I = 0
    if volume == True:
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    r_i = r_min + (i + 1/2) * h_1
                    phi_k = phi_min + (k + 1/2) * h_3
                    I += g_volume(r_i, phi_k)
    else:
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    r_i = r_min + (i + 1/2) * h_1
                    phi_k = phi_min + (k + 1/2) * h_3
                    I += g(r_i, phi_k)
    I = I * h_1 * h_2 * h_3
    return I

if __name__ == "__main__":
    print('-' * 50)
    print('2.2. Цилиндрические координаты')
    print('При n = 8:')
    print('I =', midpoint_cylinder(8))
    print('V =', midpoint_cylinder(8, volume=True))
    print('При n = 16:')
    print('I =', midpoint_cylinder(16))
    print('V =', midpoint_cylinder(16, volume=True))
    print('При n = 32:')
    print('I =', midpoint_cylinder(32))
    print('V =', midpoint_cylinder(32, volume=True))
    print('При n = 64:')
    print('I =', midpoint_cylinder(64))
    print('V =', midpoint_cylinder(64, volume=True))
    print('-' * 50)
    print('2.3. Сферические координаты')
    print('При n = 8:')
    print('I =', midpoint_sphere(8))
    print('V =', midpoint_sphere(8, volume=True))
    print('При n = 16:')
    print('I =', midpoint_sphere(16))
    print('V =', midpoint_sphere(16, volume=True))
    print('При n = 32:')
    print('I =', midpoint_sphere(32))
    print('V =', midpoint_sphere(32, volume=True))
    print('При n = 64:')
    print('I =', midpoint_sphere(64))
    print('V =', midpoint_sphere(64, volume=True))
    print('-' * 50)
