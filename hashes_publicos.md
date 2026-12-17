# Hashes públicos encontrados

Este documento identifica las funciones hash y mecanismos de integridad publicados en el repositorio `vmanzanaresalberola-cyber/Espiradesombra-`. Se distingue entre algoritmos estándar, K3 como diseño propio y identificadores Git.

## Resumen

| Recurso | Ubicación | Qué hace | Clasificación |
|---|---|---|---|
| SHA-256 | [`README.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/README.md) | Audita carpetas y acompaña un manifiesto. | Estándar, uso de integridad |
| HMAC-SHA256 | [`deepseek_html_20260928_87f61e.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_87f61e.html) | Autenticación mutua y integridad por challenge-response. | Estándar, uso de autenticación |
| PBKDF2-SHA256 | [`deepseek_html_20260928_bf69c2.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_bf69c2.html) | Deriva claves con 100.000 iteraciones. | Estándar, derivación de clave |
| K3 / hash cinemático | [`expediente_auditoria_v02.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/expediente_auditoria_v02.txt) | Pila de huellas geométricas e integridad descrita como hash ARX en anillo. | Implementación propia o experimental |
| `checksum` de paquete | [`deepseek_html_20260928_1a9796.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_1a9796.html) | Comprueba el tamaño y suma de los bytes representados en el demo. | Suma de demostración, no reemplazo de SHA-256 |
| SHA Git | Se puede consultar por archivo desde [el repositorio](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main) | Identifica cada blob de Git; permite detectar cambios de contenido. | Identificador de control de versiones |

## SHA-256 y manifiestos

El [`README.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/README.md) declara que el paquete K3 puede auditar una carpeta combinando **K3, SHA-256 y un manifiesto**. El mismo README indica que el manifiesto se usa para comprobar integridad.

El paquete está descrito mediante varias versiones:

- [`INSTALACION.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/INSTALACION.txt)
- [`antipc-k3-audit-v8/`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/)
- [`usb-semillas/`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/)

Nota: `antipc-k3-audit-v8/` y `usb-semillas/` aparecen mencionados en el README, pero no se listan como rutas verificables en la rama principal con los datos disponibles.

## HMAC-SHA256

Varias demostraciones públicas utilizan HMAC-SHA256 para challenge-response y autenticación:

- [`deepseek_html_20260928_87f61e.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_87f61e.html)
- [`deepseek_html_20260928_b22ce0.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_b22ce0.html)
- [`deepseek_html_20260928_d2ad5d.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_d2ad5d.html)

HMAC-SHA256 combina una clave secreta con la función SHA-256. Sirve para autenticar integridad, pero no sustituye la gestión segura de claves ni añade cifrado por sí solo.

## PBKDF2-SHA256

Las demos usan PBKDF2 con HMAC-SHA256 y 100.000 iteraciones para derivar claves a partir de contraseñas:

- [`deepseek_html_20260928_bf69c2.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_bf69c2.html)
- [`deepseek_html_20260928_b0dd04.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_b0dd04.html)
- [`deepseek_html_20260928_a8eefc.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_a8eefc.html)
- [`deepseek_html_20260928_1a9796.html`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/deepseek_html_20260928_1a9796.html)

PBKDF2 ralentiza ataques de contraseña por fuerza bruta. Su seguridad depende de la longitud y aleatoriedad de la contraseña, del factor de trabajo y de la gestión del salt.

## K3 y hash cinemático

El K3 aparece descrito como una huella geométrica y una pila de integridad formada por un hash ARX en anillo, checkpoints, detector temporal, barridos y una operación reversible.

Ubicaciones públicas principales:

- [`Análisis Estratégico 33×1.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/An%C3%A1lisis%20Estrat%C3%A9gico%2033%C3%971.md)
- [`expediente_auditoria_v02.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/expediente_auditoria_v02.txt)
- [`Textos Instagram Cibernética 33x1.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/Textos%20Instagram%20Cibern%C3%A9tica%2033x1.md)
- [`Textos Instagram K3 Audit y Ofuscación.md`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/Textos%20Instagram%20K3%20Audit%20y%20Ofuscaci%C3%B3n.md)

La auditoría pública ya advierte que una salida de 32 bits o la concordancia entre implementaciones no demuestra por sí sola resistencia criptográfica. K3 debe presentarse como una huella experimental o herramienta de integridad, no como sustituto probado de SHA-256, firmas digitales o KDF reconocidos.

## Checksum simple

Uno de los HTML calcula una suma con el formato `bytes.length + '-' + sumaDeBytes`. Esa suma sirve como comprobación básica de consistencia dentro del demo, no como hash criptográfico resistente a colisiones o manipulación deliberada.

## Identificadores SHA de Git

Git asigna un SHA distinto a cada objeto publicado. Por ejemplo, las búsquedas muestran estos blob SHA:

- `README.md`: `3217dce5dbcebda782d819f581df5549d65369d0`
- `deepseek_js_20260928_69a724.js`: `db5d97f57ab3538fd2a825ba1be7945e45bc5b3f`
- `expediente_auditoria_v02.txt`: `664880ba60f848cc1b373567facd2e9e55ccded5`
- `gemelos_virtuales.md`: `0272f4dd116604e5634f4cdd90ea076eb0be6cc5`

Estos identificadores documentan versiones encontradas en Git. Puede cambiar el valor mostrado si GitHub o el repositorio actualizan o reescriben los objetos.

## Conclusión

El repositorio publica dos familias distintas:

1. **Primitivas estándar reconocidas**: SHA-256, HMAC-SHA256 y PBKDF2-SHA256.
2. **Diseños propios o experimentales**: K3/hash cinemático y sumas de paquete.

Solo las primeras deben tratarse como criptografía estándar; K3 requiere revisión criptográfica independiente y pruebas antes de usarlo en producción.
