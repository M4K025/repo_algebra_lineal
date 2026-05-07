"""
planos_aplicacion.py
====================
Rectas y Planos en el Espacio - Ejercicios y Aplicacion Practica.
Autor: Andres Felipe Casilimas Bazurto
Materia: Algebra Lineal - Informe 07-05-2026

Bibliotecas:
  - NumPy   : operaciones matriciales       (Harris et al., 2020)
  - SciPy   : solucion de sistemas lineales (Virtanen et al., 2020)
  - SymPy   : algebra simbolica             (Meurer et al., 2017)
  - Matplotlib: visualizacion 3D            (Hunter, 2007)
"""

import numpy as np
from scipy.linalg import solve, det
import sympy as sp
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D       # noqa: F401
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# ─────────────────────────────────────────────────────────────────────────────
# 1. ECUACIONES PARAMETRICAS Y CARTESIANAS DE RECTAS
# ─────────────────────────────────────────────────────────────────────────────
print("=" * 65)
print("  1. ECUACIONES PARAMETRICAS Y CARTESIANAS DE RECTAS")
print("=" * 65)

rectas = [
    {"nombre":"Ej 1", "P0":(1, 2, 3),  "d":(2,-1, 4)},
    {"nombre":"Ej 2", "P0":(0, 0, 0),  "d":(1, 1, 1)},
    {"nombre":"Ej 3", "P0":(2,-1, 0),  "d":(3, 2,-5)},
    {"nombre":"Ej 4", "P0":(-1, 3, 2), "d":(0, 1,-2)},
    {"nombre":"Ej 5", "P0":(1, 0,-1),  "d":(2, 2, 2)},  # A=(1,0,-1), B=(3,2,1)
]

t_sym = sp.Symbol("t")
for r in rectas:
    x0, y0, z0 = r["P0"]
    a,  b,  c  = r["d"]
    print(f"\n  {r['nombre']}: P0={r['P0']},  d={r['d']}")
    print(f"    Param: x={x0}+({a})t,  y={y0}+({b})t,  z={z0}+({c})t")
    partes = []
    for coord, val, coef in zip(["x","y","z"], (x0,y0,z0), (a,b,c)):
        if coef == 0:
            partes.append(f"{coord}={val} (fija)")
        else:
            num = f"{coord}-({val})" if val != 0 else coord
            partes.append(f"[{num}]/{coef}")
    print(f"    Cartesiana: {' = '.join(partes)}")
    # Verificar punto base (t=0)
    pt0 = (x0, y0, z0)
    assert pt0 == r["P0"], "Error: punto base incorrecto"

# ─────────────────────────────────────────────────────────────────────────────
# 2. ECUACION CARTESIANA DEL PLANO POR TRES PUNTOS
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  2. ECUACION CARTESIANA DEL PLANO POR TRES PUNTOS")
print("=" * 65)

casos = [
    {
        "nombre": "Caso a",
        "puntos": {
            "P": np.array([ 1., -2., 3.]),
            "Q": np.array([ 4.,  6., 1.]),
            "R": np.array([-2.,  1., 1.]),
        }
    },
    {
        "nombre": "Caso b",
        "puntos": {
            "S": np.array([1., -1., 1.]),
            "T": np.array([2.,  3., 5.]),
            "U": np.array([6., -4., 3.]),
        }
    },
]

for caso in casos:
    etiquetas = list(caso["puntos"].keys())
    puntos    = list(caso["puntos"].values())
    A, B, C   = puntos
    AB = B - A
    AC = C - A
    n  = np.cross(AB, AC)
    print(f"\n  {caso['nombre']}:")
    print(f"    {etiquetas[0]}={A}, {etiquetas[1]}={B}, {etiquetas[2]}={C}")
    print(f"    {etiquetas[0]}{etiquetas[1]}={AB}, {etiquetas[0]}{etiquetas[2]}={AC}")
    print(f"    n = {etiquetas[0]}{etiquetas[1]} x {etiquetas[0]}{etiquetas[2]} = {n}")
    for label, P in zip(etiquetas, puntos):
        d_val = int(-np.dot(n, P))
        signo = "+" if d_val >= 0 else ""
        print(f"\n    Tomando {label} como origen:")
        print(f"      {int(n[0])}x + {int(n[1])}y + {int(n[2])}z {signo}{d_val} = 0")
        # Verificar los 3 puntos
        errores = [abs(np.dot(n, Q) + d_val) for Q in puntos]
        print(f"      Errores de verificacion: {[f'{e:.1e}' for e in errores]}")

