from pathlib import Path
from functools import partial

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np

import solution as sol
from solution import f, midpoint, trapezoid, g, g_rotation, midpoint_3d, g_volume

# Параметры варианта для экспериментов.
A, B, C = 3, 2, 1
RADIUS, HEIGHT = 2, 3
ALPHA = np.pi / 3
N_2D = (4, 8, 16, 32, 64)
N_3D = (8, 16, 32, 64)
C0 = 10.
DELTA_LAM, DELTA_C = 20., 0.1
N_TOTAL = 22


def run_integrals():
    Path("figures").mkdir(exist_ok=True)

    plt.figure(figsize=(6, 5))

    # Прямоугольная область интегрирования
    plt.fill([0, 3, 3, 0], [0, 0, 2, 2],
             color="lightblue", edgecolor="blue")

    # Оси координат
    plt.axhline(0, color="black")
    plt.axvline(0, color="black")

    plt.xlabel("x")
    plt.ylabel("y")

    plt.xticks([0, 1, 2, 3])
    plt.yticks([0, 1, 2])

    plt.xlim(-0.3, 3.5)
    plt.ylim(-0.3, 2.5)

    plt.text(1.5, 1, "$D_1$", fontsize=16, ha="center")

    plt.gca().set_aspect("equal")
    plt.grid(alpha=0.3)
    plt.title("Прямоугольная область интегрирования")

    # Сохранение рисунка
    plt.savefig("figures/rectangle.png", dpi=300)

    plt.close()

    a, b = A, B
    I_exact = A**3*B/3 + A**2*B**2/4 + A*B**3/3

    # Подынтегральная функция

    # Метод средних прямоугольников

    # Численное вычисление интеграла
    n_values = N_2D
    midpoint_errors = []

    print(f"{'n':>4} {'hx':>10} {'hy':>10} "
          f"{'Интеграл':>15} {'Точное':>8} "
          f"{'Абс. ошибка':>15} {'Отн. ошибка, %':>16}")

    for n in n_values:
        hx = a / n
        hy = b / n

        result = midpoint(f, a, b, n)

        # Вычисление погрешностей
        abs_error = abs(I_exact - result)
        rel_error = abs_error / abs(I_exact) * 100

        midpoint_errors.append(abs_error)

        # Вывод результатов
        print(f"{n:4d} {hx:10.6f} {hy:10.6f} "
              f"{result:15.9f} {I_exact:8.2f} "
              f"{abs_error:15.9f} {rel_error:16.9f}")

    a, b = A, B
    I_exact = A**3*B/3 + A**2*B**2/4 + A*B**3/3

    # Подынтегральная функция


    # Метод трапеций


    # Численное вычисление интеграла
    n_values = N_2D
    trapezoid_errors = []

    print(f"{'n':>4} {'hx':>10} {'hy':>10} "
          f"{'Интеграл':>15} {'Точное':>8} "
          f"{'Абс. ошибка':>15} {'Отн. ошибка, %':>16}")

    for n in n_values:
        hx = a / n
        hy = b / n

        result = trapezoid(f, a, b, n)

        # Вычисление погрешностей
        abs_error = abs(I_exact - result)
        rel_error = abs_error / abs(I_exact) * 100

        trapezoid_errors.append(abs_error)

        # Вывод результатов
        print(f"{n:4d} {hx:10.6f} {hy:10.6f} "
              f"{result:15.9f} {I_exact:8.2f} "
              f"{abs_error:15.9f} {rel_error:16.9f}")

    I2_exact = A*B*(A+B)/6

    # Преобразованная подынтегральная функция

    # Метод средних прямоугольников

    # Численное вычисление интеграла
    n_values = N_2D
    midpoint_errors_I2 = []

    print(f"{'n':>4} {'hξ':>10} {'hη':>10} "
          f"{'Интеграл':>15} {'Точное':>8} "
          f"{'Абс. ошибка':>15} {'Отн. ошибка, %':>16}")

    for n in n_values:
        h_xi = 1 / n
        h_eta = 1 / n

        result = midpoint(partial(g, a=A, b=B), 1, 1, n)

        abs_error = abs(I2_exact - result)
        rel_error = abs_error / abs(I2_exact) * 100

        midpoint_errors_I2.append(abs_error)

        print(f"{n:4d} {h_xi:10.6f} {h_eta:10.6f} "
              f"{result:15.9f} {I2_exact:8.2f} "
              f"{abs_error:15.9f} {rel_error:16.9f}")

    I2_exact = A*B*(A+B)/6

    # Преобразованная подынтегральная функция

    # Метод трапеций

    # Численное вычисление интеграла
    n_values = N_2D
    trapezoid_errors_I2 = []

    print(f"{'n':>4} {'hξ':>10} {'hη':>10} "
          f"{'Интеграл':>15} {'Точное':>8} "
          f"{'Абс. ошибка':>15} {'Отн. ошибка, %':>16}")

    for n in n_values:
        h_xi = 1 / n
        h_eta = 1 / n

        result = trapezoid(partial(g, a=A, b=B), 1, 1, n)

        abs_error = abs(I2_exact - result)
        rel_error = abs_error / abs(I2_exact) * 100

        trapezoid_errors_I2.append(abs_error)

        print(f"{n:4d} {h_xi:10.6f} {h_eta:10.6f} "
              f"{result:15.9f} {I2_exact:8.2f} "
              f"{abs_error:15.9f} {rel_error:16.9f}")



    x = np.linspace(0, 3, 100)
    y = 2 - 2 * x / 3

    plt.figure(figsize=(7, 5))

    # Закрашивание области интегрирования
    plt.fill_between(x, 0, y, alpha=0.25)

    # Границы области
    plt.plot(x, y, label=r"$y=2-\frac{2}{3}x$")
    plt.plot([0, 3], [0, 0], color="black")
    plt.plot([0, 0], [0, 2], color="black")

    # Вершины треугольника
    plt.scatter([0, 3, 0], [0, 0, 2], color="black")

    plt.text(0.05, 0.1, "A(0; 0)")
    plt.text(3.05, 0.05, "B(3; 0)")
    plt.text(0.05, 2.05, "C(0; 2)")
    plt.text(0.8, 0.6, "D", fontsize=15)

    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Треугольная область интегрирования")
    plt.xlim(-0.2, 3.6)
    plt.ylim(-0.2, 2.4)
    plt.gca().set_aspect("equal")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig("figures/triangle.png", dpi=300)
    plt.close()



    n_values = np.array(N_2D)

    # Шаг сетки
    h = 3 / n_values

    # Абсолютные погрешности из предыдущих вычислений
    errors_mid = np.array(midpoint_errors)
    errors_trap = np.array(trapezoid_errors)

    # Исключение нулевых погрешностей
    mask_mid = errors_mid > 0
    mask_trap = errors_trap > 0

    plt.figure(figsize=(7, 5))

    plt.loglog(h[mask_mid], errors_mid[mask_mid],
               "o-", label="Метод средних прямоугольников")

    plt.loglog(h[mask_trap], errors_trap[mask_trap],
               "s-", label="Метод трапеций")

    plt.xlabel("Шаг сетки h")
    plt.ylabel("Абсолютная погрешность")
    plt.title("Зависимость абсолютной погрешности от шага сетки (I₁)")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig("figures/error_I1.png", dpi=300)
    plt.close()



    n_values = np.array(N_2D)

    # Шаг сетки
    h = 1 / n_values

    # Абсолютные погрешности из предыдущих вычислений
    errors_mid = np.array(midpoint_errors_I2)
    errors_trap = np.array(trapezoid_errors_I2)

    # Исключение нулевых погрешностей
    mask_mid = errors_mid > 0
    mask_trap = errors_trap > 0

    plt.figure(figsize=(7, 5))

    plt.loglog(h[mask_mid], errors_mid[mask_mid],
               "o-", label="Метод средних прямоугольников")

    plt.loglog(h[mask_trap], errors_trap[mask_trap],
               "s-", label="Метод трапеций")

    plt.xlabel("Шаг сетки h")
    plt.ylabel("Абсолютная погрешность")
    plt.title("Зависимость абсолютной погрешности от шага сетки (I₂)")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig("figures/error_I2.png", dpi=300)
    plt.close()



    a, b, c = A, B, C
    alpha = ALPHA

    # Вершины параллелепипеда в новых координатах
    vertices_new = np.array([
        [0, 0, 0],
        [a, 0, 0],
        [a, b, 0],
        [0, b, 0],
        [0, 0, c],
        [a, 0, c],
        [a, b, c],
        [0, b, c]
    ])

    # Матрица поворота
    R = np.array([
        [np.cos(alpha), -np.sin(alpha), 0],
        [np.sin(alpha),  np.cos(alpha), 0],
        [0, 0, 1]
    ])

    # Вершины в исходных координатах
    vertices_old = vertices_new @ R.T

    # Грани параллелепипеда
    faces = [
        [0, 1, 2, 3],
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [1, 2, 6, 5],
        [2, 3, 7, 6],
        [3, 0, 4, 7]
    ]

    # Функция построения параллелепипеда
    def draw_box(ax, vertices, labels, title):
        polygons = [vertices[face] for face in faces]

        ax.add_collection3d(
            Poly3DCollection(
                polygons,
                facecolors="skyblue",
                edgecolors="blue",
                alpha=0.25
            )
        )

        ax.scatter(*vertices.T, color="blue")

        ax.set_xlabel(labels[0])
        ax.set_ylabel(labels[1])
        ax.set_zlabel(labels[2])
        ax.set_title(title)

        ax.set_xlim(-2, 3.5)
        ax.set_ylim(-0.5, 4)
        ax.set_zlim(0, 1.5)
        ax.set_box_aspect((5.5, 4.5, 1.5))
        ax.view_init(elev=25, azim=-60)

    # Построение двух областей
    fig = plt.figure(figsize=(14, 6))

    ax1 = fig.add_subplot(121, projection="3d")
    draw_box(ax1, vertices_old, ["x", "y", "z"],
             "Исходная область")

    ax2 = fig.add_subplot(122, projection="3d")
    draw_box(ax2, vertices_new, ["u", "v", "w"],
             "Преобразованная область")

    plt.tight_layout()
    plt.savefig("figures/rotation_domains.png", dpi=300)
    plt.close()

    a, b, c = A, B, C
    I_rotation_exact = A*B*C*(A*A+B*B+C*C)/3

    # Преобразованная подынтегральная функция

    # Трёхмерный метод средних прямоугольников

    # Численное вычисление интеграла
    n_values = N_3D
    rotation_errors = []

    print(f"{'n':>4} {'h1':>10} {'h2':>10} {'h3':>10} "
          f"{'Интеграл':>15} {'Точное':>8} "
          f"{'Абс. ошибка':>15} {'Отн. ошибка, %':>16}")

    for n in n_values:
        h1 = a / n
        h2 = b / n
        h3 = c / n

        result = midpoint_3d(g_rotation, a, b, c, n)

        abs_error = abs(I_rotation_exact - result)
        rel_error = abs_error / I_rotation_exact * 100

        rotation_errors.append(abs_error)

        print(f"{n:4d} {h1:10.6f} {h2:10.6f} {h3:10.6f} "
              f"{result:15.9f} {I_rotation_exact:8.2f} "
              f"{abs_error:15.9f} {rel_error:16.9f}")



    # Нормированные шаги сетки
    h_values = 1 / np.array(n_values, dtype=float)

    # Абсолютные погрешности
    errors = np.array(rotation_errors)

    # Исключаем нулевые ошибки для логарифмического масштаба
    mask = errors > 0

    plt.figure(figsize=(8, 5))

    plt.loglog(
        h_values[mask],
        errors[mask],
        marker="o",
        label="Метод средних прямоугольников"
    )

    plt.xlabel("Нормированный шаг h = 1/n")
    plt.ylabel("Абсолютная погрешность")
    plt.title("Погрешность интегрирования при повороте координат")
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()

    plt.savefig("figures/error_rotation.png", dpi=300)
    plt.close()

    # Проверка объёма области (задание 2.1)
    print("\nПроверка объёма:")
    for n in n_values:
        volume = midpoint_3d(g_volume, a, b, c, n)
        print(f"n={n}: V={volume:.9f}, точное={a*b*c}, ошибка={abs(volume-a*b*c):.9f}")

    run_curved_integrals()


