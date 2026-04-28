clc;
clear;

f = @(x) 0.02*x.^2 - 2*x - 100;
df = @(x) 0.04*x - 2;

tolerancia = 0.0001;
max_iter = 100;

%% MÉTODO DE BISECCIÓN

a = 100;
b = 200;

errores_biseccion = [];

fprintf("\nMÉTODO DE BISECCIÓN\n");
fprintf("Iter\t a\t\t b\t\t xr\t\t f(xr)\t\t Error\n");

tic;

if f(a) * f(b) > 0
    fprintf("No hay cambio de signo.\n");
else
    for i = 1:max_iter
        xr = (a + b) / 2;
        error = abs(b - a) / 2;

        errores_biseccion(end+1) = error;

        fprintf("%d\t %.6f\t %.6f\t %.6f\t %.6f\t %.6f\n", ...
            i, a, b, xr, f(xr), error);

        if abs(f(xr)) < tolerancia || error < tolerancia
            break;
        end

        if f(a) * f(xr) < 0
            b = xr;
        else
            a = xr;
        end
    end
end

tiempo_biseccion = toc;

fprintf("\nRaíz aproximada por Bisección: %.6f\n", xr);
fprintf("Error final: %.6f\n", error);
fprintf("Tiempo: %.8f segundos\n", tiempo_biseccion);

figure;
plot(1:length(errores_biseccion), errores_biseccion, '-o');
title("Error del Método de Bisección");
xlabel("Iteración");
ylabel("Error");
grid on;


%% MÉTODO DE NEWTON

x0 = 150;
errores_newton = [];

fprintf("\nMÉTODO DE NEWTON\n");
fprintf("Iter\t x0\t\t f(x0)\t\t df(x0)\t\t x1\t\t Error\n");

tic;

for i = 1:max_iter
    x1 = x0 - f(x0) / df(x0);
    error = abs(x1 - x0);

    errores_newton(end+1) = error;

    fprintf("%d\t %.6f\t %.6f\t %.6f\t %.6f\t %.6f\n", ...
        i, x0, f(x0), df(x0), x1, error);

    if error < tolerancia
        break;
    end

    x0 = x1;
end

tiempo_newton = toc;

fprintf("\nRaíz aproximada por Newton: %.6f\n", x1);
fprintf("Error final: %.6f\n", error);
fprintf("Tiempo: %.8f segundos\n", tiempo_newton);

figure;
plot(1:length(errores_newton), errores_newton, '-o');
title("Error del Método de Newton");
xlabel("Iteración");
ylabel("Error");
grid on;


%% MÉTODO DE LA SECANTE

x0 = 100;
x1 = 200;

errores_secante = [];

fprintf("\nMÉTODO DE LA SECANTE\n");
fprintf("Iter\t x0\t\t x1\t\t x2\t\t f(x2)\t\t Error\n");

tic;

for i = 1:max_iter
    x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0));
    error = abs(x2 - x1);

    errores_secante(end+1) = error;

    fprintf("%d\t %.6f\t %.6f\t %.6f\t %.6f\t %.6f\n", ...
        i, x0, x1, x2, f(x2), error);

    if error < tolerancia
        break;
    end

    x0 = x1;
    x1 = x2;
end

tiempo_secante = toc;

fprintf("\nRaíz aproximada por Secante: %.6f\n", x2);
fprintf("Error final: %.6f\n", error);
fprintf("Tiempo: %.8f segundos\n", tiempo_secante);

figure;
plot(1:length(errores_secante), errores_secante, '-o');
title("Error del Método de la Secante");
xlabel("Iteración");
ylabel("Error");
grid on;