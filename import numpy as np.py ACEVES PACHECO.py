import numpy as np
import matplotlib.pyplot as plt
def p(x,a,b,c,d,e):
    return a*x**4 + b*x**3 + c*x**2 +d*x + e
a, b, c, d, e = 1, -3, 2, 5, -4
x_vals = np.linspace(-5, 5, 400)
y_vals = p(x_vals, a. b, c, d, e)
plt. plot(x_vals, y_vals, label=f'p(x) = [a]x4 + [b]x3 + [c]x2 + [d]x + [e]' )
plt.axhline(0,color='black',linewidth=1) 
plt.axhline(0,color='black',linewidth=1)
plt.grid(true, linestyle='--', alpha=0.6)
plt.legend()
plt.xlabel("x")
plt.ylabel("p(x)")
plt.title("grafico del polinomio de grado 4")
plt.show()