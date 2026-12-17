# Revisión matemática: CRIVA y congruencia de Fermat

Esta nota complementa el [corpus matemático e ingenieril](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/corpus_matematico_e_ingenieril_del_repositorio.md). Separa identidades correctas, condiciones necesarias y conclusiones que no se siguen de ellas.

## CRIVA: cribado y conteo

Sea $P=\prod_{i=1}^k p_i$, donde los $p_i$ son primos distintos, y sea $S=\{n\in\mathbb{Z}:\gcd(n,P)=1\}$. En cualquier bloque completo de $P$ enteros consecutivos aparecen exactamente $\varphi(P)$ elementos de $S$. Por tanto, si $N=mP+r$ y $0\le r<P$, el número de enteros de $[1,N]$ coprimos con $P$ es

$$m\varphi(P)+\#\{a:1\le a\le r,\ \gcd(a,P)=1\}.$$

La igualdad es exacta para ese intervalo. La proporción $\varphi(P)/P=\prod_i(1-1/p_i)$ es la densidad natural de los enteros que sobreviven al cribado por esos primos; no es una densidad exacta para cualquier conjunto inicial arbitrario. Si se empieza, por ejemplo, con múltiplos de uno de esos primos, la proporción superviviente cambia.

Para identificar todos los primos de $[2,N]$ con una criba, se necesitan todos los primos $p\le\sqrt N$ y se marcan sus múltiplos comenzando en $p^2$. Los supervivientes mayores que 1 son entonces primos. Contar los enteros coprimos con $P$ no basta por sí solo si no se especifica el intervalo, el tratamiento de 1 y el procedimiento de tachado.

La conmutatividad $R_p(R_q(S))=R_q(R_p(S))$ es correcta: ambas operaciones conservan exactamente los elementos no divisibles por $p$ ni por $q$. Es una propiedad elemental de intersección de conjuntos y no, por sí sola, un nuevo resultado sobre la distribución de los primos.

## Números de Fermat: demostración de la alineación

Defínase $F_m=2^{2^m}+1$. La identidad clásica

$$\prod_{j=0}^{m-1}F_j=F_m-2$$

se obtiene por inducción: para $m=1$, $F_0=3=F_1-2$; y al multiplicar por $F_m$, se usa $(F_m-2)F_m=F_m^2-2F_m=F_{m+1}-2$.

Sea $B_n=2\prod_{j=0}^{n}F_j$. Si $m\ge n+1$, el producto de la identidad incluye todos los factores $F_0,\ldots,F_n$, así que

$$F_m\equiv 2\pmod{F_j}\quad(0\le j\le n).$$

Además, todo $F_m$ es impar, luego $F_m\equiv1\pmod2$. Los módulos $2,F_0,\ldots,F_n$ son coprimos entre sí (la identidad anterior también implica que dos números de Fermat distintos son coprimos). Por el teorema chino del resto, existe una única clase módulo $B_n$ que satisface esas congruencias. Una representante es $F_{n+1}$, y por ello

$$F_m\equiv F_{n+1}\pmod{B_n}\quad(m\ge n+1).$$

La afirmación de alineación, con esas definiciones, es correcta. Su contenido preciso es que la sucesión módulo $B_n$ es constante desde el índice $n+1$; se deduce directamente de la identidad del producto y no implica por sí sola una nueva propiedad de primalidad, una predicción de factores, ni una conclusión sobre el crecimiento de $F_m$ como enteros.

## Alcance

Esta comprobación valida la congruencia indicada y delimita la interpretación del conteo de CRIVA. No revisa las cotas de Sophie Germain ni el resto de afirmaciones del corpus, que requieren definiciones de los parámetros, hipótesis explícitas y pruebas independientes.
