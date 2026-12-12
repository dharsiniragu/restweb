
import sympy as sp

func_str = input("enter the function:")
x = sp.symbols("x")
f_expr = sp.sympify(func_str)
f_prime_expr = sp.diff(f_expr, x)
f = sp.lambdify(x, f_expr, "numpy")
f_prime = sp.lambdify(x, f_prime_expr, "numpy")

x0 = float(input("enter the initial approximation:"))
tolerance = 1e-6
max_iter = 100

for i in range(1, max_iter + 1):
    f_x0 = f(x0)
    f1_x0 = f_prime(x0)
    if f1_x0 == 0:
        print("derivative is zero.method fails.")
        break
    x_new = x0 - f_x0 / f1_x0
    print(f"iteration{i}:x={x_new:.4f},f(x)={f(x_new):.4f}")
    if abs(x_new - x0) < tolerance:
        print(f"\nconverged to root:{x_new:.4f} ater {i} iteration")
        break
    x0 = x_new
else:
    print(f"\nmethod did not converge after {max_iter} iteration")  