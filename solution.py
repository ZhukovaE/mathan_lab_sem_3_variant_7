# Вариант 7. Подынтегральные функции и численные методы.
import math
from functools import cache

import numpy as np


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


# 3.4. Параметры варианта 7 и стационарные затраты
DAY = 86400
LAMBDA = 360.
MU1, MU2 = 40., 60.
A_COST, B_COST = 1., 2.
C_START = LAMBDA / MU1 + math.sqrt(B_COST * LAMBDA / (A_COST * MU1))
U_START = LAMBDA / (MU1 * C_START)
K_START = LAMBDA * (1 - U_START)**2 / (4 * U_START)
Q_START = U_START / (1 - U_START)


def resource_cost(c):
    """3.4. Затраты двух звеньев при постоянном потоке."""
    s1, s2 = MU1 * c[0] - LAMBDA, MU2 * c[1] - LAMBDA
    if np.any(s1 <= 0) or np.any(s2 <= 0):
        raise ValueError("Недостаточно ресурса")
    return A_COST * (c[0] + c[1]) + B_COST * LAMBDA * (1 / s1 + 1 / s2)


# 3.5. Численные разности и динамика регулятора

def partial(f, x, i, h, central=True):
    """Частная производная по координате i, нумерация с нуля."""
    x = np.asarray(x, dtype=float)
    if h <= 0:
        raise ValueError("Шаг разности должен быть положительным")
    e = np.zeros_like(x)
    e[i] = h
    if central:
        return (f(x + e) - f(x - e)) / (2 * h)
    return (f(x + e) - f(x)) / h


def gradient(f, x, h, central=True):
    """Шаг h можно задать общим или отдельно для каждой координаты."""
    steps = np.broadcast_to(h, np.shape(x))
    return np.array([partial(f, x, i, step, central) for i, step in enumerate(steps)])


def euler(lam, mu, u0, k, q0, c0, dt, steps):
    """Явный метод Эйлера без запаздывания, с постоянным потоком."""
    q = np.empty(steps + 1)
    c = np.empty(steps + 1)
    q[0], c[0] = q0, c0
    for n in range(steps):
        u = q[n] / (1 + q[n])
        q[n + 1] = q[n] + dt * (lam - mu * c[n] * u)
        c[n + 1] = c[n] + dt * k * c[n] * (u / u0 - 1)
        if not (q[n + 1] >= 0 and c[n + 1] > 0):
            raise ValueError("Траектория вышла из допустимой области")
    return q, c


def bisect_threshold(test, lo, hi, tol):
    """Правый конец отрезка, где признак меняется с False на True."""
    if tol <= 0 or test(lo) or not test(hi):
        raise ValueError("Проверьте границы поиска и допуск")
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if test(mid):
            hi = mid
        else:
            lo = mid
    return hi


def has_oscillations(c, c_star, tol=1e-8):
    """Нужны два перехода через равновесие за пределы полосы шума."""
    deviation = c - c_star
    outside = np.abs(deviation) > tol * abs(deviation[0])
    signs = np.sign(deviation[outside])
    return np.count_nonzero(np.diff(signs)) >= 2


def resource_descent(decreasing):
    """3.5.5. Постоянный или убывающий шаг, остановка по норме градиента."""
    path = [np.array([10., 10.])]
    for n in range(1000):
        c = path[-1]
        grad = gradient(resource_cost, c, 1e-5)
        if np.max(np.abs(grad)) <= 1e-7:
            return np.array(path)
        eta = 0.4 / (1 + 0.005 * n) if decreasing else 0.25
        new = c - eta * grad
        if resource_cost(new) > resource_cost(c) + 1e-12:
            raise ValueError("Шаг не обеспечивает убывания затрат")
        path.append(new)
    raise RuntimeError("Спуск по ресурсам не сошёлся")


# 3.6. Переменный поток и запаздывающий регулятор