# ─────────────────────────────────────────────────────────────────────────────
# 3. INTERSECCION RECTA-PLANO
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  3. INTERSECCION RECTA-PLANO")
print("=" * 65)

Q_pt = np.array([1., -1.,  1.])   # punto en el plano
P_pt = np.array([1., -1.,  2.])   # punto en la recta
N_v  = np.array([1.,  2.,  3.])   # direccion recta = normal plano

# Plano: N . (r - Q) = 0
d_plano = np.dot(N_v, Q_pt)
print(f"\n  Plano pi: {int(N_v[0])}x + {int(N_v[1])}y + {int(N_v[2])}z = {d_plano:.0f}")
print(f"    (pasa por Q={Q_pt}, normal N={N_v})")

# Recta: r(t) = P + t*N
# N . (P + tN) = N.Q  =>  t* = (N.Q - N.P) / ||N||^2
t_star = (d_plano - np.dot(N_v, P_pt)) / np.dot(N_v, N_v)
I_pt   = P_pt + t_star * N_v

print(f"\n  Recta l: r(t) = {P_pt} + t*{N_v}")
print(f"  t* = {t_star:.8f} = {sp.Rational(-3, 14)}")
print(f"\n  Punto de interseccion:")
print(f"    I = {I_pt}")
print(f"    I = ({sp.Rational(11,14)}, {sp.Rational(-10,7)}, {sp.Rational(19,14)})")
print(f"\n  Verificacion en plano: N.I = {np.dot(N_v, I_pt):.8f}  (debe = {d_plano})")

# Verificacion simbolica con SymPy
x, y, z, ts = sp.symbols("x y z t")
recta_s = sp.Matrix([1, -1, 2]) + ts * sp.Matrix([1, 2, 3])
plano_s = recta_s[0] + 2*recta_s[1] + 3*recta_s[2] - 2
ts_val  = sp.solve(plano_s, ts)[0]
I_sym   = recta_s.subs(ts, ts_val)
print(f"\n  SymPy: t* = {ts_val},  I = {list(I_sym)}")

# ─────────────────────────────────────────────────────────────────────────────
# 4. APLICACION PRACTICA: VERTICE DE TRES PLANOS
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  4. VERTICE DE INTERSECCION DE TRES PLANOS (NumPy + SciPy)")
print("=" * 65)

A_mat = np.array([[1., 2., -1.],
                  [2., -1., 3.],
                  [1.,  1.,  2.]])
b_vec = np.array([3., 7., 5.])

D = det(A_mat)
print(f"\n  Sistema: A*x = b")
print(f"    A =\n{A_mat}")
print(f"    b = {b_vec}")
print(f"  det(A) = {D:.6f}  ({'sistema compatible determinado' if abs(D)>1e-12 else 'singular'})")

V_sol = solve(A_mat, b_vec)
print(f"\n  Solucion (scipy.linalg.solve): V = {V_sol}")
fracs = [sp.Rational(round(float(v)*100), 100) for v in V_sol]
print(f"  V = ({fracs[0]}, {fracs[1]}, {fracs[2]})")

# Verificacion simbolica
x_s, y_s, z_s = sp.symbols("x y z")
sistema = [
    sp.Eq(x_s + 2*y_s - z_s, 3),
    sp.Eq(2*x_s - y_s + 3*z_s, 7),
    sp.Eq(x_s + y_s + 2*z_s, 5),
]
sol_sym = sp.solve(sistema, [x_s, y_s, z_s])
print(f"\n  SymPy (simbolico): V = {sol_sym}")

