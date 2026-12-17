# Códigos con nombres genéricos, abreviados o poco descriptivos

Inventario selectivo de los tres repositorios. Incluye nombres como `app.py`, `index.html`, archivos identificados solo por su exportación y scripts cuyo nombre no explica el método. Se describe el propósito según el código leído; no se asume que sean productos terminados.

## `vmanzanaresalberola-cyber/Espiradesombra-`

### [`index.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/index.html)

**Qué contiene:** calculadora web doméstica de energía solar. Permite registrar aparatos y sus consumos, ajustar horas solares pico, eficiencias y autonomía, y estimar paneles, batería e inversor. Incluye exportación JSON e impresión.

**Límite:** es una estimación inicial, no un proyecto de instalación; no modela perfiles horarios, simultaneidad, picos de arranque, sombras ni variación estacional. El propio README lo advierte.

### [`abc_reves_v2.py`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/abc_reves_v2.py)

**Qué contiene:** búsqueda experimental de triples `a + b = c` con productos de primoriales y cálculo de la calidad `q = log(c) / log(rad(abc))`, guardando resultados en CSV.

**Observación:** el nombre abrevia “ABC al revés”; el script plantea candidatos, no demuestra la conjetura ABC. La variable `prev_C` se anota como reutilización, pero la fusión está comentada y no afecta al cálculo. Además, el flujo de escritura añade lotes durante el bucle y vuelve a añadir todos los resultados al final, por lo que puede duplicar filas.

### [`procedimiento_abc.py`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/procedimiento_abc.py)

**Qué contiene:** variante que calcula `C`, recorre posibles `p2`, calcula `b`, deriva `a = C - b` y filtra por coprimalidad y calidad ABC.

**Observación:** es una búsqueda numérica heurística. No es una demostración matemática. El guardado incremental también puede duplicar el último lote al final.

### [`busqueda_primorial_productos.py`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/busqueda_primorial_productos.py)

**Qué contiene:** experimenta con productos anidados de cocientes de primoriales, recorre valores de `Max` y elige primos `p` y `p2` cercanos. Guarda resultados y una caché en CSV; usa logaritmos para evitar construir productos enormes e intenta calcular valores exactos para límites pequeños.

**Límites de interpretación:** la rutina asigna `a_log = C_log - b_log`; eso corresponde a `log(C/b)`, no a `log(C-b)`, así que no representa en general el logaritmo del residual `a = C - b`. La “fusión” de `prev_C_log` promedia dos logs como heurística, no como identidad derivada de la fórmula, y altera `b_log` después de calcular los valores exactos. Es una búsqueda exploratoria, no una derivación demostrada de casos ABC. El script también fija la salida en `/workspace/artifacts/primorial_products_cache.csv`.

### [`laboratorio.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/laboratorio.html)

**Qué contiene:** aplicación autónoma de navegador con módulos de factorización por división de prueba, secuencias de Collatz, búsqueda de parejas de Goldbach para un entero introducido, comparación de raíz por bisección y Newton, y un balance energético configurable.

**Límites:** las comprobaciones son para entradas finitas; buscar una pareja para un número no demuestra la conjetura de Goldbach. La factorización puede ser lenta para enteros grandes y los métodos de raíces trabajan con `Number` de JavaScript y tolerancias numéricas, no con aritmética exacta general.

### [`laboratorio_59_precomputacion_mod_p.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/laboratorio_59_precomputacion_mod_p.html)

**Qué contiene:** experimento visual que fija `g`, crea una tabla de potencias `g^a` y luego recorre primos `p`, órdenes multiplicativos, residuos objetivo y expansiones de exponentes `a·k`.

**Hallazgo de implementación:** la fase de precomputación almacena potencias enteras grandes en `S.pows`, pero el recorrido vuelve a calcular `g^a mod p` con `modPow` y no utiliza esos valores almacenados para acelerar la consulta. La “reducción” mostrada cuenta exponentes únicos generados por `a·k`; no mide una mejora criptográfica ni prueba una compresión general.

## `espiradesombra/claude`

### [`vma-methods/vma_methods/gui/app.py`](https://github.com/espiradesombra/claude/blob/main/vma-methods/vma_methods/gui/app.py)

**Qué contiene:** interfaz de escritorio Tkinter para cuatro herramientas: cribas de primos, comparación de `Criva` con el teorema de los números primos, aproximación de logaritmos mediante Newton y conteo clásico de primos `π(x)`. También presenta tiempos y gráficos con Matplotlib.

