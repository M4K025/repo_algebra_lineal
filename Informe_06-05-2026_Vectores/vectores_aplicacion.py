"""
vectores_aplicacion.py
======================
Aplicacion practica: Equilibrio estatico de fuerzas usando vectores.
Autor: Andres Felipe Casilimas Bazurto
Materia: Algebra Lineal - Universidad

Bibliotecas usadas:
  - NumPy  : operaciones vectoriales (Harris et al., 2020)
  - SciPy  : norma euclidiana         (Virtanen et al., 2020)
  - Matplotlib: visualizacion         (Hunter, 2007)
"""

import numpy as np
from scipy.linalg import norm
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ─────────────────────────────────────────────────────────────────────────────
# 1. VECTORES PARALELOS
# ─────────────────────────────────────────────────────────────────────────────
print("=" * 60)
print("  1. VECTORES PARALELOS")
print("=" * 60)

pares_paralelos = [
    (np.array([2.0, 4.0]),        np.array([1.0, 2.0]),        "R2"),
    (np.array([3.0, -6.0, 9.0]),  np.array([-1.0, 2.0, -3.0]), "R3"),
    (np.array([5.0, 10.0, -15.0]),np.array([1.0, 2.0, -3.0]),  "R3"),
]

for i, (u, v, espacio) in enumerate(pares_paralelos, 1):
    if u.size == 2:
        cruz = u[0]*v[1] - u[1]*v[0]
        paralelo = np.isclose(cruz, 0)
        print(f"\nEjercicio {i} ({espacio}): u={u}, v={v}")
        print(f"  Producto vectorial (escalar 2D): {cruz:.4f}")
    else:
        cruz = np.cross(u, v)
        paralelo = np.allclose(cruz, np.zeros(3))
        print(f"\nEjercicio {i} ({espacio}): u={u}, v={v}")
        print(f"  Producto vectorial: {cruz}")
    # Factor de escala
    ratios = u / v
    k = ratios[0]
    print(f"  Factor de escala k = {k:.4f}  (constante: {np.allclose(ratios, k)})")
    print(f"  >>> Son PARALELOS: {paralelo}")

# ─────────────────────────────────────────────────────────────────────────────
# 2. VECTORES PERPENDICULARES
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  2. VECTORES PERPENDICULARES")
print("=" * 60)

pares_perp = [
    (np.array([3.0,  4.0]),         np.array([-4.0, 3.0]),         "R2"),
    (np.array([1.0,  0.0, 0.0]),    np.array([0.0, 1.0, 0.0]),     "R3"),
    (np.array([2.0,  3.0, -1.0]),   np.array([1.0, -1.0, -1.0]),   "R3"),
]

for i, (u, v, espacio) in enumerate(pares_perp, 1):
    dp = np.dot(u, v)
    print(f"\nEjercicio {i} ({espacio}): u={u}, v={v}")
    print(f"  Producto punto: {dp:.6f}")
    print(f"  >>> Son PERPENDICULARES: {np.isclose(dp, 0)}")

# ─────────────────────────────────────────────────────────────────────────────
# 3. MODULO DE VECTORES
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  3. MODULO DE VECTORES (norma euclidiana)")
print("=" * 60)

vectores_mod = [
    (np.array([3.0, 4.0]),         "R2"),
    (np.array([1.0, 2.0, 2.0]),    "R3"),
    (np.array([2.0, -3.0, 6.0]),   "R3"),
]

for i, (v, espacio) in enumerate(vectores_mod, 1):
    modulo = norm(v)          # scipy.linalg.norm
    modulo_np = np.linalg.norm(v)   # numpy.linalg.norm (verificacion)
    v_unitario = v / modulo
    print(f"\nEjercicio {i} ({espacio}): v={v}")
    print(f"  ||v|| (scipy) = {modulo:.6f}")
    print(f"  ||v|| (numpy) = {modulo_np:.6f}  (verificacion)")
    print(f"  Vector unitario: {v_unitario.round(6)}")

# ─────────────────────────────────────────────────────────────────────────────
# 4. ANGULO ENTRE VECTORES
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  4. ANGULO ENTRE VECTORES")
print("=" * 60)

pares_ang = [
    (np.array([1.0, 0.0]),       np.array([0.0, 1.0]),       "R2"),
    (np.array([1.0, 1.0]),       np.array([1.0, 0.0]),       "R2"),
    (np.array([1.0, 2.0, 2.0]),  np.array([4.0, 0.0, -3.0]), "R3"),
]

for i, (u, v, espacio) in enumerate(pares_ang, 1):
    cos_theta = np.dot(u, v) / (norm(u) * norm(v))
    cos_theta = np.clip(cos_theta, -1.0, 1.0)
    theta_rad = np.arccos(cos_theta)
    theta_deg = np.degrees(theta_rad)
    print(f"\nEjercicio {i} ({espacio}): u={u}, v={v}")
    print(f"  u . v = {np.dot(u, v):.4f}")
    print(f"  ||u|| = {norm(u):.4f},  ||v|| = {norm(v):.4f}")
    print(f"  cos(theta) = {cos_theta:.6f}")
    print(f"  >>> Angulo = {theta_deg:.4f} grados")

