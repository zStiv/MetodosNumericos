import matplotlib.pyplot as plt
import time

def f(x):
    return 0.02*x**2 - 2*x - 100

def df(x):
    return 0.04*x - 2


def biseccion(a, b, tolerancia, max_iter):
    iteraciones = []
    errores = []

    if f(a) * f(b) > 0:
        print("No hay cambio de signo.")
        return

    inicio = time.time()

    for i in range(1, max_iter + 1):
        xr = (a + b) / 2
        error = abs(b - a) / 2

        iteraciones.append([i, a, b, xr, f(xr), error])
        errores.append(error)

        if abs(f(xr)) < tolerancia or error < tolerancia:
            break

        if f(a) * f(xr) < 0:
            b = xr
        else:
            a = xr

    fin = time.time()

    print("\nMÉTODO DE BISECCIÓN")
    print("Iter | a | b | xr | f(xr) | Error")
    for fila in iteraciones:
        print(f"{fila[0]} | {fila[1]:.6f} | {fila[2]:.6f} | {fila[3]:.6f} | {fila[4]:.6f} | {fila[5]:.6f}")

    print(f"\nRaíz aproximada: {xr:.6f}")
    print(f"Error final: {error:.6f}")
    print(f"Tiempo: {fin - inicio:.8f} segundos")

    plt.figure()
    plt.plot(range(1, len(errores)+1), errores, marker='o')
    plt.title("Error del Método de Bisección")
    plt.xlabel("Iteración")
    plt.ylabel("Error")
    plt.grid(True)
    plt.show()

    return xr


def newton(x0, tolerancia, max_iter):
    iteraciones = []
    errores = []

    inicio = time.time()

    for i in range(1, max_iter + 1):
        x1 = x0 - f(x0) / df(x0)
        error = abs(x1 - x0)

        iteraciones.append([i, x0, f(x0), df(x0), x1, error])
        errores.append(error)

        if error < tolerancia:
            break

        x0 = x1

    fin = time.time()

    print("\nMÉTODO DE NEWTON")
    print("Iter | x0 | f(x0) | f'(x0) | x1 | Error")
    for fila in iteraciones:
        print(f"{fila[0]} | {fila[1]:.6f} | {fila[2]:.6f} | {fila[3]:.6f} | {fila[4]:.6f} | {fila[5]:.6f}")

    print(f"\nRaíz aproximada: {x1:.6f}")
    print(f"Error final: {error:.6f}")
    print(f"Tiempo: {fin - inicio:.8f} segundos")

    plt.figure()
    plt.plot(range(1, len(errores)+1), errores, marker='o')
    plt.title("Error del Método de Newton")
    plt.xlabel("Iteración")
    plt.ylabel("Error")
    plt.grid(True)
    plt.show()

    return x1


def secante(x0, x1, tolerancia, max_iter):
    iteraciones = []
    errores = []

    inicio = time.time()

    for i in range(1, max_iter + 1):
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        error = abs(x2 - x1)

        iteraciones.append([i, x0, x1, x2, f(x2), error])
        errores.append(error)

        if error < tolerancia:
            break

        x0 = x1
        x1 = x2

    fin = time.time()

    print("\nMÉTODO DE LA SECANTE")
    print("Iter | x0 | x1 | x2 | f(x2) | Error")
    for fila in iteraciones:
        print(f"{fila[0]} | {fila[1]:.6f} | {fila[2]:.6f} | {fila[3]:.6f} | {fila[4]:.6f} | {fila[5]:.6f}")

    print(f"\nRaíz aproximada: {x2:.6f}")
    print(f"Error final: {error:.6f}")
    print(f"Tiempo: {fin - inicio:.8f} segundos")

    plt.figure()
    plt.plot(range(1, len(errores)+1), errores, marker='o')
    plt.title("Error del Método de la Secante")
    plt.xlabel("Iteración")
    plt.ylabel("Error")
    plt.grid(True)
    plt.show()

    return x2


# DATOS
tolerancia = 0.0001
max_iter = 100

biseccion(100, 200, tolerancia, max_iter)
newton(150, tolerancia, max_iter)
secante(100, 200, tolerancia, max_iter)