# 2.2–2.3. Геометрия, численные таблицы и графики ошибок.
def cylinder(R, H):
    theta = np.linspace(0, np.pi, 50)
    z = np.linspace(0, H, 50)
    r = np.linspace(0, R, 50)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    Theta, Z = np.meshgrid(theta, z)
    X_curved = R * np.cos(Theta)
    Y_curved = R * np.sin(Theta)
    ax.plot_surface(X_curved, Y_curved, Z, color='royalblue', alpha=0.5)

    X_flat, Z_flat = np.meshgrid(np.linspace(-R, R, 50), z)
    Y_flat = np.zeros_like(X_flat)
    ax.plot_surface(X_flat, Y_flat, Z_flat, color='cornflowerblue', alpha=0.5)

    R_grid, Theta_grid = np.meshgrid(r, theta)
    X_cap = R_grid * np.cos(Theta_grid)
    Y_cap = R_grid * np.sin(Theta_grid)

    ax.plot_surface(X_cap, Y_cap, np.zeros_like(X_cap), color='steelblue', alpha=0.5)
    ax.plot_surface(X_cap, Y_cap, np.full_like(X_cap, H), color='steelblue', alpha=0.5)

    # Выделим радиус основания, высоту и плоскость сечения.
    ax.set(xlim=(-R, R), ylim=(0, R), zlim=(0, H), xlabel="x", ylabel="y", zlabel="z")
    ax.set_box_aspect([2 * R, R, H])
    ax.set_proj_type("ortho")
    ax.view_init(elev=24, azim=-62)
    ax.set(xticks=np.arange(-R, R+1), yticks=np.arange(R+1), zticks=np.arange(H+1))
    ax.tick_params(labelsize=10)
    edge = dict(color="#9b3519", lw=2.2, marker="o", ms=4, zorder=10)
    ax.plot([0, R], [0, 0], [H, H], **edge)
    ax.plot([-R, -R], [0, 0], [0, H], **edge)
    label = dict(ha="center", va="center", fontsize=13, zorder=11,
                 bbox=dict(facecolor="white", alpha=0.94, edgecolor="none", pad=2))
    ax.text(0.5*R, 0, 1.085*H, f"$R={R}$", color=edge["color"], **label)
    ax.text(-R, 0, 0.52*H, f"$H={H}$", color=edge["color"], **label)
    ax.text(0, 0, H/2, "$y=0$", color="#142d56", **label)
    ax.set_title("Область интегрирования: половина цилиндра", fontsize=14, pad=8)

    fig.savefig("figures/cylinder.pdf", bbox_inches="tight")
    plt.close(fig)


