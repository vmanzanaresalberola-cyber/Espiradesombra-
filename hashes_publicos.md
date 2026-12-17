# Hashes públicos encontrados

Este documento identifica las funciones hash y mecanismos de integridad publicados en los tres repositorios públicos relacionados con Espiradesombra. Se distingue entre algoritmos estándar, K3 como diseño propio, hashes de propiedades físicas simuladas e identificadores Git.

## Resumen

| Recurso | Ubicación | Qué hace | Clasificación |
|---|---|---|---|
| SHA-256 | [`README.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/README.md) | Audita carpetas y acompaña un manifiesto. | Estándar, integridad |
| HMAC-SHA256 | [`deepseek_html_20260928_87f61e.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_87f61e.html) | Autenticación mutua e integridad por challenge-response. | Estándar, autenticación |
| PBKDF2-SHA256 | [`deepseek_html_20260928_bf69c2.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_bf69c2.html) | Deriva claves con 100.000 iteraciones. | Estándar, derivación de clave |
| K3 / hash cinemático | [`k3_core.c`](https://github.com/espiradesombra/claude/blob/main/encriptacionGeometrica/k3_core.c) | Motor geométrico/XOR y hash experimental en C. | Implementación propia o experimental |
| K3-256 | [`deepseek_c_20260820_e6aac8.c`](https://github.com/espiradesombra/claude/blob/main/encriptacionGeometrica/deepseek_c_20260820_e6aac8.c) | Implementación propia de 256 bits con estado, rotaciones y padding. | Experimental; no se debe tratar como SHA-256 |
| Hash de propiedades físicas | [`deepseek_javascript_20260821_362a27.js`](https://github.com/espiradesombra/claude/blob/main/hash%20cinematico%20de%20otras%20formas%20y%20calculadoras/deepseek_javascript_20260821_362a27.js) | Simula distancia, velocidad, ángulo, fase, Doppler y multicamino. | Simulación, no medición física certificada |
| Checksum de paquete | [`deepseek_html_20260928_1a9796.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_1a9796.html) | Tamaño y suma de bytes representados en una demo. | Suma demostrativa, no SHA-256 |
| SHA Git | Cada blob tiene el SHA mostrado por GitHub. | Identifica una versión exacta del contenido. | Control de versiones |

## Inventario ampliado en los tres repositorios

### Repositorio principal

El repositorio [`vmanzanaresalberola-cyber/Espiradesombra-`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-) contiene una familia de exportaciones fechadas 28-09-2026:

