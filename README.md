# Repositorio — Álgebra Lineal

**Autor:** Andrés Felipe Casilimas Bazurto  
**Materia:** Álgebra Lineal · Facultad de Ingeniería  

---

## Estructura del Repositorio

```
repo_algebra_lineal/
│
├── README.md                          ← Este archivo
│
├── Informe_06-05-2026_Vectores/       ← Informe 1 (trabajo grupal)
│   ├── vectores_informe.tex           · Documento LaTeX fuente
│   ├── referencias.bib                · Bibliografía BibTeX (APA)
│   ├── vectores_aplicacion.py         · Código Python (NumPy · SciPy · Matplotlib)
│   └── fuerzas_vectores.png           · Figura generada por Python
│
└── Informe_07-05-2026_Planos_Rectas/  ← Informe 2 (trabajo individual)
    ├── planos_informe.tex             · Documento LaTeX fuente
    ├── referencias.bib                · Bibliografía BibTeX (APA)
    ├── planos_aplicacion.py           · Código Python (NumPy · SciPy · SymPy · Matplotlib)
    └── planos_interseccion.png        · Figura 3D generada por Python
```

---

## Informe 1 — 06-05-2026: Operaciones con Vectores

**Tipo:** Grupal  
**Integrantes:** Andrés F. Casilimas · Kevin A. Forero · Alejandro Escobar  
**Archivo PDF:** `Informe_06-05-2026_Vectores/vectores_informe.pdf`

### Contenido

| Sección | Descripción |
|---------|-------------|
| Marco teórico | Paralelismo, perpendicularidad, módulo, ángulo |
| Ejercicios 1–3 | Vectores paralelos en ℝ² y ℝ³ |
| Ejercicios 4–6 | Vectores perpendiculares con producto punto |
| Ejercicios 7–9 | Módulo (norma euclidiana) |
| Ejercicios 10–12 | Ángulo entre vectores (45°, 90°, obtuso) |
| Aplicación práctica | Equilibrio estático de fuerzas con NumPy/SciPy/Matplotlib |

### Ejecutar el código

```bash
cd Informe_06-05-2026_Vectores/
python vectores_aplicacion.py
```

**Salida esperada:** resultados numéricos en consola + imagen `fuerzas_vectores.png`

### Compilar el informe LaTeX

```bash
cd Informe_06-05-2026_Vectores/
lualatex vectores_informe.tex
bibtex vectores_informe
lualatex vectores_informe.tex
lualatex vectores_informe.tex
```

---

## Informe 2 — 07-05-2026: Rectas y Planos en el Espacio

**Tipo:** Individual  
**Autor:** Andrés Felipe Casilimas Bazurto  
**Archivo PDF:** `Informe_07-05-2026_Planos_Rectas/planos_informe.pdf`

### Contenido

| Sección | Descripción |
|---------|-------------|
| Marco teórico | Ecuación paramétrica, cartesiana del plano, intersección recta-plano |
| Ejercicios 1–5 | Ecuación paramétrica → ecuación cartesiana (simétrica) |
| Sección 4a | Plano por P=(1,-2,3), Q=(4,6,1), R=(-2,1,1) — 3 orígenes |
| Sección 4b | Plano por S=(1,-1,1), T=(2,3,5), U=(6,-4,3) — 3 orígenes |
| Sección 5 | Intersección de recta (por P, dirección N) con plano (por Q, ⊥ N) |
| Aplicación práctica | Vértice de tres planos — geometría estructural (NumPy·SciPy·SymPy·Matplotlib) |

### Resultados clave

```
Plano a): -10x + 12y + 33z - 65 = 0   (verificado con P, Q, R)
Plano b):  20x + 18y - 23z + 21 = 0   (verificado con S, T, U)

Intersección recta-plano:
  t* = -3/14
  I  = (11/14, -10/7, 19/14)

Vértice de tres planos:
  V = (5/2, 7/10, 9/10) = (2.5, 0.7, 0.9)
```

### Ejecutar el código

```bash
cd Informe_07-05-2026_Planos_Rectas/
python planos_aplicacion.py
```

**Salida esperada:** resultados detallados en consola + imagen `planos_interseccion.png`

### Compilar el informe LaTeX

```bash
cd Informe_07-05-2026_Planos_Rectas/
lualatex planos_informe.tex
bibtex planos_informe
lualatex planos_informe.tex
lualatex planos_informe.tex
```

---

## Dependencias Python

```bash
pip install numpy scipy sympy matplotlib
```

| Biblioteca | Versión mínima | Uso |
|------------|---------------|-----|
| NumPy | 1.24 | Operaciones vectoriales y matriciales |
| SciPy | 1.10 | `scipy.linalg.solve`, `scipy.linalg.norm` |
| SymPy | 1.11 | Álgebra simbólica, fracciones exactas |
| Matplotlib | 3.7 | Visualización 2D y 3D |

---

## Referencias Bibliográficas (APA 7.ª ed.)

Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, *585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, *9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

Lay, D. C., Lay, S. R., & McDonald, J. J. (2016). *Linear algebra and its applications* (5.ª ed.). Pearson.

Meurer, A., Smith, C. P., Paprocki, M., et al. (2017). SymPy: symbolic mathematics in Python. *PeerJ Computer Science*, *3*, e103. https://doi.org/10.7717/peerj-cs.103

Serway, R. A., & Jewett, J. W. (2018). *Physics for scientists and engineers* (10.ª ed.). Cengage Learning.

Stewart, J. (2016). *Calculus: Early transcendentals* (8.ª ed.). Cengage Learning.

Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, *17*, 261–272. https://doi.org/10.1038/s41592-019-0686-2