def sphere(R):
    theta = np.linspace(0, 2 * np.pi, 50)
    phi = np.linspace(0, np.pi / 2, 50)
    r = np.linspace(0, R, 50)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    Theta, Phi = np.meshgrid(theta, phi)
    X = R * np.sin(Phi) * np.cos(Theta)
    Y = R * np.sin(Phi) * np.sin(Theta)
    Z = R * np.cos(Phi)
    ax.plot_surface(X, Y, Z, color='royalblue', alpha=0.5)

    R_grid, Theta_grid = np.meshgrid(r, theta)
    X_cap = R_grid * np.cos(Theta_grid)
    Y_cap = R_grid * np.sin(Theta_grid)
    Z_cap = np.zeros_like(X_cap)

    ax.plot_surface(
        X_cap, Y_cap, Z_cap,
        color='steelblue', alpha=0.5
    )

    ax.set(xlim=(-R, R), ylim=(-R, R), zlim=(0, R), xlabel="x", ylabel="y", zlabel="z")
    ax.set_box_aspect([2 * R, 2 * R, R])
    ax.set_proj_type("ortho")
    ax.view_init(elev=27, azim=-60)
    ax.set(xticks=np.arange(-R, R+1), yticks=np.arange(-R, R+1), zticks=np.arange(R+1))
    ax.tick_params(labelsize=10)
    # Экватор и радиус основания лежат в плоскости z = 0.
    ax.plot(R*np.cos(theta), R*np.sin(theta), np.zeros_like(theta), color="#224777", lw=1.6, zorder=8)
    ax.plot([0, R], [0, 0], [0, 0], color="#9b3519", lw=2.2, marker="o", ms=4, zorder=10)
    label = dict(ha="center", va="center", fontsize=13, zorder=11,
                 bbox=dict(facecolor="white", alpha=0.94, edgecolor="none", pad=2))
    ax.text(0.50*R, 0, 0.18*R, f"$R={R}$", color="#9b3519", **label)
    ax.text(-0.40*R, -0.30*R, 0, "$z=0$", color="#142d56", **label)
    ax.set_title("Область интегрирования: половина шара", fontsize=14)

    fig.savefig("figures/sphere.pdf", bbox_inches="tight")
    plt.close(fig)