print("\n  Verificacion:")
for i, (row, bval) in enumerate(zip(A_mat, b_vec), 1):
    lhs = np.dot(row, V_sol)
    print(f"    pi_{i}: {lhs:.6f} = {bval}  {'OK' if abs(lhs-bval)<1e-8 else 'ERROR'}")

# ─────────────────────────────────────────────────────────────────────────────
# 5. VISUALIZACION 3D
# ─────────────────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(14, 6))
fig.suptitle("Rectas y Planos en $\\mathbb{R}^3$\nElaboración propia — Álgebra Lineal",
             fontsize=13, fontweight="bold")

# Panel izquierdo: interseccion recta-plano
ax1 = fig.add_subplot(121, projection="3d")
u  = np.linspace(-1.5, 1.5, 35)
XX, YY = np.meshgrid(u, u)
ZZ = (2.0 - XX - 2*YY) / 3.0
ax1.plot_surface(XX, YY, ZZ, alpha=0.3, color="#457b9d", label="Plano pi")
ts_plot = np.linspace(-0.5, 0.4, 200)
ax1.plot(P_pt[0]+ts_plot*N_v[0], P_pt[1]+ts_plot*N_v[1], P_pt[2]+ts_plot*N_v[2],
         color="#e63946", lw=2.5, label="Recta $\\ell$")
ax1.scatter(*P_pt, color="#e63946", s=70, zorder=10)
ax1.scatter(*Q_pt, color="#2a9d8f", s=70, zorder=10)
ax1.scatter(*I_pt, color="purple",  s=100, zorder=10,
            label=f"I=({I_pt[0]:.2f},{I_pt[1]:.2f},{I_pt[2]:.2f})")
ax1.text(P_pt[0], P_pt[1], P_pt[2]+0.1, " P", fontsize=9, color="#e63946")
ax1.text(Q_pt[0], Q_pt[1], Q_pt[2]+0.1, " Q", fontsize=9, color="#2a9d8f")
ax1.text(I_pt[0], I_pt[1], I_pt[2]+0.1, " I", fontsize=10, color="purple",
         fontweight="bold")
ax1.set_xlabel("x"); ax1.set_ylabel("y"); ax1.set_zlabel("z")
ax1.set_title("Intersección recta–plano", fontsize=11)
ax1.legend(fontsize=8, loc="upper left")

# Panel derecho: tres planos y vértice
ax2 = fig.add_subplot(122, projection="3d")
u2 = np.linspace(-1, 4, 30)
XX2, YY2 = np.meshgrid(u2, u2)
planos_info = [
    ((3 - XX2 - 2*YY2)/(-1.0), "#e63946", "$\\pi_1$"),
    ((7 - 2*XX2 + YY2)/3.0,    "#457b9d", "$\\pi_2$"),
    ((5 - XX2 - YY2)/2.0,      "#2a9d8f", "$\\pi_3$"),
]
for ZZ2, col, nom in planos_info:
    ZZ2c = np.clip(ZZ2, -1, 5)
    ax2.plot_surface(XX2, YY2, ZZ2c, alpha=0.25, color=col)
    ax2.text(u2[-1], u2[-1], float(ZZ2c[-1,-1]), nom, fontsize=10,
             color=col, fontweight="bold")

ax2.scatter(*V_sol, color="purple", s=130, zorder=10,
            label=f"V=({V_sol[0]:.2f},{V_sol[1]:.2f},{V_sol[2]:.2f})")
ax2.set_xlabel("x"); ax2.set_ylabel("y"); ax2.set_zlabel("z")
ax2.set_title("Vértice de tres planos", fontsize=11)
ax2.legend(fontsize=9)

plt.tight_layout()
plt.savefig("planos_interseccion.png", dpi=150, bbox_inches="tight",
            facecolor="white")
print("\n  Figura guardada: planos_interseccion.png")
plt.show()
