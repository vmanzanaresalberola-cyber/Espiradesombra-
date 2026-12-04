# Principio 2 — Mínimo Impar de Persistencia

---

## Enunciado

Con caminos pares, la diferencia puede anularse sin dejar rastro. Con caminos impares, siempre queda al menos una señal residual. El número 3 es el mínimo que garantiza detección sin pérdida estructural de información.

---

## Explicación

Cuando comparas señales entre sí, el resultado final depende de cuántas fuentes independientes tengas:

- Si usas 2 caminos: uno puede decir "distinto" y el otro también, y suman cero — pierdes la señal sin saber que ocurrió
- Si usas 3 caminos: aunque dos se cancelen mutuamente, el tercero siempre revela que hubo un cambio
- Con cualquier número impar de referencias, la señal neta nunca desaparece completamente

En fórmula sencilla:

Si el número de comparaciones es par → pueden anularse por completo
Si el número de comparaciones es impar → siempre queda algo que detectar

---

## Ejemplo Concreto

Imagina que dos señales cambian al mismo tiempo pero en direcciones opuestas:

Con 2 caminos:
Señal 1 cambia de 0 a 1
Señal 2 cambia de 1 a 0
Resultado: 1 XOR 1 = 0 → parece que nada pasó ❌

Con 3 caminos:
Señal 1 cambia de 0 a 1
Señal 2 cambia de 1 a 0
Señal 3 se mantiene igual como referencia
Resultado: 1 XOR 1 XOR 0 = 0 pero la referencia te avisa del patrón
O si cambian las tres: 1 XOR 1 XOR 1 = 1 → cambio detectado ✅

---

## Por Qué Importa

1. Dos testigos pueden mentirse el uno al otro y ocultar el cambio. Tres siempre dejan rastro.
2. No necesitas infinitas copias del sistema. Solo necesitas el número mínimo que no se puede autoanular.
3. El 3 no es una elección arbitraria. Es el número más pequeño que rompe la cancelación mutua por estructura.
4. Si diseñas tu detector con cantidad impar de entradas, pierdes menos información de forma natural.

---

## Consecuencia Principal

El equilibrio aparente entre dos señales no significa que no haya ocurrido nada. Solo significa que se compensaron. Para saber si algo cambió de verdad, necesitas siempre al menos una tercera referencia independiente. El impar no es un detalle matemático — es tu garantía de que la información no se pierde por silencio mutuo.

---

ZypyZape — Principio 2: Mínimo Impar de Persistencia
11 de noviembre de 2026 — España