def run_curved_integrals():
    R, H = RADIUS, HEIGHT
    ns = np.array(N_3D)
    cylinder(R, H)
    sphere(R)
    exact_cylinder = np.pi * (H*R**2/2 + H*R**4/4 + H**2*R**2/4)
    exact_sphere = 2*np.pi*R**5/15
    tasks = (
        ("2.2. Цилиндрические координаты", lambda n, v: sol.midpoint_cylinder(n, volume=v, R=R, H=H),
         exact_cylinder, np.pi*R**2*H/2, (R, np.pi, H), "integration_error.pdf"),
        ("2.3. Сферические координаты", lambda n, v: sol.midpoint_sphere(n, volume=v, R=R),
         exact_sphere, 2*np.pi*R**3/3, (R, 2*np.pi, np.pi/2), "integration_error_2_3.pdf"),
    )
    def plot_error(errors, filename, title):
        fig, ax = plt.subplots(figsize=(7, 5))
        errors = np.asarray(errors)
        mask = errors > 1e-12
        ax.loglog(1/ns[mask], errors[mask], "o-", label="Абсолютная ошибка")
        ax.set(xlabel="Нормированный шаг h = 1/n", ylabel="Абсолютная ошибка", title=title)
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()
        fig.tight_layout()
        fig.savefig(Path("figures") / filename)
        plt.close(fig)

    for title, compute, exact, exact_vol, lengths, filename in tasks:
        print("\n" + title)
        errors, volume_errors = [], []
        print("n | h1 | h2 | h3 | I | I точное | ΔI | δI, % | V | V точное | ΔV")
        for n in ns:
            value, volume = compute(int(n), False), compute(int(n), True)
            error, vol_error = abs(value-exact), abs(volume-exact_vol)
            errors.append(error)
            volume_errors.append(vol_error)
            steps = " | ".join(f"{length/n:.9f}" for length in lengths)
            print(f"{n} | {steps} | {value:.9f} | {exact:.9f} | {error:.9f} | {100*error/abs(exact):.9f} | {volume:.9f} | {exact_vol:.9f} | {vol_error:.9f}")
        plot_error(errors, filename, title)
        if filename == "integration_error_2_3.pdf":
            plot_error(volume_errors, "volume_error.pdf", "Полушар: ошибка объёма")


