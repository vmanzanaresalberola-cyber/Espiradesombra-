# Códigos con nombres genéricos, abreviados o poco descriptivos

Inventario de una primera pasada por los tres repositorios. Incluye nombres como `app.py`, `index.html`, `hash_engine.py`, archivos cuyos nombres son solo identificadores, y scripts con acrónimos poco explicativos. Se describe el propósito según el código leído; no se asume que sean productos terminados.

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

## `espiradesombra/claude`

### [`vma-methods/vma_methods/gui/app.py`](https://github.com/espiradesombra/claude/blob/main/vma-methods/vma_methods/gui/app.py)

**Qué contiene:** interfaz de escritorio Tkinter para cuatro herramientas: cribas de primos, comparación de `Criva` con el teorema de los números primos, aproximación de logaritmos mediante Newton y conteo clásico de primos `π(x)`. También presenta tiempos y gráficos con Matplotlib.

**Por qué se incluye:** el nombre `app.py` no permite reconocer que es una GUI de teoría de números.

### [`antipc/hash_engine.py`](https://github.com/espiradesombra/claude/blob/main/antipc/hash_engine.py), [`antipc2/hash_engine.py`](https://github.com/espiradesombra/claude/blob/main/antipc2/hash_engine.py) y [`antipc/src/antipc/hash_engine.py`](https://github.com/espiradesombra/claude/blob/main/antipc/src/antipc/hash_engine.py)

**Qué contienen:** adaptadores Python para `k3hash`. Intentan cargar una DLL nativa mediante `ctypes`; si no está disponible, delegan al motor Python. `get_backend()` informa de la implementación elegida. Las tres rutas contienen copias muy parecidas; dos respuestas revisadas compartían el mismo SHA de blob.

**Límite:** el adaptador devuelve un entero `uint32` (huella de 32 bits). Sirve como identificador/checksum del proyecto, no como sustituto criptográfico de SHA-256 ni como firma.

### [`da8ffce2-4a4b-4fc4-a3bb-0f6564039891.py`](https://github.com/espiradesombra/claude/blob/main/da8ffce2-4a4b-4fc4-a3bb-0f6564039891.py)

Se encontró una entrada con nombre UUID en el listado, pero no se pudo resolver su ruta como archivo al consultar el repositorio. **No se le atribuye contenido ni propósito** en este inventario; queda pendiente confirmar su ubicación exacta.

## `victormanalb-sudo/Espiradesombra-`

### [`deepseek_python_20260824_a4b59a.py`](https://github.com/espiradesombra/claude/blob/main/deepseek_python_20260824_a4b59a.py)

**Qué contiene:** prototipo de inferencia para vehículo eléctrico. Usa velocidad, pendiente, carga y temperatura para asignar un par y una “marcha virtual”, luego calcula una eficiencia a partir de valores fijados en el propio script.

**Límite:** es una simulación ilustrativa con reglas y coeficientes elegidos en el código; no conecta con un vehículo, sensores, actuadores ni un modelo validado de tren motriz.

### [`deepseek_python_20260824_e42662.py`](https://github.com/espiradesombra/claude/blob/main/deepseek_python_20260824_e42662.py)

**Qué contiene:** simulador de una flota de robotaxis. Genera nodos, baterías, demanda y rutas ficticias; calcula indicadores locales y globales y emite recomendaciones.

**Límite:** usa aleatoriedad y reglas simplificadas; no implementa planificación real de rutas, comunicación entre vehículos ni control de una flota física.

## Hallazgo adicional: nombres con identificador de exportación

Los prefijos `deepseek_html_YYYYMMDD_<hex>.html` y `deepseek_javascript_YYYYMMDD_<hex>.js` no describen funcionalidad. Sus temas varían entre cifrado demo, codificación geométrica, simulación CSI y visualización de hashes. El índice [`codigos_deepseek.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/codigos_deepseek.md) ya contiene ejemplos y ubicaciones concretas.

## Criterio y alcance

Se priorizaron archivos cuyo nombre no explica su función, y para los que se pudo leer contenido suficiente. Esta lista es selectiva, no un censo completo de todos los archivos de código. Para los scripts de hash y cifrado, se distingue expresamente entre algoritmos estándar, huellas experimentales y demos; las afirmaciones del propio código no se consideran validación externa.