# ─────────────────────────────────────────────────────────────────────────────
# 5. APLICACION: EQUILIBRIO ESTATICO
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  5. APLICACION PRACTICA: EQUILIBRIO ESTATICO")
print("=" * 60)

F1 = np.array([ 40.0,  30.0])   # N
F2 = np.array([-25.0,  50.0])   # N
F3 = np.array([-15.0, -80.0])   # N

fuerzas = [F1, F2, F3]
nombres = ["F1", "F2", "F3"]
colores = ["#e63946", "#457b9d", "#2a9d8f"]

R = np.sum(fuerzas, axis=0)
modulo_R = norm(R)
angulo_R = np.degrees(np.arctan2(R[1], R[0]))
F_eq = -R

print(f"\n  F1 = {F1} N  |F1| = {norm(F1):.2f} N")
print(f"  F2 = {F2} N  |F2| = {norm(F2):.2f} N")
print(f"  F3 = {F3} N  |F3| = {norm(F3):.2f} N")
print(f"\n  Resultante R = F1 + F2 + F3 = {R} N")
print(f"  ||R|| = {modulo_R:.4f} N")
if not np.isclose(modulo_R, 0):
    print(f"  Angulo de R = {angulo_R:.2f} grados")
print(f"  Fuerza de equilibrio F_eq = {F_eq} N")
print(f"\n  Sistema en equilibrio estatico: {np.allclose(R, np.zeros(2))}")

# Angulo entre F1 y F2
cos_12 = np.dot(F1, F2) / (norm(F1) * norm(F2))
ang_12 = np.degrees(np.arccos(np.clip(cos_12, -1, 1)))
print(f"\n  Angulo entre F1 y F2: {ang_12:.2f} grados")
print(f"  F1 . F2 = {np.dot(F1, F2):.2f}")

# ─────────────────────────────────────────────────────────────────────────────
# 6. VISUALIZACION
# ─────────────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Vectores y Equilibrio Estático de Fuerzas\n"
             "Elaboración propia — Algebra Lineal",
             fontsize=13, fontweight="bold")

# ── Panel izquierdo: Fuerzas desde el origen ─────────────────────────────────
ax1 = axes[0]
origen = np.zeros(2)
for f, nombre, color in zip(fuerzas, nombres, colores):
    ax1.annotate("", xy=f, xytext=origen,
                 arrowprops=dict(arrowstyle="-|>",
                                 color=color, lw=2.5,
                                 mutation_scale=18))
    offset = np.array([1.5, 1.5]) * np.sign(f + 0.001)
    ax1.text(f[0] + offset[0], f[1] + offset[1],
             f"{nombre} = ({int(f[0])}, {int(f[1])}) N",
             color=color, fontsize=9.5, fontweight="bold")

ax1.axhline(0, color="gray", lw=0.7, linestyle="--")
ax1.axvline(0, color="gray", lw=0.7, linestyle="--")
ax1.set_xlim(-50, 65); ax1.set_ylim(-95, 65)
ax1.set_xlabel("$F_x$ (N)", fontsize=11)
ax1.set_ylabel("$F_y$ (N)", fontsize=11)
ax1.set_title("Fuerzas sobre el nodo", fontsize=11)
ax1.grid(True, alpha=0.3)
ax1.set_aspect("equal")
ax1.set_facecolor("#f8f9fa")

# ── Panel derecho: Polígono de fuerzas (cabeza-cola) ─────────────────────────
ax2 = axes[1]
punto = np.zeros(2)
acumulado = []
for f, nombre, color in zip(fuerzas, nombres, colores):
    ax2.annotate("", xy=punto + f, xytext=punto,
                 arrowprops=dict(arrowstyle="-|>",
                                 color=color, lw=2.5,
                                 mutation_scale=18))
    mid = punto + f * 0.5
    ax2.text(mid[0] + 1, mid[1] + 1, nombre,
             color=color, fontsize=10, fontweight="bold")
    punto = punto + f
    acumulado.append(punto.copy())

# Resultante (cierra en origen => R=0)
ax2.plot(0, 0, "o", color="purple", markersize=12, zorder=5)
ax2.text(1.5, 1.5, "R = 0 N\n(Equilibrio)", color="purple",
         fontsize=10, fontweight="bold")

ax2.axhline(0, color="gray", lw=0.7, linestyle="--")
ax2.axvline(0, color="gray", lw=0.7, linestyle="--")
ax2.set_xlim(-30, 55); ax2.set_ylim(-5, 60)
ax2.set_xlabel("$F_x$ (N)", fontsize=11)
ax2.set_ylabel("$F_y$ (N)", fontsize=11)
ax2.set_title("Polígono de fuerzas (método cabeza-cola)", fontsize=11)
ax2.grid(True, alpha=0.3)
ax2.set_aspect("equal")
ax2.set_facecolor("#f8f9fa")

# Leyenda
parches = [mpatches.Patch(color=c, label=n)
           for c, n in zip(colores, nombres)]
fig.legend(handles=parches, loc="lower center",
           ncol=3, fontsize=10, framealpha=0.9)

plt.tight_layout(rect=[0, 0.06, 1, 1])
plt.savefig("fuerzas_vectores.png", dpi=150, bbox_inches="tight",
            facecolor="white")
print("\n  Figura guardada como 'fuerzas_vectores.png'")
plt.show()