# 3.1–3.3. Аналитические результаты варианта 7

def plot_levels():
    """3.1. При постоянном времени ответа постоянен запас мощности."""
    lam = np.linspace(240, 450, 300)
    colors = ("#614692", "#cc592d", "#136c82", "#41753c", "#765742")
    fig, ax = plt.subplots(figsize=(8.6, 4.2), layout="constrained")
    for ms, color in zip((10, 15, 25, 50, 100), colors):
        resource = (lam + 1000 / ms) / 40
        ax.plot(lam, resource, lw=2.3 if ms == 25 else 1.4, color=color, label=f"{ms} мс")
    ax.scatter(360, 10, s=56, c="#151922", edgecolor="white", zorder=5)
    ax.annotate("Рабочая точка (360, 10)", xy=(360, 10), xytext=(270, 12.5),
                arrowprops=dict(arrowstyle="->", color="#151922", shrinkB=5))
    ax.set(title="Линии уровня задержки при μ = 40", xlabel="Поток λ, запросов/с",
           ylabel="Ресурс c, реплики", xlim=(240, 450))
    ax.legend(loc="lower right", title="Задержка T", fontsize=9)
    ax.grid(alpha=0.25)
    Path("figures").mkdir(exist_ok=True)
    fig.savefig("figures/task31_levels.png", dpi=190)
    plt.close(fig)


