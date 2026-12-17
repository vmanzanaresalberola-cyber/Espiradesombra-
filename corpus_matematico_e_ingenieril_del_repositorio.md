# Corpus Formal, Teórico y Metodológico del Proyecto 33x1
**Autoría y Marco Teórico:** Espiradesombra / Corriente de Investigación Independiente (*Repositorio `victormanalb-sudo`*)  
**Fecha de Actualización:** Diciembre de 2026  
**Clasificación:** Documento Técnico Académico de Acceso Abierto y Falsabilidad Estricta

---

## Resumen Ejecutivo
Este documento recopila y organiza propuestas matemáticas, criptográficas y físicas del repositorio de investigación independiente. Incluye la **Teoría de Cribas Racionales (CRIVA)**, cotas de crecimiento para estructuras de **Sophie Germain**, lemas de cuadrados dobles para factorización, una propuesta de alineación modular de los **Números de Fermat**, modelos de **Inercia Sintética y Acoplamiento de Kuramoto (ZypyZape)**, y un argumento propuesto sobre la conjetura de Goldbach. La contradicción alegada en el argumento de Goldbach no se obtiene cuando el indicador de primalidad es cero; además, la regla de poda del discriminante tiene un contraejemplo en $N=105$. Estas observaciones impiden tratar esas partes como demostraciones tal como están redactadas.

---

## 1. Fundamentos de Cribas y Teoría de Números Modular (CRIVA)

El sistema de Criba Racional Iterativa (*CRIVA*) formaliza el comportamiento de los operadores modulares de supervivencia sin recurrir a heurísticas probabilísticas imprecisas.

### 1.1 Proposición de Conmutatividad y Densidad Exacta
* **Definición del Operador de Supervivencia:**
  Dado un conjunto de enteros $S$ y un primo $p$, el operador de supervivencia del cribado se define como:
  $$R_p(S) = \{ n \in S : p \nmid n \}$$

* **Teorema CRIVA-1 (Conmutatividad de Operadores):**
  La composición de operadores de supervivencia para dos primos distintos $p_i$ y $p_j$ es estrictamente conmutativa:
  $$R_{p_i} \circ R_{p_j}(S) = R_{p_j} \circ R_{p_i}(S)$$

* **Teorema CRIVA-2 (Densidad Residual Exacta):**
  Sea el módulo acumulado $M_k = \prod_{i=1}^{k} p_i$. Al aplicar la sucesión de operadores de supervivencia sobre el conjunto inicial de enteros, la densidad residual exacta del conjunto cribado $S_k$ viene dada exactamente por la función totiente de Euler normalizada:
  $$\frac{\varphi(M_k)}{M_k} = \prod_{i=1}^{k} \left( 1 - \frac{1}{p_i} \right)$$

### 1.2 Teoremas de Conteo y Criterio de Parada
* **Teorema CRIVA-3 (Fórmula de Conteo Exacto en $[1, N]$):**
  Dado el período modular $P_k = \prod_{i=1}^{k} p_i$ y un número entero $N$ expresado como $N = m \cdot P_k + r$ (con $0 \le r < P_k$), el cardinal exacto de elementos supervivientes $S_k(N)$ en el intervalo está acotado algebraicamente por:
  $$S_k(N) = m \cdot \varphi(P_k) + \#\{ a \le r : \gcd(a, P_k) = 1 \}$$

* **Teorema CRIVA-4 (Criterio de Parada Riguroso):**
  Para garantizar la identificación completa de números primos sin falsos negativos dentro del rango de análisis $[1, N]$, el límite superior de la secuencia de cribado de primos $p_k$ está determinado estrictamente por la raíz cuadrada del límite:
  $$p_k \le \lfloor \sqrt{N} \rfloor$$

---

## 2. Cotas de Crecimiento y Estructura de Sophie Germain

En el estudio de las estructuras modulares de Sophie Germain ($p$ y $2p+1$), las aproximaciones clásicas asumen densidades homogéneas. El corpus introduce cotas correctoras y de desviación asintótica.