- HTML: [`deepseek_html_20260928_ca7b68.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_ca7b68.html), `deepseek_html_20260928_87f61e.html`, `deepseek_html_20260928_b22ce0.html`, `deepseek_html_20260928_d2ad5d.html`, `deepseek_html_20260928_bf69c2.html` y otros archivos de la misma serie.
- JavaScript: [`deepseek_js_20260928_69a724.js`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_js_20260928_69a724.js), con derivación PBKDF2-SHA256 y AES-256-GCM.
- JavaScript exportado como `javascript`: `deepseek_javascript_20260928_*.js`.
- Texto: `deepseek_text_20260928_808ca9.txt`, `deepseek_text_20260928_cbe06f.txt` y `deepseek_text_20260928_eb1b5b.txt`.

Estas demos combinan SHA-256, HMAC-SHA256, PBKDF2, AES-GCM y una codificación geométrica adicional. La codificación geométrica no reemplaza al cifrado ni demuestra resistencia por sí sola.

### Repositorio espiradesombra/claude

Hay dos bloques relacionados con hash:

- [`encriptacionGeometrica/README.md`](https://github.com/espiradesombra/claude/blob/main/encriptacionGeometrica/README.md): índice de implementaciones DeepSeek y Gemini, K3, demostraciones y notas.
- [`k3_core.c`](https://github.com/espiradesombra/claude/blob/main/encriptacionGeometrica/k3_core.c): núcleo C que usa XOR, multiplicación áurea, control de memoria y borrado final.
- [`deepseek_c_20260820_e6aac8.c`](https://github.com/espiradesombra/claude/blob/main/encriptacionGeometrica/deepseek_c_20260820_e6aac8.c): K3-256 con cuatro palabras de 64 bits, absorción en bloques y 32 bytes de salida.
- [`deepseek_c_20260820_33aa74.c`](https://github.com/espiradesombra/claude/blob/main/encriptacionGeometrica/deepseek_c_20260820_33aa74.c): cabecera pública de la estructura K3-256.
- [`hash cinematico de otras formas y calculadoras/`](https://github.com/espiradesombra/claude/tree/main/hash%20cinematico%20de%20otras%20formas%20y%20calculadoras): HTML, JavaScript, JSON, Mermaid, textos y simuladores publicados 21-08-2026.
- [`deepseek_html_20260821_29fea3.html`](https://github.com/espiradesombra/claude/blob/main/hash%20cinematico%20de%20otras%20formas%20y%20calculadoras/deepseek_html_20260821_29fea3.html): simulador de hash reversible con parámetros.

La carpeta `encriptacionGeometrica` contiene además scripts `.c`, `.py`, `.sh`, `.md` y `.txt` con prefijo `deepseek_`, una implementación SHA-256 y experimentos de cifrado/descifrado.

### Repositorio victormanalb-sudo/Espiradesombra-

- [`README.md`](https://github.com/victormanalb-sudo/Espiradesombra-/blob/main/README.md): índice general que identifica `deepseek_*.py`, `.c`, `.md` y `.txt`.
- [`deepseek_text_20260820_03442a.txt`](https://github.com/victormanalb-sudo/Espiradesombra-/blob/main/deepseek_text_20260820_03442a.txt): descripción de una estructura `k3_final`, con `sha256.c`, Python, scripts y CMake.
- [`encriptacionGeometrica/`](https://github.com/victormanalb-sudo/Espiradesombra-/tree/main/encriptacionGeometrica) aparece identificado en el índice y mantiene códigos y notas K3/DeepSeek.

## Hashes de propiedades físicas

Una colección DeepSeek simula capturas radioeléctricas CSI y deriva parámetros físicos o los usa como entradas de una demostración:

- Distancia: 1–5 m, generada aleatoriamente.
- Velocidad: 0–2 m/s, generada aleatoriamente.
- Ángulo: 0–360 grados.
- Fase: `2π × frecuencia × distancia / 299792458`.
- Doppler: `-2 × velocidad × frecuencia / c × cos(ángulo)`.
- Multicamino: hasta cinco trayectorias con distancia, atenuación y fase.
- Timestamp: hora local del navegador en milisegundos.

Ubicación principal:

- [`deepseek_javascript_20260821_362a27.js`](https://github.com/espiradesombra/claude/blob/main/hash%20cinematico%20de%20otras%20formas%20y%20calculadoras/deepseek_javascript_20260821_362a27.js)
- [`deepseek_html_20260821_febd40.html`](https://github.com/espiradesombra/claude/blob/main/hash%20cinematico%20de%20otras%20formas%20y%20calculadoras/deepseek_html_20260821_febd40.html)
- [`hash-cinemático-simulador-y-visualizador-v2-0.html`](https://github.com/espiradesombra/claude/blob/main/hash%20cinematico%20de%20otras%20formas%20y%20calculadoras/hash-cinem%C3%A1tico-simulador-y-visualizador-v2-0.html)

Estos valores son simulados, no capturas instrumentadas. No prueban estabilidad, unicidad, entropía ni resistencia criptográfica; harían falta mediciones reales, calibración, repetibilidad y comparación estadística.

## SHA-256 y manifiestos

El [`README.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/README.md) declara que el paquete K3 puede auditar una carpeta combinando K3, SHA-256 y un manifiesto. El [`INSTALACION.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/INSTALACION.txt) describe los comandos de audit y verify.

## HMAC-SHA256

Varias demostraciones públicas utilizan HMAC-SHA256 para challenge-response y autenticación:

- [`deepseek_html_20260928_87f61e.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_87f61e.html)
- [`deepseek_html_20260928_b22ce0.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_b22ce0.html)
- [`deepseek_html_20260928_d2ad5d.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_d2ad5d.html)

HMAC-SHA256 combina una clave secreta con la función SHA-256. Sirve para autenticar integridad, pero no sustituye la gestión segura de claves ni añade cifrado por sí solo.

## PBKDF2-SHA256

Las demos usan PBKDF2 con HMAC-SHA256 y 100.000 iteraciones:

- [`deepseek_html_20260928_bf69c2.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_bf69c2.html)
- [`deepseek_html_20260928_b0dd04.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_b0dd04.html)
- [`deepseek_html_20260928_a8eefc.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_a8eefc.html)
- [`deepseek_js_20260928_69a724.js`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_js_20260928_69a724.js)

## K3 y hash cinemático

El K3 aparece descrito como una huella geométrica y una pila de integridad formada por un hash ARX en anillo, checkpoints, detector temporal, barridos y una operación reversible.

La implementación K3-256 utiliza cuatro palabras de 64 bits, absorción por bloques de 64 bytes, padding con `0x80`, longitud codificada y una mezcla final. Se define en `K3_CTX_256` y produce 32 bytes, pero no contiene una revisión, vectores externos ni propiedades criptográficas independientes.

## Checksum simple

Uno de los HTML calcula una suma con el formato `bytes.length + '-' + sumaDeBytes`. Esa suma sirve como consistencia dentro del demo, no como hash criptográfico resistente a colisiones o manipulación deliberada.

## Conclusión

El corpus contiene tres familias distintas:

1. **Primitivas estándar reconocidas**: SHA-256, HMAC-SHA256 y PBKDF2-SHA256.
2. **Diseños propios o experimentales**: K3, K3-256, hash cinemático y codificación geométrica.
3. **Propiedades físicas simuladas**: distancia, velocidad, ángulo, fase, Doppler y multicamino como parámetros de demos CSI.

Solo las primitivas estándar deben tratarse como criptografía estándar; K3 y los hashes físicos requieren revisión independiente y pruebas antes de usarlo en producción.