def run_analytical_checks():
    """Подстановки варианта 7 для 3.1–3.3."""
    lam, mu, c = sol.LAMBDA, sol.MU1, C0
    s = mu * c - lam
    print(f"3.1. s={s:g}, ρ={lam/(mu*c):g}, q*={lam/s:g}, T={1000/s:g} мс")
    print(f"Эластичности: Eλ={lam/s:g}, Ec={-mu*c/s:g}")
    plot_levels()

    # Одновременное изменение потока и ресурса в 3.2.4.
    dlam, dc = DELTA_LAM, DELTA_C
    d = dlam - mu * dc
    first = 1/s + d/s**2
    second = first + d**2/s**3
    print(f"3.2. T₁={1000*first:g}, T₂={1000*second:g}, точно {1000/(s-d):.6f} мс")

    print("3.3.    u₀      q*      c*       A      k*")
    for u0 in (0.6, 0.75, 0.9):
        A = lam * (1 - u0)**2 / u0
        print(f"      {u0:4.2f} {u0/(1-u0):7.2f} {lam/(mu*u0):7.2f} {A:7.2f} {A/4:7.2f}")


# 3.5.1–3.5.4. Проверка прогнозов и регулятора

def run_checks_35():
    lam, mu, c = sol.LAMBDA, sol.MU1, C0
    s = mu * c - lam
    colors = ("#136c82", "#cc592d", "#614692")
    folder = Path("figures")
    folder.mkdir(exist_ok=True)

    def save_pair(fig, name, xlabel):
        for ax in fig.axes:
            ax.set_xlabel(xlabel)
            ax.grid(alpha=0.25)
            ax.legend(frameon=False, fontsize=9)
        fig.savefig(folder / f"task35_{name}.png", dpi=190)
        plt.close(fig)

    def compare(name, exact, estimate):
        err = abs(estimate - exact)
        print(f"{name}: точное={exact:.12g}, численное={estimate:.12g}, "
              f"Δ={err:.5g}, δ={err/abs(exact):.5g}")

    def delay(x):
        return 1 / (mu * x[1] - x[0])

    # 3.5.1. Только положительные шаги, меньшие запаса s.
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 3.8), layout="constrained")
    hs = np.array([m * 10.**p for p in range(-12, 1) for m in range(1, 10)] + [10.])
    exact = 1 / s**2
    for central, label, color in zip((False, True), ("Правая", "Центральная"), colors):
        values = np.array([sol.partial(delay, [lam, c], 0, h, central) for h in hs])
        errors = abs(values - exact)
        j = np.argmin(errors)
        compare(f"{label} разность, h={hs[j]:g}", exact, values[j])
        left.loglog(hs, errors, color=color, label=label)
        left.scatter(hs[j], errors[j], color=color, zorder=3)
    left.set(title=r"Ошибка производной $\partial T/\partial \lambda$",
             ylabel="Абсолютная ошибка, с²/запрос")

    # 3.5.2. Постепенно добавляем члены ряда при росте трафика.
    h = np.arange(1, 1000) * s / 1000
    actual = 1 / (s - h)
    forecast = np.full_like(h, 1 / s)
    for m in (1, 2, 3):
        forecast += (h / s)**m / s
        compare(f"P{m} при h=s/2, мс", 1000 * actual[499], 1000 * forecast[499])
        right.semilogy(h, 1000 * abs(forecast - actual), color=colors[m-1],
                       label=f"Порядок {m}")
    for j in (749, 998):  # Сравниваем P₃ и точную задержку ещё в двух узлах.
        compare(f"P3 при h={h[j]:g}, мс", 1000 * actual[j], 1000 * forecast[j])
    right.set(title="Ошибка прогноза задержки", ylabel="Абсолютная ошибка, мс")
    save_pair(fig, "errors", "Приращение h, запросов/с")

    # 3.5.3. Рост быстрой моды к концу 40 шагов.
    u0, k = 0.75, 4.
    q_star, c_star = u0 / (1 - u0), lam / (mu * u0)
    A = lam * (1 - u0)**2 / u0
    nu = np.roots([1, A, k * A])
    dt_max = min(-2 * nu.real / abs(nu)**2)
    for q0 in (3.01, 3.001):
        def unstable(dt):
            q, _ = sol.euler(lam, mu, u0, k, q0, c_star, dt, 40)
            return abs(q[40] - q_star) >= abs(q[20] - q_star)

        limit = sol.bisect_threshold(unstable, 0.075, 0.081, 1e-9)
        compare(f"Граница шага, с, q(0)={q0}", dt_max, limit)

    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
    for dt, color in zip((0.081, 0.077), colors[1::-1]):
        t = dt * np.arange(41)
        q, resource = sol.euler(lam, mu, u0, k, 3.01, c_star, dt, 40)
        for ax, y in ((left, q), (right, resource)):
            ax.plot(t, y, ".-", lw=1.2, ms=4, color=color, label=f"Δt = {dt} с")
    left.set(title="Очередь", ylabel="q(t), запросы")
    right.set(title="Ресурс", ylabel="c(t), реплики")
    save_pair(fig, "euler", "Время t, с")

    # 3.5.4. Ищем два перехода через c* при разных шагах и допусках.
    for u0 in (0.6, 0.75, 0.9):
        q0 = 0.99 * u0 / (1 - u0)
        c_star = lam / (mu * u0)
        k_star = lam * (1 - u0)**2 / (4 * u0)
        for dt, tol in ((0.001, 1e-8), (0.0005, 1e-8), (0.0005, 1e-6)):
            def detected(k):
                _, resource = sol.euler(lam, mu, u0, k, q0, 1.0001 * c_star,
                                        dt, round(12 / dt))
                return sol.has_oscillations(resource, c_star, tol)

            limit = sol.bisect_threshold(detected, 0.5, 35., 1e-4)
            compare(f"k*, 1/с, u₀={u0}, Δt={dt}, допуск={tol:g}", k_star, limit)

    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
    u0, dt = 0.75, 0.0005
    c_star = lam / (mu * u0)
    for k, color in zip((7.5, 12.), colors):
        _, resource = sol.euler(lam, mu, u0, k, 2.97, 1.0001 * c_star, dt, 1600)
        z = (resource - c_star) / (resource[0] - c_star)
        for ax in (left, right):
            ax.plot(dt * np.arange(len(z)), z, color=color, lw=2, label=f"k = {k:g} с⁻¹")
    for ax in (left, right):
        ax.axhline(0, color="0.35", lw=0.9, ls="--")
    left.set(title="Отклонение ресурса при $u_0=0.75$", ylabel=r"$(c-c^*)/(c(0)-c^*)$")
    right.set(title="Повторное пересечение", xlim=(0.24, 0.79), ylim=(-0.13, 0.14))
    save_pair(fig, "flapping", "Время t, с")