### 2.1 Definición de Clases Modulares
Definimos los universos de análisis para residuos en $6k \pm 1$:
* $L_1 = \{ a \in \mathbb{N} : a \equiv 5 \pmod 6 \}_-$
* $L_3 = \{ a \in L_1 : a = (6k - 1)(6h + 1) \}$ (Compuestos bajos)
* $L_4 = \{ a \in L_1 : 2a + 1 = (6j - 1)(6g + 1) \}$ (Compuestos altos en $2p+1$)

### 2.2 Teorema de Corrección y Cotas de Crecimiento ($ç, s, \tilde{n}, z$)
* **Análisis de la Contradicción Estructural:**
  La aparente divergencia entre el crecimiento teórico de los compuestos cruzados y los primos genuinos de Sophie Germain ($L_{SG}$) se rige por la ecuación de balance correctora de densidades:
  $$(A - ç)|L_1| = (B - s)\left( |L_3 \cup L_4| - (C - \tilde{n})|L_3 \cap L_4| \right) + (C - z)|L_{SG}|$$
  Donde los parámetros $ç, s, \tilde{n}, z$ actúan rigurosamente como **cotas de crecimiento y coeficientes de fricción asintótica**, midiendo la desviación real frente al modelo estocástico ideal debido al desfase modular.

---

## 3. Lemas de Cuadrados Dobles y Factorización Determinista

### 3.1 Representación de compuestos impares y discriminante
* **Enunciado acotado:**
  Todo entero impar compuesto $N \ge 9$ puede escribirse como $N=(2v+3)(2b+3)$ con $v,b \ge 0$. Definiendo $S=v+b$, se obtiene:
  $$\Delta(S)=S^2+6S-(N-9)=(S+3)^2-N=(v-b)^2=k^2$$
  Así, cada descomposición con factores impares mayores o iguales a 3 produce un discriminante cuadrado. La frase “todo entero impar positivo” sería demasiado amplia: los impares positivos menores que 9 no admiten esa factorización.

* **Criterio de salto propuesto en el corpus:**
  Al incrementar $S$ en pasos de 2, el discriminante crece según:
  $$\Delta(S+2)-\Delta(S)=4S+16$$
  El texto propone que si ese salto supera la distancia al siguiente cuadrado ($4S+16>2\sqrt{\Delta(S)}+1$), ningún valor posterior de $S$ puede generar un cuadrado perfecto.

* **Contraejemplo al descarte de valores posteriores:**
  Para $N=105$, se tiene $\Delta(10)=64=8^2$ y $\Delta(12)=120$, con salto $56>2\sqrt{64}+1=17$. Sin embargo, $\Delta(16)=256=16^2$ también es cuadrado. Los dos valores cuadrados corresponden a factorizaciones válidas: $105=5\cdot21$ ($S=10$) y $105=3\cdot35$ ($S=16$). Por ello, superar el espacio hasta el siguiente cuadrado en un paso no permite descartar todas las soluciones para valores posteriores de $S$; la regla de poda y la conclusión de búsqueda $O(1)$ por bloque no quedan justificadas por ese criterio.

---

## 4. Teorema de Alineación Modular de los Números de Fermat ($F_n$)

* **Definición y Teorema:**
  Sea la secuencia de números de Fermat $F_n = 2^{2^n} + 1$ y el producto acumulado de factores $B_n = 2 \cdot \prod_{k=0}^{n} F_k$. 
  *Existe un único residuo característico $r_n$ tal que para todo $m \ge n+1$, los términos satisfacen la congruencia de alineación universal:*
  $$F_m \equiv r_n \pmod{B_n}$$
  *sujeto a las condiciones de paridad y divisibilidad $r_n \equiv 1 \pmod 2$ y $r_n \equiv 2 \pmod{F_k}$ para todo $0 \le k \le n$, demostrando que la progresión no diverge caóticamente, sino que exhibe un espejo cíclico predecible.*

---

## 5. Argumento propuesto para la Conjetura de Goldbach (no demostrado)

El texto clasifica parejas de sumandos que suman $2n$ en categorías de pares compuestos o primos:
* $cc$: Compuesto + Compuesto
* $cp$: Compuesto + Primo
* $pc$: Primo + Compuesto
* $pp$: Primo + Primo (Pareja de Goldbach)