def _day_model(u0, k, dt, tau):
    """Средняя стоимость и экстремумы состояния. Постоянная история до t=0."""
    if dt <= 0 or tau < 0 or not (0 < u0 < 1 and k > 0):
        raise ValueError("Недопустимый шаг, задержка или настройка регулятора")
    steps = round(DAY / dt)
    m = round(tau / dt)
    if abs(steps * dt - DAY) > 1e-8 or abs(m * dt - tau) > 1e-10:
        raise ValueError("Шаг должен делить длительность суток и задержку")
    q, c = Q_START, C_START
    q_min = q_max = q
    c_min = c_max = c
    history = np.full(m + 1, U_START)
    first, last = round(43200 / dt), round(43800 / dt)
    if abs(first * dt - 43200) > 1e-8 or abs(last * dt - 43800) > 1e-8:
        raise ValueError("Границы всплеска должны лежать на сетке")
    omega = 2 * math.pi / steps
    total = 0.5 * (A_COST * c + B_COST * q)
    correction = 0.
    for n in range(steps):
        # Поток на интервале [t_n, t_{n+1}). Оба скачка попадают в узлы.
        lam = LAMBDA * (1 + 0.2 * math.sin(omega * (n + 0.5)) + 0.5 * (first <= n < last))
        u = q / (1 + q)
        history[n % (m + 1)] = u
        past = history[(n + 1) % (m + 1)]  # u[n-m]
        dq = lam - MU1 * c * u
        dc = k * c * (past / u0 - 1)
        # Прогноз Эйлера и поправка по среднему двух наклонов (метод Хойна).
        qp, cp = q + dt * dq, c + dt * dc
        if not (qp >= 0 and cp > 0):
            return math.inf, qp, qp, cp, cp
        up = qp / (1 + qp)
        next_past = history[(n + 2) % (m + 1)] if m else up
        q += 0.5 * dt * (dq + lam - MU1 * cp * up)
        c += 0.5 * dt * (dc + k * cp * (next_past / u0 - 1))
        if not (q >= 0 and c > 0 and math.isfinite(q + c)):
            return math.inf, q, q, c, c
        q_min, q_max = min(q_min, q), max(q_max, q)
        c_min, c_max = min(c_min, c), max(c_max, c)
        # Трапеции с компенсированным суммированием Кэхэна.
        cost = A_COST * c + B_COST * q
        term = cost - correction
        updated = total + term
        correction = (updated - total) - term
        total = updated
    return (total - 0.5 * cost) / steps, q_min, q_max, c_min, c_max


@cache
def _compiled_day():
    # Numba нужна только для длинных прогонов 3.6. Остальные задания работают без неё.
    from numba import njit
    return njit(cache=True, nogil=True)(_day_model)


def simulate_day(u0, k, dt, tau=0.01):
    """Возвращает средние затраты и границы q, c за сутки в варианте 7."""
    return _compiled_day()(u0, k, dt, tau)


def tune_controller(dt):
    """3.6. Спуск в масштабированных координатах с дроблением шага."""
    start = np.array([U_START, K_START])
    scale = np.array([0.0003, 100.])
    h = np.array([1e-6, 0.02])

    def cost(params):
        u0, k = params
        if not (0 < u0 < 1 and k > 0):
            return np.inf
        return simulate_day(u0, k, dt)[0]

    params = start.copy()
    value = cost(params)
    path = [(params[0], params[1], value)]
    for _ in range(50):
        grad = 1e6 * scale * gradient(cost, params, h)
        norm = np.max(np.abs(grad))
        if not np.isfinite(norm):
            raise ValueError("Недопустимая пробная траектория")
        if norm <= 0.001:
            return np.array(path), norm
        eta = min(0.035, 0.2 / norm)
        for _ in range(20):
            trial = params - eta * scale * grad
            new = cost(trial)
            if new < value:
                params, value = trial, new
                path.append((params[0], params[1], value))
                break
            eta *= 0.5
        else:
            raise RuntimeError("Не удалось подобрать шаг спуска")
    raise RuntimeError("Настройка регулятора не сошлась")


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