def run_resource_descent():
    # 3.4 и 3.5.5. Теоретический ответ и две траектории спуска.
    loads = sol.LAMBDA / np.array([sol.MU1, sol.MU2])
    exact = loads + np.sqrt(sol.B_COST / sol.A_COST * loads)
    fixed = loads + (N_TOTAL - loads.sum()) * np.sqrt(loads) / np.sqrt(loads).sum()
    print("Без ограничения:", exact, "Φ =", sol.resource_cost(exact))
    print(f"При N={N_TOTAL:g}:", fixed, "Φ =", sol.resource_cost(fixed))
    print("Исходные настройки:", sol.U_START, sol.K_START)

    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    x, y = np.meshgrid(np.linspace(9.7, 17.4, 400), np.linspace(8.7, 10.55, 240))
    lines = left.contour(x, y, sol.resource_cost((x, y)),
                         levels=[30.45, 30.6, 31, 32, 34, 38, 42, 48],
                         colors="#8b9fad", linewidths=0.9)
    left.clabel(lines, fmt="%g", fontsize=8)
    for dec, label, color in [(False, "Постоянный шаг", "#136c82"),
                              (True, "Убывающий шаг", "#cc592d")]:
        path = sol.resource_descent(dec)
        point = path[-1]
        errors = np.max(abs(path - exact), axis=1)
        print(f"{label}: {len(path)-1} шагов, c=({point[0]:.10f}, {point[1]:.10f}), "
              f"Φ={sol.resource_cost(point):.12f}, Δc={errors[-1]:.4g}, "
              f"δc={errors[-1]/max(exact):.4g}, ΔΦ={abs(sol.resource_cost(point)-sol.resource_cost(exact)):.4g}")
        left.plot(*path.T, ".-", ms=4, color=color, label=label)
        right.semilogy(errors, color=color, label=label)
    left.plot(10, 10, "ko", ms=5, label="Старт")
    left.plot(*exact, "*", color="#372763", ms=13, label="Минимум")
    left.set(title="Линии уровня затрат Φ", xlabel="Ресурс первого звена, реплики",
             ylabel="Ресурс второго звена, реплики")
    right.set(title="Сходимость спуска", xlabel="Число шагов",
              ylabel=r"$\|c^{(n)}-c^*\|_\infty$, реплики")
    left.legend(ncol=2, loc="lower center", fontsize=8)
    right.legend(frameon=False, fontsize=9)
    right.grid(alpha=0.25)
    fig.savefig("figures/task35_descent.png", dpi=190)
    plt.close(fig)


