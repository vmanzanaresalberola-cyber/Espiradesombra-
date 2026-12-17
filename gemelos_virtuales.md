# Gemelos virtuales encontrados

## Resultado

Se han localizado varias simulaciones y copias de trabajo que el corpus denomina **gemelos digitales** o **gemelos virtuales**. Son réplicas de software utilizadas para modelar sistemas físicos y probar hipótesis antes de disponer de una planta, banco o aerogenerador real.

No son gemelos físicos ni deben interpretarse como ensayos de campo validados. Las propias fuentes indican que faltan pruebas en hardware real y certificación externa.

## Ubicaciones principales

| Repositorio | Ubicación | Qué contiene |
|---|---|---|
| [`espiradesombra/claude`](https://github.com/espiradesombra/claude) | [`gemelos/LEEME.txt`](https://github.com/espiradesombra/claude/blob/main/gemelos/LEEME.txt) | Índice canónico de gemelos digitales VMA: versiones v3 a v10 y v9.4. |
| [`espiradesombra/claude`](https://github.com/espiradesombra/claude) | [`teoremas/ingenieria/03_GEMELO_VIRTUAL.txt`](https://github.com/espiradesombra/claude/blob/main/teoremas/ingenieria/03_GEMELO_VIRTUAL.txt) | Descripción de la cadena de simulación ZypyZape + Quijote y su estado de madurez. |
| [`espiradesombra/claude`](https://github.com/espiradesombra/claude) | [`gemelos/gemelo_v3_corregit.py`](https://github.com/espiradesombra/claude/blob/main/gemelos/gemelo_v3_corregit.py) | Gemelo virtual corregido de ZypyZape + Quijote, versión física v3. |
| [`espiradesombra/claude`](https://github.com/espiradesombra/claude) | [`gemelos/gemelo_v10_cp_dinamic.py`](https://github.com/espiradesombra/claude/blob/main/gemelos/gemelo_v10_cp_dinamic.py) | Modelo v10 con coeficiente dinámico Cp(λ,β) basado en datos NREL 5 MW. |
| [`victormanalb-sudo/Espiradesombra-`](https://github.com/victormanalb-sudo/Espiradesombra-) | [`gemelo_4ciclos.py`](https://github.com/victormanalb-sudo/Espiradesombra-/blob/main/gemelo_4ciclos.py) | Simulación de cuatro subciclos energéticos con balance explícito de motores, lastre y potencial gravitatorio. |
| [`victormanalb-sudo/Espiradesombra-`](https://github.com/victormanalb-sudo/Espiradesombra-) | [`gemelos_comparativos.zip`](https://github.com/victormanalb-sudo/Espiradesombra-/raw/refs/heads/main/gemelos_comparativos.zip) | Archivo comprimido comparativo citado en el inventario de los tres repositorios. |
| [`vmanzanaresalberola-cyber/Espiradesombra-`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-) | [`kilometro_6_dual.py`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/kilometro_6_dual.py) | Gemelo numérico de seis subciclos y dos cinemáticas: distingue la cuenta cerrada de conservación de la cuenta de control. |
| [`vmanzanaresalberola-cyber/Espiradesombra-`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-) | [`codesys zypyzape 20.txt`](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/codesys%20zypyzape%2020.txt) | Manual técnico y requisitos para ejecutar ZypyZape con CODESYS y un gemelo digital. |

## Qué son estos gemelos

Los gemelos encontrados son principalmente:

- **Modelos numéricos de ingeniería**: scripts Python que reproducen energía, movimiento, control, fatiga o respuesta eléctrica mediante ecuaciones y parámetros configurables.
- **Entornos de simulación**: modelos separados de un PLC o aerogenerador físico que permiten verificar interfaces y estados antes de montar el sistema real.
- **Comparativas entre variantes**: archivos y scripts que contrastan modelos base, inercia sintética, control Quijote, ZypyZape, baterías BESS y diferentes ciclos cinéticos.
- **Evidencia de ensayo virtual**: el corpus menciona validaciones de 16 pruebas o 35 comprobaciones; esas cifras proceden de simulación y no sustituyen ensayos físicos.

## Alcance y límite

El nivel descrito por el repositorio principal es **TRL 4**: herramienta de I+D reproducible, no producto terminado ni certificado. Los scripts contienen comprobaciones internas y advertencias sobre conservación de energía, balance energético y calibración.

Antes de presentar resultados como experimentales hay que añadir:

1. Compilación y ejecución en un PLC real.
2. Pruebas en banco con instrumentación.
3. Pruebas en una máquina o parque real.
4. Validación independiente y certificación externa.

## Nota sobre duplicados

Los árboles `gemelos/`, `2026/`, `quijote/`, `Quijotee/` y `filesclaude 6-5/` contienen varias copias o rutas de trabajo de los mismos nombres de script. La ruta canónica para consulta inicial es `gemelos/` en `espiradesombra/claude`.