### 5.1 Ecuaciones de Balance Escritas en el Corpus
$$\text{(1)} \quad 2cc + cp + pc = 2n - \pi(2n)$$
$$\text{(2)} \quad 2pp + cp + pc = \pi(2n) + \mathbb{I}_{n \text{ primo}}$$
$$\text{(3)} \quad cc + cp + pc + pp = n$$

### 5.2 Reducción al Absurdo Propuesta
Se supone que no existen descomposiciones de Goldbach para un número par $2n$, es decir, $pp=0$. Sustituyendo esa condición en la ecuación (2) y después en (1), el corpus obtiene:
$$cc + \pi(2n) = n - \frac{1}{2}\mathbb{I}$$

### 5.3 Revisión de la conclusión
El lado izquierdo de esa igualdad se considera entero. Sin embargo, el argumento solo obtiene una parte fraccionaria cuando $\mathbb{I}=1$ (cuando $n$ es primo). Si $\mathbb{I}=0$, el lado derecho es simplemente $n$, también entero; la contradicción alegada desaparece.

Por tanto, las ecuaciones escritas no prueban $pp \ge 1$ para todo $n$. El resultado debe tratarse como argumento propuesto, no como demostración de Goldbach. Además, las identidades de conteo requieren una justificación para el universo de sumandos y la convención de pares utilizados.

---

## 6. Principios Físicos de Inercia y Energía (*ZypyZape, Quijote y Kilómetro*)

### 6.1 Teorema de Ganancia Síncrona por Acoplamiento de Kuramoto (*ZypyZape*)
Modelando un parque de $N$ aerogeneradores como osciladores acoplados con control de par activo de inercia $u_i(t)$:
$$\frac{d\theta_i}{dt} = \omega_i + \frac{K}{N} \sum_{j=1}^{N} \sin(\theta_j - \theta_i) + u_i(t)$$
*Si la constante de acoplamiento efectivo $K$ supera el umbral crítico de dispersión de frecuencias, la respuesta inercial global pasa de un régimen desacoplado proporcional a $\sqrt{N}$ a un comportamiento síncrono colectivo estrictamente lineal:*
$$G_{\text{total}} \propto N$$
emulando con precisión matemática la inercia rotacional de una gran máquina síncrona tradicional.

### 6.2 Lema del Rendimiento Acotado y Transducción Hidrostática (*Kilómetro*)
El trabajo útil extraído por ciclo en el sistema submarino de masa variable cumple la cota estricta:
$$W_{\text{neto}} = \oint \left( \rho g V(z) - \mu(v) v^2 \right) dz - W_{\text{actuador}}$$
demostrando que el sistema opera como un transductor y amortiguador cíclico de alta eficiencia energética asistido, sin violar los principios de conservación termodinámica.

---

## 7. Implementaciones interactivas y alcance de las comprobaciones

- [`laboratorio.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/laboratorio.html) explora factorización, Collatz, parejas de Goldbach para entradas concretas, cálculo de raíces y un balance energético configurable. Son cálculos para casos finitos, no una prueba universal.
- [`laboratorio_59_precomputacion_mod_p.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/laboratorio_59_precomputacion_mod_p.html) compara potencias y residuos en primos elegidos; la tabla de potencias precalculada no se utiliza en el recorrido que vuelve a calcular `g^a mod p`.
- [`busqueda_primorial_productos.py`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/busqueda_primorial_productos.py) prueba productos de cocientes de primoriales. Su variable `a_log` no representa en general `log(C-b)`, y la reutilización de `prev_C_log` es una heurística del script.
- El catálogo ampliado de implementaciones y sus límites está en [`codigos_sin_nombre_descriptivo.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/codigos_sin_nombre_descriptivo.md).

La presencia de un cálculo, una gráfica o una salida reproducible no valida por sí sola las afirmaciones generales del corpus. Las proposiciones matemáticas necesitan demostraciones completas y revisión independiente; los modelos físicos requieren validación contra mediciones y supuestos documentados.

---
*Fin del documento.*