**Por qué se incluye:** el nombre `app.py` no permite reconocer que es una GUI de teoría de números.

### [`antipc/hash_engine.py`](https://github.com/espiradesombra/claude/blob/main/antipc/hash_engine.py), [`antipc2/hash_engine.py`](https://github.com/espiradesombra/claude/blob/main/antipc2/hash_engine.py) y [`antipc/src/antipc/hash_engine.py`](https://github.com/espiradesombra/claude/blob/main/antipc/src/antipc/hash_engine.py)

**Qué contienen:** adaptadores Python para `k3hash`. Intentan cargar una DLL nativa mediante `ctypes`; si no está disponible, delegan al motor Python. `get_backend()` informa de la implementación elegida. Las tres rutas contienen copias muy parecidas; dos respuestas revisadas compartían el mismo SHA de blob.

**Límite:** el adaptador devuelve un entero `uint32` (huella de 32 bits). Sirve como identificador/checksum del proyecto, no como sustituto criptográfico de SHA-256 ni como firma.

### Códigos DeepSeek Python con sufijo opaco

- [`deepseek_python_20260824_a4b59a.py`](https://github.com/espiradesombra/claude/blob/main/deepseek_python_20260824_a4b59a.py): prototipo de inferencia para vehículo eléctrico. Usa velocidad, pendiente, carga y temperatura para asignar par y una “marcha virtual”, luego calcula una eficiencia con valores fijados en el script.
- [`deepseek_python_20260824_e42662.py`](https://github.com/espiradesombra/claude/blob/main/deepseek_python_20260824_e42662.py): simulador de una flota de robotaxis. Genera nodos, baterías, demanda y rutas ficticias; calcula indicadores locales y globales y emite recomendaciones.

**Límite común:** son simulaciones con reglas y coeficientes internos; no se conectan a vehículos, sensores, actuadores ni una flota física, ni sustituyen modelos de ingeniería validados.

## `victormanalb-sudo/Espiradesombra-`

### [`Gemelo Orbital 2016 HO3.py`](https://github.com/victormanalb-sudo/Espiradesombra-/blob/main/Gemelo%20Orbital%202016%20HO3.py)

**Qué contiene:** aunque el nombre identifica el objeto, no explica el cálculo: es una simulación Monte Carlo para comparar estimaciones de duración de una campaña de desviación orbital de 2016 HO3. Muestrea masa, cambio de velocidad, eficiencia de acoplamiento del láser y potencia, y calcula mediana e intervalo 5–95%.

Cada corrida guarda SHA-256 de los parámetros y resultados como “anti-ledger”. Ese hash permite detectar cambios en el registro, pero no valida el modelo físico ni acredita la fuente de las entradas.

**Límite:** las distribuciones y parámetros son configurables y el propio código presenta supuestos. La salida es un estudio de sensibilidad simulado, no una predicción orbital validada.

### [`gemelo_4ciclos.py`](https://github.com/victormanalb-sudo/Espiradesombra-/blob/main/gemelo_4ciclos.py)

**Qué contiene:** simulador de cuatro subciclos de movimiento con lastre. Lleva libros de energía generada, energía del motor, energía de los pernos y energía potencial almacenada; compara escenarios de giro y transferencia.

**Límite:** es un modelo de cuentas energéticas con parámetros supuestos, no un ensayo en hardware. La utilidad del resultado depende de que todas las entradas y términos de trabajo se representen correctamente.

## Archivos identificados solo por un hash de exportación

Los prefijos `deepseek_html_YYYYMMDD_<hex>.html` y `deepseek_javascript_YYYYMMDD_<hex>.js` no describen funcionalidad. Sus temas varían entre cifrado demo, codificación geométrica, simulación CSI y visualización de hashes. El índice [`codigos_deepseek.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/codigos_deepseek.md) contiene ejemplos y ubicaciones concretas.

## Criterio y alcance

Se priorizaron archivos cuyo nombre no explica su función, y para los que se pudo leer contenido suficiente. Esta lista es selectiva, no un censo completo de todos los archivos de código. Para los scripts de hash y cifrado, se distingue expresamente entre algoritmos estándar, huellas experimentales y demos; las afirmaciones del propio código no se consideran validación externa.
