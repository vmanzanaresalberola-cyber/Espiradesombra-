# Inventario selectivo de TXT y código con nombres opacos

Complementa [`codigos_sin_nombre_descriptivo.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/codigos_sin_nombre_descriptivo.md) y el [análisis matemático del cuaderno DeepSeek](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/analisis_matematico_encriptado_deepseek.md). Se describe el contenido localizado, no lo que el nombre de archivo sugiere. Los archivos seleccionados no son un censo completo.

## Código cuyo nombre o extensión no explica qué es

### [`copia_de_untitled1..txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/copia_de_untitled1..txt)

Aunque termina en `.txt`, comienza como exportación de un notebook de Google Colab (`Untitled1.ipynb`) y contiene Python. El código reúne varias generaciones de un prototipo llamado MDC/MDC-U: rueda primorial para filtrar candidatos, funciones de restos y fases, «radar» de sectores, comprobaciones tipo Fermat y búsquedas locales de factores. Aparecen clases como `MotorMDC_Unificado`, `MDC_MotorCuantico_Radar`, `MDC_MotorCuantico_Micro` y múltiples redefiniciones de las mismas funciones/clases. También incluye visualizaciones, resultados narrados y bloques de diálogo o especificación.

**Cómo interpretarlo:** es una acumulación de celdas/versiones, no una implementación autocontenida cuya ejecución limpia esté establecida. Al redefinir nombres, una ejecución secuencial puede reemplazar versiones anteriores; los resultados citados no equivalen a benchmarks independientes. Para validar una factorización, cada resultado debe comprobarse con `N % factor == 0` y `factor * (N // factor) == N`; las afirmaciones de velocidad o escala no están demostradas por los comentarios del archivo. No lo presento como método validado para romper criptografía.

### [`v15 en adelante.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/v15%20en%20adelante.txt)

Archivo grande de notas conversacionales, propuestas y fragmentos de código para versiones sucesivas del «Sintonizador Diofántico»/MDC (secciones v16–v20 y fases posteriores). Comienza como una petición de análisis a Grok y luego mezcla fórmulas de residuos, simetrías, fases y jerk con código Python/C++/GMP, evaluaciones generadas y planes de desarrollo.

**Límite:** no es un único programa versionado: no deben ensamblarse los fragmentos como si fueran un proyecto reproducible. El vocabulario de señales (`radar`, `resonancia`, `fase`) es una interpretación propuesta de residuos; por sí solo no prueba una reducción del coste de factorización ni los resultados de criptografía que el texto anuncia.

### [`resolver_completo.cpp.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/resolver_completo.cpp.md), [`resolver_final.cpp.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/resolver_final.cpp.md), [`resolver_final.py.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/resolver_final.py.md) y [`resolver_niveles_epsilon.cpp.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/resolver_niveles_epsilon.cpp.md)

Son fragmentos de C++ o Python guardados como Markdown. El tema es resolver una ecuación de punto fijo por promedios amortiguados y aceleración de Aitken Δ², con variantes de niveles epsilon. Los encabezados explican la intención mejor que el nombre genérico `resolver_*`, pero no son archivos fuente `.cpp`/`.py` directamente y no se acompañan de un conjunto de pruebas que certifique convergencia para todos los parámetros.

## TXT que son conversaciones, índices o borradores mixtos

### [`Análisis matemático encriptado - DeepSeek.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/An%C3%A1lisis%20matem%C3%A1tico%20encriptado%20-%20DeepSeek.txt)

Archivo de unas 99 KB de texto decodificado. Mezcla el cuaderno matemático, expresiones transcritas, fragmentos de conversación y análisis; algunas páginas tienen caracteres dañados y fórmulas separadas por saltos. Su contenido se analiza por temas y con sus límites en [`analisis_matematico_encriptado_deepseek.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/analisis_matematico_encriptado_deepseek.md). No es un archivo cifrado en sentido técnico demostrado: «encriptado» parece describir la notación bromista/oblicua.

### [`eeuu(1).txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/eeuu%281%29.txt)

Exportación/recopilación mixta de conversaciones y títulos de búsqueda: aparecen, entre otros, Betz, gemelos, ZypyZape, K3, código de primos, Goldbach, Sophie Germain y consultas de repositorios. Incluye texto con formato de consulta web/JSON incrustado. No es un ensayo matemático único ni una especificación de programa; cada afirmación requiere volver a su fuente original.

### [`v15 en adelante.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/v15%20en%20adelante.txt)

Además de los fragmentos de código anteriores, funciona como historial de ideas y revisiones. Los títulos de sus apartados cambian de una versión a otra; el archivo sirve como rastro de desarrollo, no como explicación breve y estable del algoritmo.

### Notas de Collatz que son solo enlaces

- [`colaz gzitxo60uppqhw3u4u.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/colaz%20gzitxo60uppqhw3u4u.txt)
- [`busca ciclos colaz t7m4khyp2178qd8or1.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/busca%20ciclos%20colaz%20t7m4khyp2178qd8or1.txt)
- [`explicación busca ciclos colaz vmfrbat47yqrq2d449.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/explicaci%C3%B3n%20busca%20ciclos%20colaz%20vmfrbat47yqrq2d449.txt)

Cada uno contiene únicamente una URL `chat.deepseek.com/share/...`, no el análisis ni el código al que apunta. No se puede describir el contenido de esas conversaciones leyendo estos TXT; los enlaces pueden necesitar acceso a DeepSeek.

### Microexportaciones DeepSeek de texto

- [`deepseek_text_20260928_808ca9.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_text_20260928_808ca9.txt): mensaje de error de Web Crypto al intentar `decrypt` con un valor de tipo incorrecto; es un error de ejecución, no una explicación matemática.
- [`deepseek_text_20260928_cbe06f.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_text_20260928_cbe06f.txt): esquema de interfaz para precomputar potencias `g^a`, elegir `p` y mostrar resultados por módulo.
- [`deepseek_text_20260928_eb1b5b.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_text_20260928_eb1b5b.txt): receta de suma iterativa de fracciones `d_i/P_i`, con `S_0=133/100`; por sí sola no especifica una aplicación criptográfica.

## Duplicados y nombres en serie

El árbol incluye decenas de `README(1)...txt` y `Léeme(1)...txt`. Los sufijos no describen versiones funcionales: por ejemplo, un `Léeme...` trata un autómata con memoria, un `README...` explica recorridos de matrices y un `README111...` resume principios de ZypyZape. Hay que leer cada archivo, no inferirlo por el nombre.

Algunas copias son idénticas a nivel de blob Git, por lo que no son hallazgos independientes:

- `Chatear con Dola.txt` y `Chatear con Dola (1).txt`.
- Las tres variantes `importkuramoto 2 quijote2...txt`.
- Las tres variantes `kuramoto 2 Quijote molinos...txt`.
- Pares de `kuramoto zypyzape vs zypyzape...txt` y `kuramoto zypyzape vs zypyzape 2...txt`.

En cambio, otros archivos con nombres casi iguales tienen contenido distinto. Antes de consolidarlos conviene comparar hashes y conservar las variantes únicas.

## Qué sigue siendo desconocido

Este inventario reduce la ambigüedad de los archivos leídos, pero no descifra enlaces externos sin acceso, no reconstruye páginas corruptas y no certifica que las afirmaciones de los textos se cumplan al ejecutar código. La prioridad recomendada es revisar una a una las versiones MDC del notebook, separar celdas ejecutables de transcripciones y probar candidatos solamente con datos pequeños de control y verificaciones exactas.