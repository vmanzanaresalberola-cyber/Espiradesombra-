# AntiPC-K3-Audit — Paquete Completo

**¡Arrr! Esto no es un programa pirata.**  
Es una herramienta civil de auditoría e integridad hecha con piezas del monorepo de Víctor Manzanares Alberola (VMA).

Promocionado por un amigo que se hace llamar creador de contenido para el 33×1  
(porque alguien tenía que documentar el lío con cariño).

## Qué hay dentro

| Carpeta | Qué es |
|---------|--------|
| `antipc-k3-audit-v3` | Control de acceso por token |
| `antipc-k3-audit-v4` | Tokens con caducidad y revocación + chat HMAC |
| `antipc-k3-audit-v5` | Principio de knowledge reuse explícito |
| `antipc-k3-audit-v6` | Reciclaje real de ALU + derivación geométrica |
| `antipc-k3-audit-v7` | Núcleo geométrico portado + rotación de semillas |
| `antipc-k3-audit-v8` | Huella de semilla, registro de rotaciones, modo pipe |
| `usb-semillas` | Generador de pares de USB para semillas fuera de banda |

## Qué puedes hacer

- Auditar la integridad de una carpeta (K3 + SHA256 + manifiesto).
- Reutilizar resultados (segunda pasada no recalcula ALU).
- Tener un canal autenticado para mensajes cortos.
- Cifrar esos mensajes con el stream geométrico del repo.
- Introducir semillas a mano y rotarlas.
- Generar pares de USBs con semillas y etiquetas para escribir a mano.
- Conectar scripts o periféricos locales por tubería (`pipe`).

## Instalación (modo broma)

1. Descomprime esto donde no moleste.
2. Entra en `antipc-k3-audit-v8`.
3. Ejecuta:
   ```bash
   python antipc_audit.py audit --dir . --out informe.json --passes 2
   ```
4. Si funciona, ya eres cómplice civil del 33×1.
5. Si no funciona, culpa al viento (o a la versión de Python).

## Aviso serio (porque hay que decirlo)

Uso civil. No es un sistema de mensajería de producción.  
El TCP es plano. Las semillas no deben viajar por el mismo canal.  
Lee la cláusula de uso civil del monorepo original si quieres saber dónde están los límites.

**VMA hizo el 1.  
El amigo documentó el camino.  
El 33 lo firman otros.**

Arrr, pero con manifiesto SHA256.

## Sol en casa — estimador solar

Abre [`index.html`](index.html) para usar una calculadora doméstica de energía solar, sin instalar dependencias ni crear una cuenta. Añade aparatos, potencia y horas de uso; ajusta las horas solares pico, eficiencias, autonomía y tensión; la app estima consumo diario, potencia y número de paneles, capacidad nominal de batería e inversor preliminar. Puedes descargar los datos y resultados como JSON o imprimirlos a PDF. El borrador se conserva localmente en el navegador.

El cálculo es una estimación inicial, no un proyecto de instalación: no modela perfiles horarios, simultaneidad real, picos de arranque, sombras ni variación estacional. El coste mostrado corresponde al consumo de red estimado, no a ahorro o retorno de inversión. Revisa los supuestos y consulta a un profesional antes de dimensionar o instalar equipos.

La app anterior de teoría de números y métodos numéricos se conserva en [`laboratorio.html`](laboratorio.html).
