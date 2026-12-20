from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import solution as sol
from solution import f, midpoint, trapezoid, g, g_rotation, midpoint_3d, g_volume

def main():
    import matplotlib.pyplot as plt
    import os
    import numpy as np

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
    os.makedirs("figures", exist_ok=True)
    plt.savefig("figures/rectangle.png", dpi=300)

    plt.show()

    a = 3
    b = 2
    I_exact = 35

    # Подынтегральная функция

    # Метод средних прямоугольников

    # Численное вычисление интеграла
    n_values = [4, 8, 16, 32, 64]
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

    a = 3
    b = 2
    I_exact = 35

    # Подынтегральная функция


    # Метод трапеций


    # Численное вычисление интеграла
    n_values = [4, 8, 16, 32, 64]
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

    I2_exact = 5

    # Преобразованная подынтегральная функция

    # Метод средних прямоугольников

    # Численное вычисление интеграла
    n_values = [4, 8, 16, 32, 64]
    midpoint_errors_I2 = []

    print(f"{'n':>4} {'hξ':>10} {'hη':>10} "
          f"{'Интеграл':>15} {'Точное':>8} "
          f"{'Абс. ошибка':>15} {'Отн. ошибка, %':>16}")

    for n in n_values:
        h_xi = 1 / n
        h_eta = 1 / n

        result = midpoint(g, 1, 1, n)

        abs_error = abs(I2_exact - result)
        rel_error = abs_error / abs(I2_exact) * 100

        midpoint_errors_I2.append(abs_error)

        print(f"{n:4d} {h_xi:10.6f} {h_eta:10.6f} "
              f"{result:15.9f} {I2_exact:8.2f} "
              f"{abs_error:15.9f} {rel_error:16.9f}")

    I2_exact = 5

    # Преобразованная подынтегральная функция

    # Метод трапеций

    # Численное вычисление интеграла
    n_values = [4, 8, 16, 32, 64]
    trapezoid_errors_I2 = []

    print(f"{'n':>4} {'hξ':>10} {'hη':>10} "
          f"{'Интеграл':>15} {'Точное':>8} "
          f"{'Абс. ошибка':>15} {'Отн. ошибка, %':>16}")

    for n in n_values:
        h_xi = 1 / n
        h_eta = 1 / n

        result = trapezoid(g, 1, 1, n)

        abs_error = abs(I2_exact - result)
        rel_error = abs_error / abs(I2_exact) * 100

        trapezoid_errors_I2.append(abs_error)

        print(f"{n:4d} {h_xi:10.6f} {h_eta:10.6f} "
              f"{result:15.9f} {I2_exact:8.2f} "
              f"{abs_error:15.9f} {rel_error:16.9f}")

    import numpy as np
    import matplotlib.pyplot as plt
    import os

    os.makedirs("figures", exist_ok=True)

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
    plt.show()

    import numpy as np
    import matplotlib.pyplot as plt
    import os

    os.makedirs("figures", exist_ok=True)

    n_values = np.array([4, 8, 16, 32, 64])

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
    plt.show()

    import numpy as np
    import matplotlib.pyplot as plt
    import os

    os.makedirs("figures", exist_ok=True)

    n_values = np.array([4, 8, 16, 32, 64])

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
    plt.show()

    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    import os

    os.makedirs("figures", exist_ok=True)

    a, b, c = 3, 2, 1
    alpha = np.pi / 3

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
    plt.show()

    a, b, c = 3, 2, 1
    I_rotation_exact = 28

    # Преобразованная подынтегральная функция

    # Трёхмерный метод средних прямоугольников

    # Численное вычисление интеграла
    n_values = [8, 16, 32, 64]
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

    import numpy as np
    import matplotlib.pyplot as plt
    import os

    os.makedirs("figures", exist_ok=True)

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
    plt.show()

    # Проверка объёма области (задание 2.1)
    print("\nПроверка объёма:")
    for n in n_values:
        volume = midpoint_3d(g_volume, a, b, c, n)
        print(f"n={n}: V={volume:.9f}, точное={a*b*c}, ошибка={abs(volume-a*b*c):.9f}")

    # Область интегрирования: половина цилиндра
    def cylinder():
        R = 2.0
        H = 3.0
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

        ax.set_box_aspect([2 * R, R, H])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.tick_params(axis="x", labelsize=8)
        ax.tick_params(axis="y", labelsize=8)
        ax.tick_params(axis="z", labelsize=8)
        ax.set_title('Область интегрирования: половина цилиндра')

        plt.show()

    # График зависимости абсолютной ошибки от нормированного шага h = 1/n
    def integration_error():
        x = [1 / 8, 1 / 16, 1 / 32, 1 / 64]
        y = [0.29452431, 0.07363108, 0.01840777, 0.00460194]

        plt.plot(x, y, marker="o", linestyle="-", label="Абсолютная ошибка", color="crimson")
        plt.xscale("log")
        plt.yscale("log")
        plt.legend(loc='upper left', frameon=True)
        plt.xlabel(r'Нормированный шаг $h = 1/n$')
        plt.ylabel(r'$\Delta_n$')
        plt.grid(True)

        plt.show()

        # Область интегрирования: половина шара

    def sphere():
        R = 2.0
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

        ax.set_box_aspect([1, 1, 0.5])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.tick_params(axis="x", labelsize=8)
        ax.tick_params(axis="y", labelsize=8)
        ax.tick_params(axis="z", labelsize=8)
        ax.set_title('Область интегрирования: половина шара')

        plt.show()

    # График зависимости абсолютной ошибки от нормированного шага h = 1/n
    def integration_error_2_3():
        x = [1 / 8, 1 / 16, 1 / 32, 1 / 64]
        y = [0.10979174, 0.02747509, 0.00687047, 0.00171772]

        plt.plot(x, y, marker="o", linestyle="-", label="Абсолютная ошибка", color="salmon")
        plt.xscale("log")
        plt.yscale("log")
        plt.legend(loc='upper left', frameon=True)
        plt.xlabel(r'Нормированный шаг $h = 1/n$')
        plt.ylabel(r'$\Delta_n$')
        plt.grid(True)

        plt.show()

    # График зависимости абсолютной ошибки от нормированного шага h = 1/n при расчете объема
    def volume_error():
        x = [1 / 8, 1 / 16, 1 / 32, 1 / 64]
        y = [0.03860964, 0.00963835, 0.00240871, 0.00060212]

        plt.plot(x, y, marker="o", linestyle="-", label="Абсолютная ошибка", color="tomato")
        plt.xscale("log")
        plt.yscale("log")
        plt.legend(loc='upper left', frameon=True)
        plt.xlabel(r'Нормированный шаг $h = 1/n$')
        plt.ylabel(r'$\Delta_n$')
        plt.grid(True)

        plt.show()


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
    lam, mu, c = sol.LAMBDA, sol.MU1, 10.
    s = mu * c - lam
    print(f"3.1. s={s:g}, ρ={lam/(mu*c):g}, q*={lam/s:g}, T={1000/s:g} мс")
    print(f"Эластичности: Eλ={lam/s:g}, Ec={-mu*c/s:g}")
    plot_levels()

    # Одновременное изменение потока и ресурса в 3.2.4.
    dlam, dc = 20., 0.1
    d = dlam - mu * dc
    first = 1/s + d/s**2
    second = first + d**2/s**3
    print(f"3.2. T₁={1000*first:g}, T₂={1000*second:g}, точно {1000/(s-d):.6f} мс")

    print("3.3.    u₀      q*      c*       A      k*")
    for u0 in (0.6, 0.75, 0.9):
        A = lam * (1 - u0)**2 / u0
        print(f"      {u0:4.2f} {u0/(1-u0):7.2f} {lam/(mu*u0):7.2f} {A:7.2f} {A/4:7.2f}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--task3", action="store_true", help="Аналитические результаты 3.1–3.3")
    if parser.parse_args().task3:
        run_analytical_checks()
    else:
        main()
