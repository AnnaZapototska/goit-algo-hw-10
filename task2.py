import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi


def f(x):
    return x ** 2


# Межі інтегрування
a = 0
b = 2

# MONTE CARLO METHOD


# Кількість випадкових точок
N = 100000

# Генеруємо випадкові x та y
x_random = np.random.uniform(a, b, N)
y_random = np.random.uniform(0, f(b), N)

# Перевіряємо чи точки під графіком
inside = y_random <= f(x_random)

# Кількість точок під графіком
inside_points = np.sum(inside)

# Площа прямокутника
rectangle_area = (b - a) * f(b)

# Оцінка інтеграла
monte_carlo_area = rectangle_area * inside_points / N


quad_result, error = spi.quad(f, a, b)

# ANALYTICAL RESULT
# Інтеграл x²:
# x³ / 3

analytical_result = (b ** 3) / 3 - (a ** 3) / 3

# OUTPUT

print("Monte Carlo integral:")
print(f"{monte_carlo_area:.6f}")

print("\nScipy quad integral:")
print(quad_result)

print("\nScipy estimated error:")
print(error)

print("\nAnalytical integral:")
print(analytical_result)

print("\nAbsolute error:")
print(abs(monte_carlo_area - analytical_result))


x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()

# Графік функції
ax.plot(x, y, 'r', linewidth=2)

# Заповнення області
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

# Точки Monte Carlo
ax.scatter(
    x_random[inside],
    y_random[inside],
    s=1,
    alpha=0.3
)

# Межі
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')

# Налаштування
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.5])

ax.set_xlabel('x')
ax.set_ylabel('f(x)')

ax.set_title('Monte Carlo Integration')

plt.grid()
plt.show()