def run_daily_experiment():
    # 3.6. Каждый узел сетки соответствует отдельному моделированию суток.
    from concurrent.futures import ThreadPoolExecutor

    dt = 0.0025
    path, norm = sol.tune_controller(dt)
    u, k, costs = path.T
    print(f"Спуск за {len(path)-1} шагов, норма градиента {norm:.6g}")
    for j in range(len(path)):
        print(f"{j:2d}  u₀={u[j]:.10f}  k={k[j]:.8f}  Φ={costs[j]:.12f}")
    print(f"Экономия {costs[0]-costs[-1]:.9g} ({100*(1-costs[-1]/costs[0]):.8f}%)")
    for step in (2*dt, dt, dt/2):
        for j in (0, -1):
            avg, qmin, qmax, cmin, cmax = sol.simulate_day(u[j], k[j], step)
            print(f"Δt={step:g}, k={k[j]:.5f}: Φ={avg:.12f}, "
                  f"q=[{qmin:.6f}, {qmax:.6f}], c=[{cmin:.6f}, {cmax:.6f}]")
    print("Построение линий уровня, 17 × 17 суточных прогонов...", flush=True)
    x, y = np.meshgrid(np.linspace(0.6795, 0.6803, 17), np.linspace(9, 81, 17))

    def daily_cost(u0, rate):
        return sol.simulate_day(u0, rate, dt)[0]

    with ThreadPoolExecutor(max_workers=4) as pool:
        values = list(pool.map(daily_cost, x.flat, y.flat))
    excess = 1e6 * (np.array(values).reshape(x.shape) - costs[-1])
    if not np.isfinite(excess).all():
        raise ValueError("Недопустимая траектория на сетке")
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained",
                                      gridspec_kw={"width_ratios": [1.32, 1]})
    lines = left.contour(x, y, excess, levels=[0.1, 0.5, 1, 2, 4, 7, 10, 15, 20],
                         colors="#608897", linewidths=1)
    left.clabel(lines, fmt="%g", fontsize=8)
    left.plot(u, k, "o-", lw=2, ms=4, color="#cc592d", label="Спуск")
    left.plot(u[0], k[0], "ko", ms=6, label="Старт")
    left.plot(u[-1], k[-1], "*", ms=13, color="#372763", label="Итог")
    left.set(title=r"Линии уровня $10^6(\overline{\Phi}-\overline{\Phi}_{\mathrm{min}})$",
             xlabel=r"Целевая загрузка $u_0$", ylabel=r"Скорость реакции $k$, с⁻¹")
    left.set_xticks(np.arange(0.6796, 0.68031, 0.0002))
    left.ticklabel_format(useOffset=False, axis="x")
    left.legend(ncol=3, loc="upper center", fontsize=8)
    right.plot(1e6 * (costs[0] - costs), "o-", ms=4, color="#136c82")
    right.set(title="Снижение средних затрат", xlabel="Число шагов",
              ylabel=r"$10^6(\overline{\Phi}_{0}-\overline{\Phi}_j)$")
    right.set_xticks(range(0, len(path), 2))
    right.grid(alpha=0.25)
    fig.savefig("figures/task36_descent.png", dpi=190)
    plt.close(fig)



def main():
    import argparse
    parser = argparse.ArgumentParser(description="Лабораторная по математическому анализу. Вариант 7")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--integrals", action="store_true", help="Только задания 1–2")
    group.add_argument("--task3", action="store_true", help="Только задание 3")
    parser.add_argument("--skip-daily", action="store_true", help="Пропустить длительный эксперимент 3.6")
    args = parser.parse_args()
    Path("figures").mkdir(exist_ok=True)
    if not args.task3:
        run_integrals()
    if not args.integrals:
        run_analytical_checks()
        run_checks_35()
        run_resource_descent()
        if not args.skip_daily:
            run_daily_experiment()
        else:
            print("3.6 пропущено по флагу --skip-daily")


if __name__ == "__main__":
    main()
