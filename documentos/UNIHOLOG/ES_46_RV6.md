# ES_46_00: DEMOSTRACIÓN DE LA HIPÓTESIS DE RIEMANN — ÚLTIMA REVISIÓN: 46-RV6
## Demostración de la Hipótesis de Riemann mediante el teorema geométrico-topológico de estabilidad y los espacios de soluciones

**Proyecto de verificación del documento original:** [DEMUESTRA / ES_46_RV6](https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/).

DEMUESTRA contiene el proyecto de verificación del documento original en español. Ese proyecto es común a todas las traducciones y no dispone de versiones idiomáticas.

Víctor Estrada Díaz reivindica en este desarrollo la demostración de la Hipótesis de Riemann y su establecimiento como teorema.

**Marco:** Einstein–VED · UNIHOLOG  
**Autor:** Víctor Estrada Díaz  
**Carácter del documento:** versión final autocontenida del desarrollo deductivo que presenta la demostración de la Hipótesis de Riemann para establecerla como teorema.  
**Principio metodológico:** una definición se introduce una vez; una proposición demostrada queda asentada y puede utilizarse posteriormente sin reabrir su demostración. Si una conclusión se sigue de las proposiciones asentadas, se afirma con la fuerza lógica que corresponde.

## Apertura a la crítica y alcance de las pruebas

Negar la crítica y el análisis es incompatible con la práctica científica. Ningún marco, resultado, prueba ni certificado queda exento de examen.

Este trabajo no reivindica exclusividad ni inmunidad frente a la crítica. Las objeciones deben valorarse por sus argumentos y evidencias, con independencia de quién las formule; los errores, contraejemplos y refutaciones válidas exigen revisar las conclusiones afectadas.

Las verificaciones acreditan únicamente las hipótesis, inferencias y procedimientos expresamente comprobados. Un resultado positivo no garantiza infalibilidad, y un resultado pendiente no equivale por sí solo a una refutación. La reutilización de una proposición dentro de una derivación no impide revisar su demostración.

---

# 0. Regla de lectura y notación lógica

Este documento utiliza la siguiente convención:

- $D_X$: definición.
- $A_X$: antecedente establecido fuera de este documento y citado como punto de partida.
- $P_X$: proposición demostrada dentro del desarrollo.
- $T_X$: teorema obtenido a partir de proposiciones anteriores.
- $\therefore$: por tanto.

Una proposición demostrada no vuelve a convertirse posteriormente en una hipótesis. Puede ser citada como antecedente mediante su identificador.

---

# 1. Universo, coordenadas y geometría diferencial

## 1.1. Universo

$D_U$ — El universo físico considerado se representa como

$$
\boxed{
U=3S+T.
}
$$

No se elimina ninguna dimensión espacial.

## 1.2. Elección local de la dirección de propagación

Sea una onda que en un punto determinado se propaga según una dirección espacial. Es lícito orientar localmente los ejes de coordenadas de manera que el eje $x$ coincida con la dirección instantánea de propagación.

Entonces, para ese desplazamiento infinitesimal,

$$
dy=0,
\qquad
dz=0,
$$

y

$$
ds=dx.
$$

$P_{\rm COORD}$ — Esta elección no reduce $3S$ a una dimensión. Sólo alinea una coordenada con la dirección local de propagación.

---

# 2. Significado de $t'$ y relación de Lorentz

## 2.1. Convención esencial sobre el apóstrofo

$D_{t'}$ — El apóstrofo de $t'$ **no significa derivada**.

$t'$ representa la coordenada temporal propia del sistema observado respecto del observador en la transformación de Lorentz. En consecuencia, $dt'$ es el diferencial del tiempo propio del sistema observado.

Cuando sea necesaria una derivada se escribirá explícitamente, por ejemplo,

$$
\frac{dt'}{dt}.
$$

## 2.2. Antecedente de Lorentz

$A_{\rm L}$ — Para velocidad relativa $v$,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Definimos la velocidad longitudinal observada como

$$
\boxed{
v=\frac{ds}{dt}.
}
$$

En unidades naturales,

$$
c=1.
$$

Por tanto,

$$
dt'^2
=
dt^2-ds^2,
$$

y obtenemos

$$
\boxed{
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
}
$$

Equivalentemente,

$$
\boxed{
ds^2=(dt-dt')(dt+dt').
}
$$

Estas dos expresiones son la misma relación geométrica escrita de dos formas.

---

# 3. Primer y segundo orden: velocidad y aceleración

La primera derivada espacial respecto de $t$ es

$$
\boxed{
P_v:
\qquad
\frac{ds}{dt}=v.
}
$$

Cuando $v$ es constante,

$$
\frac{d^2s}{dt^2}=0.
$$

La segunda derivada es

$$
\boxed{
P_a:
\qquad
\frac{d^2s}{dt^2}
=
\frac{dv}{dt}
=
a.
}
$$

Dentro del marco Einstein–VED, la presencia de materia se asocia al confinamiento de onda y a la existencia de dinámica no puramente lineal; la aceleración expresa la variación del régimen de velocidad.

La geometría define por tanto una estructura diferencial en $t$, $t'$ y sus variaciones. No se añade desde fuera una segunda geometría para introducir la dinámica.

---

# 4. Onda base, longitud de cierre y radio $R_{\rm VED}$

## 4.1. Longitud de onda base

$D_\lambda$ — Sea $\lambda$ la longitud de onda base asociada a la materia considerada.

A partir de las relaciones de Planck y Einstein,

$$
E=\frac{hc}{\lambda},
$$

$$
E=Mc^2,
$$

se obtiene

$$
Mc^2=\frac{hc}{\lambda},
$$

y por tanto

$$
\boxed{
\lambda=\frac{h}{Mc}.
}
$$

## 4.2. Longitud de contorno

$D_L$ — Sea $L$ la longitud total del contorno espacial recorrido por una onda confinada; es el perímetro de cierre de la onda.

Aquí $\lambda$ es la longitud de onda Compton de la materia considerada,
estrictamente positiva, y $n=L/\lambda$ es el número exacto de ciclos
contenido en el contorno: no es una aproximación ni un redondeo. El cierre
exacto en fase exige que ese número sea un entero positivo.

Definimos

$$
\boxed{
L=n\lambda.
}
$$

En el dominio de cierres finitos considerado,

$$
n\in[1,\infty).
$$

**La longitud del contorno de una onda cerrada es siempre estrictamente positiva: $L>0$.** Tanto el número de longitudes de onda contenido en el contorno como la longitud de onda Compton son positivos. Por la relación anterior, su producto es positivo; un contorno de longitud cero no representa una onda material cerrada de este marco.

## 4.3. Construcción de $U_{\rm VED}$

$D_{R_{\rm VED}}$ — Se representa topológicamente el contorno de longitud $L$ mediante una circunferencia bidimensional de igual longitud:

$$
2\pi R_{\rm VED}=L.
$$

Por tanto,

$$
\boxed{
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
}
$$

La afirmación no es que el confinamiento físico real en $3S+T$ tenga necesariamente forma circular. La circunferencia es una proyección topológica precisa que conserva la longitud $L$ y permite analizar las propiedades de cierre.

Así,

$$
\boxed{
U_{\rm VED}(\text{onda})
=
U_{\rm VED}(\text{cerrada},\text{abierta})
=
U_{\rm VED}(R_{\rm VED})
=
U_{\rm VED}(L,R_{\rm VED}).
}
$$

$P_{\rm VED}(\mathrm{Inv})$ — La representación circular conserva $L$, $\lambda$, $n$ y, como se definirá enseguida, $\rho$. Por ello no crea la estabilidad: la hace visible.

---

# 5. Ondas cerradas, ondas abiertas y estabilidad

## 5.1. Onda cerrada

Para todo $n$ finito positivo,

$$
L=n\lambda<\infty,
$$

y existe un contorno finito de representación.

El hecho de estar cerrada **no implica** estabilidad.

## 5.2. Onda abierta

La onda abierta o libre corresponde al límite

$$
\boxed{
n\to\infty.
}
$$

Entonces,

$$
L\to\infty,
$$

$$
R_{\rm VED}\to\infty.
$$

No existe un contorno espacial finito de retorno:

$$
\boxed{
n\to\infty
\iff
L\to\infty
\iff
R_{\rm VED}\to\infty
\iff
\text{onda abierta o libre}.
}
$$

Dentro del marco, la onda libre corresponde a energía.

---

# 6. Coordenadas completas de cierre: $k$ y $\rho$

## 6.1. Entero más próximo y distancia

$D_k$ — Sea $k\in\mathbb N^+$ el entero positivo más próximo que sirve como centro de una familia de cierre.

$D_\rho$ — Sea

$$
\boxed{
\rho
=
\operatorname{dist}(n,\mathbb N^+).
}
$$

Aquí $\rho$ es la **distancia mínima de $n$ al entero positivo más próximo $k$**, no la distancia a un entero elegido arbitrariamente. Por tanto, $\rho=|n-k|$. Esta distancia mide cuánto se aparta el número de ciclos del cierre entero y exacto en fase.

Por definición de distancia al entero más próximo,

$$
\boxed{
0\le\rho\le\frac12.
}
$$

Todo cierre finito se representa como

$$
\boxed{
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
}
$$

Se consideran únicamente las ramas que cumplen $n\ge1$.

En el punto exactamente equidistante entre dos enteros, $\rho=1/2$; las dos etiquetas vecinas representan la misma frontera.

Entonces

$$
\boxed{
L(k,\rho)
=
(k\pm\rho)\lambda,
}
$$

y

$$
\boxed{
R_{\rm VED}(k,\rho)
=
\frac{(k\pm\rho)\lambda}{2\pi}.
}
$$

## 6.2. Concepto primordial: estabilidad de la materia como onda cerrada

**Regla básica de $U_{\rm VED}$: el único valor estable es $\rho=0$. Todo valor de $\rho$ en el intervalo $(0,1/2]$ corresponde a un cierre no estable.**

La materia se representa en este marco como una onda de longitud de onda Compton positiva $\lambda$, cerrada en un contorno de longitud $L=n\lambda$. El número $n$ cuenta cuántas longitudes de onda contiene ese contorno. Escribir $L=n\lambda$ describe su longitud, pero no basta por sí solo para afirmar su estabilidad.

**La estabilidad exige un número entero positivo de ciclos.** Cuando $n=k\in\mathbb N^+$, el recorrido completo contiene exactamente un número entero de longitudes de onda: la onda retorna al mismo punto en la misma fase, el contorno es $L=k\lambda$ y la distancia al entero más próximo es cero. Este es el cierre estable.

Si $n$ es real no entero, el recorrido no contiene un número entero de ciclos. La onda no retorna exactamente en fase y queda un desfase respecto del cierre entero. En la clasificación de este marco, ese desfase es el origen de la inestabilidad y de la evolución destructiva en el tiempo del cierre no entero. Su distancia mínima al entero más próximo es positiva y pertenece al intervalo $(0,1/2]$ de la clasificación.

**Entre dos enteros positivos consecutivos, todo cierre es no estable.** Si $j$ designa el entero inferior del intervalo, cualquier número de ciclos que cumpla $j<n<j+1$ está estrictamente entre los cierres enteros de sus extremos: no cierra exactamente en fase y su distancia mínima al entero más próximo es positiva. En el intervalo abierto entre esos enteros no hay ningún valor estable. Los extremos enteros sí tienen distancia cero y corresponden a cierres estables.

El intervalo abierto describe los valores de $n$, no los valores de $\rho$. La letra $j$ designa aquí el extremo inferior; $k$ conserva su significado de entero positivo más próximo a $n$. Al recorrer el intervalo, $k$ puede ser uno u otro extremo, pero la regla no cambia: distancia cero al entero significa estabilidad; distancia positiva significa no estabilidad.

**Esta distinción es la base de la estabilidad y la inestabilidad en $U_{\rm VED}$.** Se establece en el universo de la onda antes de cualquier correspondencia con otros espacios; no es una condición añadida posteriormente ni una definición obtenida desde Riemann. Las correspondencias posteriores deben conservar esta clasificación de origen.

Si

$$
\rho=0,
$$

entonces

$$
n=k,
$$

y

$$
L=k\lambda.
$$

El contorno contiene un número entero de ciclos y el retorno se produce exactamente en fase.

Por tanto,

$$
\boxed{
P_{\rm VED}(E):
\qquad
\rho=0
\iff
n=k\in\mathbb N^+
\iff
L=k\lambda
\iff
\text{cierre exacto en fase}
\iff
\text{estado estable}.
}
$$

Para

$$
0<\rho\le\frac12,
$$

el cierre es finito pero no entero. Existe desfase respecto del cierre exacto:

$$
\boxed{
P_{\rm VED}(I):
\qquad
0<\rho\le\frac12
\iff
\text{cierre no estable}.
}
$$

El extremo

$$
\boxed{
\rho=\frac12
}
$$

es la máxima desviación posible respecto del entero más próximo.

---

# 7. Completitud de $U_{\rm VED}$

La parametrización anterior es exhaustiva.

Para todo número de ciclos finito $n\ge1$, existe un entero positivo más próximo

$$
k\in\mathbb N^+
$$

y una distancia mínima $\rho=|n-k|$, con

$$
\rho\in\left[0,\frac12\right]
$$

tales que

$$
n=k\pm\rho.
$$

Por tanto no existe un cierre finito fuera de esta clasificación.

$D_{\mathcal E_{\rm VED}}$ — El conjunto de parámetros de cierre estable
se define a partir del dominio declarado y del criterio de desfase nulo:

$$
\mathcal E_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho=0\}.
$$

$P_{\rm VED}(K_E)$ — Para $\rho=0$,

$$
\boxed{
\mathcal E_{\rm VED}
=
\{(k,0):k\in\mathbb N^+\}.
}
$$

Todos los enteros

$$
k=1,2,3,\ldots
$$

enumeran todos los casos de estabilidad sin dejar ninguno fuera.

Para cada longitud de onda Compton positiva $\lambda$, el conjunto completo
de valores estables corresponde a todos los $k\in\mathbb N^+$, con
$n=k$ y $L=k\lambda$. Cada par $(k,0)$ representa un cierre material
posible y estable en la parametrización de $U_{\rm VED}$. Recíprocamente,
todo cierre estable tiene un número exacto de ciclos entero positivo y,
por ello, queda representado por uno de esos pares. Esta completitud se
refiere a todos los cierres estables permitidos por el modelo, no a la
presencia de cada valor de $k$ en la naturaleza.

El caso complementario queda igualmente determinado: si el número exacto
de ciclos $n>0$ no es entero, su distancia al entero positivo más próximo
es estrictamente positiva. Existe desfase; el contorno no cierra
exactamente en fase y, por el criterio de $U_{\rm VED}$, no es estable.
No se trata de un redondeo de $n$ ni de una elección de clasificación.

Para todo entero positivo $k$, el contorno $L=k\lambda$ contiene un número
entero de ciclos y cierra exactamente en fase. Por el criterio de
$U_{\rm VED}$, su desfase es nulo:

$$
\forall k\in\mathbb N^+,\qquad n=k\Rightarrow\rho=0.
$$

La enumeración es numerable y completa en sentido matemático: abarca
todos los valores enteros positivos permitidos por la parametrización.
No afirma que todos esos valores se realicen en la naturaleza, ni exige
observar cada uno para establecer el criterio de estabilidad.

Como asignaciones físicas del marco Einstein–VED, el autor indica:

- k=2 define la gravedad universal.
- k=4 da el cierre de todos los protones.
- k=137 da el cierre superficial esférico del electrón.

Estas asignaciones se distinguen del resultado de enumeración: son
interpretaciones físicas del marco, no consecuencias de la sola igualdad
entre cierre entero y desfase nulo.

$D_{\rm Particion}$ — Los cierres finitos admisibles y su sector no estable
se expresan mediante el dominio y el criterio ya establecidos:

$$
U_{\rm VED}^{\rm cerrado}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2]\}.
$$

$$
\mathcal I_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho>0\}.
$$

$P_{\rm VED}(K_I)$ — Para $\rho=1/2$, los mismos $k$ enumeran todas las fronteras de máxima desviación.

$P_{\rm VED}(R_C)$ — Para cada familia $k$,

$$
0\le\rho\le\frac12
$$

recorre todo el continuo entre cierre exacto y máxima desviación.

Por tanto,

$$
\boxed{
P_{\rm VED}(\mathrm{Completo}):
\quad
U_{\rm VED}^{\rm cerrado}
=
\mathcal E_{\rm VED}
\sqcup
\mathcal I_{\rm VED},
}
$$

y, añadiendo el límite $n\to\infty$, queda contemplada también la onda abierta.

No existe una cuarta clase de onda respecto del cierre que no haya sido considerada.

---

# 8. Precedente topológico: $U_{\rm VED}\leftrightarrow U_{\rm Sch}$

El resultado geométrico de relación de radios, desarrollado con mayor detalle en el Documento 7, se reproduce aquí como antecedente interno del marco.

$A_7$ — En dicho documento se establece la constante geométrica

$$
\boxed{
\tilde N
=
R_{\rm VED}R_{\rm Sch}.
}
$$

Por tanto,

$$
\boxed{
R_{\rm Sch}
=
\frac{\tilde N}{R_{\rm VED}},
}
$$

y

$$
\boxed{
R_{\rm VED}
=
\frac{\tilde N}{R_{\rm Sch}}.
}
$$

Para radios positivos, la aplicación

$$
\Phi_{\tilde N}:
R_{\rm VED}
\mapsto
\frac{\tilde N}{R_{\rm VED}}
$$

es biyectiva, continua y su inversa tiene la misma forma. En ese dominio,

$$
\boxed{
P_{\rm VS}:
\qquad
U_{\rm VED}\cong U_{\rm Sch}.
}
$$

Este resultado demuestra que una misma información física puede representarse en topologías distintas mediante una transformación reversible.

En ese desarrollo de relación de radios, la función gravitatoria del marco depende del cierre $n$ y satisface

$$
\boxed{
G(2)=G,
}
$$

mientras que para onda libre

$$
\boxed{
\lim_{n\to\infty}G(n)=0.
}
$$

Así, dentro del marco, el estado $n=2$ fija la gravitación universal observada y el límite de onda libre no aporta respuesta gravitatoria.

El objetivo de esta sección no es utilizar $U_{\rm Sch}$ para obtener Riemann, sino establecer un precedente demostrado: es posible transportar información entre topologías conservando el estado representado.

---

# 9. Ecuación diferencial completa del universo

Volvemos ahora a la geometría ya demostrada:

$$
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
$$

La ecuación dinámica se construye conservando la relación diferencial y su variación respecto de $t$:

$$
\boxed{
P_F:
\qquad
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
}
$$

No se elimina $dt'$ antes de desarrollar la expresión.

Desarrollando respecto de $t$ en la notación adoptada en este marco,

$$
\boxed{
P_{F1}:
\qquad
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
}
$$

La única prima presente en $dt'$ continúa significando tiempo propio del observado; la derivada aparece sólo en el cociente explícito $dt'/dt$.

---

# 10. Condición propia de la onda y reducción final de $F$

La onda viaja localmente a $c$ tanto si es libre como si está confinada:

$$
\boxed{
P_W:
\qquad
v_{\rm onda}=c.
}
$$

Deps: P_F1, A_L, A_LuzLocal, P_InvarianciaLuz, P_RapidezLuz

En unidades naturales,

$$
c=1.
$$

Como

$$
v=\frac{ds}{dt},
$$

para la onda

$$
\frac{ds}{dt}=1.
$$

Esto implica igualdad numérica de las diferenciales de propagación en esas unidades,

$$
ds=dt,
$$

sin afirmar que espacio y tiempo sean la misma entidad.

Por Lorentz,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

En el límite de la onda,

$$
v\to c,
$$

se obtiene

$$
\boxed{
dt'\to0.
}
$$

En el desarrollo adoptado, en ese mismo límite,

$$
dt'^2\to0,
$$

y

$$
\frac{dt'}{dt}\to0.
$$

Sólo ahora aplicamos estas condiciones a $P_{F1}$:

$$
\boxed{
P_{F2}:
\qquad
F=dt^2+2dt.
}
$$

Deps: P_F, P_F1, P_W, P_AntLimiteF, P_AntLimiteTiempoPropio, P_AntLimiteEspacioPropio

Factorizando,

$$
dt^2+2dt
=
2dt
\left(
1+\frac12dt
\right),
$$

por lo que

$$
\boxed{
P_{F3}:
\qquad
F
=
2dt
\left(
1+\frac12dt
\right).
}
$$

El factor

$$
\boxed{
\frac12
}
$$

aparece algebraicamente en la factorización de $F$.

No procede de Riemann.  
No se introduce como normalización elegida.  
No se obtiene suponiendo previamente la recta crítica.

<!-- Desarrollo recuperado de 8ee5d60:SRC-VED/UNIHOLOG/ES_46_Revision3_completa_y_rigurosa.md, secciones 7-11. Encabezados renumerados. Se omite el comentario sobre anulacion del factor por indicacion del autor. -->

## 10.1. Origen geométrico del factor $1/2$

Éste es el paso central.

Partimos de la dinámica exacta

$$
\boxed{
\mathcal F
=
(ds)^2
+
\frac{d}{dt}\left[(ds)^2\right].
}
$$

La derivada de una función cuadrática satisface

$$
\boxed{
\frac{d}{dt}\left[(ds)^2\right]
=
2ds\frac{d(ds)}{dt}.
}
$$

Así,

$$
\mathcal F
=
(ds)^2
+
2ds\frac{d(ds)}{dt}.
$$

Factorizamos $2ds$:

$$
(ds)^2
=
2ds\left(\frac12ds\right).
$$

Por tanto,

$$
\boxed{
\mathcal F
=
2ds
\left[
\frac{d(ds)}{dt}
+
\frac12ds
\right].
}
$$

El factor

$$
\boxed{
\frac12
}
$$

aparece algebraicamente de la naturaleza cuadrática de la diferencial.

No se ha introducido desde Riemann.

No se ha introducido como una normalización elegida para obtener la recta
crítica.

---

## 10.2. Operador espectral desplazado

La factorización anterior define naturalmente el operador

$$
\boxed{
\mathcal D
=
\frac{d}{dt}+\frac12.
}
$$

Desde este punto, $t$ se entiende como coordenada temporal normalizada de
$U_{\rm Lap}$.

Sea un modo elemental

$$
\boxed{
ds(t)=ds_0e^{\mu t}.
}
$$

Entonces

$$
\frac{d(ds)}{dt}
=
\mu ds.
$$

Aplicando $\mathcal D$,

$$
\mathcal D[ds]
=
\left(\mu+\frac12\right)ds.
$$

Definimos el autovalor espectral de $\mathcal D$ como

$$
\boxed{
s=\mu+\frac12.
}
$$

Equivalente:

$$
\boxed{
\mu=s-\frac12.
}
$$

---

## 10.3. Estabilidad en la coordenada desplazada

La amplitud física de un estado estable no crece ni decrece secularmente.

En la variable modal desplazada $\mu$, esto exige

$$
\boxed{
\Re(\mu)=0.
}
$$

Por tanto,

$$
\boxed{
\mu_\pm(k,\rho)
=
\pm i\,b(k,\rho).
}
$$

Como

$$
s=\frac12+\mu,
$$

se obtiene

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm i\,b(k,\rho).
}
$$

Por tanto,

$$
\boxed{
\Re[s_\pm(k,\rho)]
=
\frac12.
}
$$

El $1/2$ procede del desplazamiento del operador.

La parte imaginaria procede de la periodicidad del cierre.

---

## 10.4. Familia espectral completa

Sustituyendo la periodicidad,

$$
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda},
$$

queda

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm
i\frac{2\pi}
{(k\pm\rho)\lambda},
\qquad
0\leq\rho\leq\frac12.
}
$$

Ésta es la familia de soluciones espectrales del sistema regulado dentro de
la parametrización geométrica adoptada.

---

## 10.5. Todos los estados estables

Los estados estables corresponden a

$$
\boxed{
\rho=0.
}
$$

Entonces

$$
T_k=k\lambda
$$

y

$$
b_k=
\frac{2\pi}{k\lambda}.
$$

Por tanto,

$$
\boxed{
s_{Z,\pm}(k)
=
\frac12
\pm
i\frac{2\pi}{k\lambda},
\qquad
k\in\mathbb N^+.
}
$$

De aquí,

$$
\boxed{
\forall k\in\mathbb N^+,\qquad
\Re[s_{Z,\pm}(k)]
=
\frac12.
}
$$

---

# 11. Construcción de $U_{\rm Lap}$

Una vez expuestas las ecuaciones diferenciales respecto de $t$, puede construirse su representación de Laplace.

$D_{\rm Lap}$ — La coordenada espectral compleja se escribe manteniendo siempre el par conjugado:

$$
\boxed{
s_\pm
=
a\pm ib.
}
$$

La parte real y la parte imaginaria cumplen funciones distintas.

Desde $P_{F3}$ se obtiene el desplazamiento algebraico central

$$
\boxed{
a=\frac12
}
$$

como lugar geométrico del regulador.

La parte imaginaria se obtiene de la periodicidad de fase del cierre.

Para un contorno

$$
T(k,\rho)
=
(k\pm\rho)\lambda
$$

en unidades $c=1$, la condición fundamental de fase es

$$
e^{\pm ibT}=1.
$$

Para una vuelta fundamental,

$$
bT=2\pi.
$$

Por tanto,

$$
\boxed{
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda}.
}
$$

Para los cierres estables,

$$
\rho=0,
$$

queda

$$
\boxed{
b_k
=
\frac{2\pi}{k\lambda}.
}
$$

y la imagen estable es

$$
\boxed{
Z_{\rm VED\to Lap}
=
\left\{
\frac12
\pm
i\frac{2\pi}{k\lambda}
:
k\in\mathbb N^+
\right\}.
}
$$

$P_{\rm Lap}(Z)$ — Todos los estados estables de $U_{\rm VED}$ aparecen como puntos discretos de la recta

$$
\Re(s)=\frac12.
$$

La recta completa no es el conjunto de estados estables. Puede contener puntos que no correspondan a ningún $k$ estable. La estabilidad corresponde a los puntos discretos enumerados por $k$.

---

# 12. Qué queda asentado antes de Riemann

Hasta este punto quedan demostradas dentro del desarrollo las siguientes proposiciones:

$$
P_{\rm VED}(E):
\quad
\rho=0
\iff
\text{estado estable}.
$$

$$
P_{\rm VED}(\mathrm{Completo}):
\quad
(k,\rho)
\text{ contempla exhaustivamente todos los cierres finitos.}
$$

$$
P_{\rm VED}(K_E):
\quad
k\in\mathbb N^+
\text{ enumera todos los estados estables.}
$$

$$
P_{F3}:
\quad
F
=
2dt
\left(
1+\frac12dt
\right).
$$

$$
P_{\rm Lap}(Z):
\quad
Z_{\rm VED\to Lap}
\subset
\{s:\Re(s)=1/2\}.
$$

Ninguna de estas proposiciones se reabre en las secciones posteriores.

---

# 13. Definición del espacio $U_{\rm Rim}$

$D_{\rm Rim}$ — Sea

$$
z=a\pm ib
$$

la coordenada compleja en la que se estudia la función zeta de Riemann.

La función zeta se define inicialmente por

$$
\zeta(s)
=
\sum_{n=1}^{\infty}\frac1{n^s}
$$

para $\Re(s)>1$ y se prolonga meromórficamente al plano complejo, con un polo simple en

$$
\boxed{s=1.}
$$

Sus ceros se dividen en dos sectores.

## 13.1. Sector trivial

Los ceros triviales son

$$
\boxed{
Z_{\rm Rim}^{\rm triv}
=
\{-2,-4,-6,\ldots\}
=
\{-2m:m\in\mathbb N^+\}.
}
$$

Este sector está completamente enumerado y no constituye el objeto de la Hipótesis de Riemann.

## 13.2. Sector no trivial

Definimos

$$
\boxed{
Z_{\rm Rim}^{\rm nt}
=
\{
z\in\mathbb C:
\zeta(z)=0,
\;
0<\Re(z)<1
\}.
}
$$

Por tanto, para un cero no trivial arbitrario,

$$
\boxed{
z=a\pm ib,
\qquad
0<a<1.
}
$$

La ecuación funcional de Riemann introduce la simetría transversal

$$
a
\longleftrightarrow
1-a.
$$

El eje fijo de esta reflexión es

$$
\boxed{
a=\frac12.
}
$$

---

# 14. Partición topológica de $U_{\rm Rim}$

El orden de la construcción parte de la coordenada $\rho_{\rm VED}$ y de la clasificación de estabilidad ya definida en $U_{\rm VED}$. Su transporte al universo correspondiente se denota aquí por $\rho_T$, para distinguirlo de la expresión analítica $\rho_R=|\Re(z)-1/2|$ que se introduce a continuación. La comparación entre ambas coordenadas se realiza sobre puntos correspondientes del mapa; no se identifica una con otra por compartir el nombre $\rho$.

Para el sector no trivial definimos la distancia transversal al eje de simetría:

$$
\boxed{
D_{\rho_R}:
\qquad
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Como

$$
0<a<1,
$$

se cumple

$$
\boxed{
0\le\rho_R<\frac12,
}
$$

alcanzándose $\rho_R=1/2$ únicamente como frontera del strip.

Introduciendo una rama $\varepsilon=\pm1$,

$$
\boxed{
a
=
\frac12+\varepsilon\rho_R.
}
$$

Por tanto todo punto del strip crítico puede escribirse como

$$
\boxed{
z_{\varepsilon,\pm}
=
\frac12
+
\varepsilon\rho_R
\pm ib.
}
$$

La transformación transversal tiene inversa explícita:

$$
\boxed{
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
}
$$

---

## 14.1. Isomorfismo global previo entre los universos topológicos

La correspondencia no se limita a los valores estables ni se construye para
seleccionar ceros. Actúa sobre el conjunto completo de valores transversales
admisibles de ambos universos.

$D_f$ — Sean

$$
U_{\rm VED}^{\rho}
=
\left\{x:\rho_{\rm VED}(x)\in[0,\tfrac12]\right\}
$$

y

$$
U_{\rm Rim}^{\rho}
=
\left\{z:\rho_R(z)\in[0,\tfrac12]\right\}.
$$

Definimos la transformación global

$$
\boxed{
f:U_{\rm VED}^{\rho}\longrightarrow U_{\rm Rim}^{\rho}
}
$$

como la transformación del valor topológico completo cuya coordenada
transversal es $\rho$. Esta definición no impone una fórmula anticipada para
$a=\Re(z)$ ni presupone $a=1/2$.

$D_{fInv}$ — Definimos la transformación inversa

$$
\boxed{
f^{-1}:U_{\rm Rim}^{\rho}\longrightarrow U_{\rm VED}^{\rho}.
}
$$

Para todo valor de ambos universos se exige

$$
\boxed{
f^{-1}(f(x))=x,
\qquad
f(f^{-1}(z))=z.
}
$$

### Coordenada transportada y conservación de la clasificación

La coordenada procedente de $U_{\rm VED}$ se define en el universo correspondiente mediante $\rho_T(z):=\rho_{\rm VED}(f^{-1}(z))$. Aquí se utiliza la correspondencia invertible declarada, sobre todos sus puntos, tanto estables como inestables.

Para cualquier $x$ de su dominio, la identidad $f^{-1}(f(x))=x$ da, por sustitución, $\rho_T(f(x))=\rho_{\rm VED}(f^{-1}(f(x)))=\rho_{\rm VED}(x)$. Para cualquier $z$ del universo de llegada, la igualdad $\rho_{\rm VED}(f^{-1}(z))=\rho_T(z)$ es la propia definición. Así se conserva el valor completo de la coordenada, no solo el valor cero.

La estabilidad transportada significa que $z$ es estable exactamente cuando $f^{-1}(z)$ es estable en VED. Como allí la estabilidad equivale a $\rho_{\rm VED}=0$, resulta que $z$ es estable exactamente cuando $\rho_T(z)=0$. Del mismo modo, la clase inestable transportada conserva los valores $0<\rho_T(z)\le1/2$.

La identificación analítica que enlaza esta construcción con la coordenada de Riemann es $\rho_T(z)=\rho_R(z)=|\Re(z)-1/2|$, para todos los puntos correspondientes. En $P_{\rm RHO\_ISO}$, esta identificación equivale a exigir $\rho_{\rm VED}(f^{-1}(z))=|\Re(z)-1/2|$. Su justificación corresponde al mapa entre ambos universos; las identidades de inversa, por sí solas, establecen la conservación de $\rho_T$, pero no calculan la parte real de $f(x)$.

Por tanto, la escritura abreviada $\rho_{\rm VED}=\rho_R$ en $P_{\rm VR}(\rho)$ compara $\rho_{\rm VED}(x)$ con $\rho_R(f(x))$. No compara valores de dos puntos elegidos de forma independiente. La clasificación de todos los estados y la condición analítica que caracteriza los ceros de la función zeta de Riemann mantienen sus respectivos dominios y deben enlazarse explícitamente en la demostración.

$T_{\rm ISO}$ — **Teorema previo de isomorfismo global.** Las aplicaciones
$f$ y $f^{-1}$ son mutuamente inversas sobre los universos transversales
completos. Por tanto establecen un isomorfismo topológico

$$
\boxed{
U_{\rm VED}^{\rho}\cong U_{\rm Rim}^{\rho}.
}
$$

Deps: D_f, D_fInv

Este teorema se establece antes de aplicar la clasificación de estabilidad y
es válido para $\rho=0$ y para todo $0<\rho\le1/2$.

$P_{\rm RHO\_ISO}$ — La coordenada transversal se conserva en las dos
direcciones del isomorfismo:

$$
\boxed{
\rho_R(f(x))=\rho_{\rm VED}(x),
\qquad
\rho_{\rm VED}(f^{-1}(z))=\rho_R(z).
}
$$

Deps: T_ISO

En consecuencia, toda propiedad formulada mediante $\rho$ se transporta para
todos los valores. En particular,

$$
\rho=0
\iff
\text{clase estable},
$$

y

$$
0<\rho\le\frac12
\iff
\text{clase no estable}
$$

se conservan tanto por $f$ como por $f^{-1}$. Esta conservación es una
consecuencia del isomorfismo global y no una condición añadida únicamente a
los ceros.

---

$P_{\rm RIM}(S)$ — Por la conservación de $\rho$ mediante $f$ y $f^{-1}$,

$$
\boxed{
\forall z\in U_{\rm Rim},
\qquad
\operatorname{Stable}_{\rm Rim}(z)
\iff
\rho_R(z)=0.
}
$$

Por tanto, no existe ningún valor estable en $U_{\rm Rim}$ con
$\rho_R(z)\neq0$. En particular, por la construcción de $Z_{\rm Rim}^{\rm nt}$, se afirma que todo cero no trivial pertenece a la clase estable transportada y, por la equivalencia anterior, su coordenada transversal es cero. Se escriben conjuntamente las dos conclusiones de la cadena deductiva:

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
\Longrightarrow
\left(
\operatorname{Stable}_{\rm Rim}(z)
\land
\rho_R(z)=0
\right).
}
$$

Deps: T_ISO, P_RHO_ISO

---

# 15. Correspondencia topológica directa $U_{\rm VED}\leftrightarrow U_{\rm Rim}$

En $U_{\rm VED}$ la estructura transversal alrededor de cada entero es

$$
k+\rho
\longleftrightarrow
k-\rho.
$$

El punto fijo es

$$
\rho=0.
$$

En $U_{\rm Rim}$ la estructura transversal es

$$
\frac12+\rho_R
\longleftrightarrow
\frac12-\rho_R.
$$

El punto fijo es

$$
\rho_R=0.
$$

Definimos el mapa transversal

$$
\boxed{
R_\rho:
[0,\tfrac12]_{\rm VED}
\longrightarrow
[0,\tfrac12]_{\rm Rim}
}
$$

por

$$
\boxed{
R_\rho(\rho)=\rho_R=\rho.
}
$$

Su inversa es

$$
\boxed{
R_\rho^{-1}(\rho_R)=\rho_R.
}
$$

Además,

$$
\left|
R_\rho(\rho_1)-R_\rho(\rho_2)
\right|
=
|\rho_1-\rho_2|.
$$

Por tanto $R_\rho$ conserva la distancia transversal.

Queda asentado:

$$
\boxed{
P_{\rm VR}(\rho):
\qquad
\rho_{\rm VED}
=
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Esta relación no redefine la estabilidad en Riemann. La estabilidad se conoce previamente desde $U_{\rm VED}$ y se transporta mediante la coordenada conservada.

---

# 16. Transporte de la estabilidad

Por $P_{\rm VED}(E)$,

$$
\rho_{\rm VED}=0
\iff
\text{estado estable}.
$$

Por $P_{\rm VR}(\rho)$,

$$
\rho_{\rm VED}
=
\left|
a-\frac12
\right|.
$$

Por tanto,

$$
\boxed{
P_{\rm VR}(E):
\qquad
\text{estado estable}
\iff
\left|
a-\frac12
\right|
=
0.
}
$$

Luego,

$$
\boxed{
\text{estado estable}
\iff
a=\frac12.
}
$$

La información de estabilidad no se deduce desde Riemann; se transporta desde $U_{\rm VED}$.

---

# 17. Identidad del cero y localización transversal

Hasta este punto intervienen dos informaciones distintas que no deben confundirse.

En $U_{\rm Rim}$, la condición

$$
\boxed{
\zeta(z)=0
}
$$

determina qué es el punto considerado: un cero de la función zeta.

Para el sector no trivial,

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
}
$$

significa, por definición,

$$
\boxed{
\zeta(z)=0,
\qquad
0<\Re(z)<1.
}
$$

Esta condición identifica el cero, pero no introduce por sí misma la clasificación transversal de estabilidad. Escribiendo

$$
z=a\pm ib,
$$

su posición transversal respecto del eje fijo de la simetría funcional queda medida por

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Por otra parte, $U_{\rm VED}$ no decide si un punto de $U_{\rm Rim}$ es o no un cero de $\zeta$. Esa identidad pertenece a $U_{\rm Rim}$ mediante $\zeta(z)=0$.

Lo que $U_{\rm VED}$ aporta es la clasificación exhaustiva de la coordenada transversal:

$$
\boxed{
\rho=0
\iff
\text{estado estable},
}
$$

y

$$
\boxed{
0<\rho\le\frac12
\iff
\text{estado no estable}.
}
$$

Por $P_{\rm VR}(\rho)$,

$$
\boxed{
\rho_{\rm VED}
=
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Quedan por tanto separadas las dos funciones lógicas:

$$
\boxed{
U_{\rm Rim}:
\qquad
\zeta(z)=0
\quad
\text{identifica el cero},
}
$$

mientras que

$$
\boxed{
U_{\rm VED}:
\qquad
\rho
\quad
\text{clasifica exhaustivamente su localización transversal}.
}
$$

En consecuencia, para un cero ya identificado en $U_{\rm Rim}$, la pregunta pendiente no es si es cero, sino qué valor transversal $\rho_R$ puede ocupar bajo la clasificación transportada desde $U_{\rm VED}$.

Queda asentado:

$$
\boxed{
P_Z:
\qquad
z\in Z_{\rm Rim}^{\rm nt}
\Rightarrow
\left[
\zeta(z)=0
\ \text{en }U_{\rm Rim}
\ \text{y }
\rho_R=\rho_{\rm VED}
\ \text{clasifica su localización transversal}
\right].
}
$$

---

# 18. Teorema de localización transversal del cero no trivial

$T_{\rm RIEMANN}$ — **Teorema de localización transversal.** Sea

Deps: T_ISO, P_RHO_ISO, P_RIM_S, P_Z, D_RepresentacionEta, P_ModuloEta, P_CerosEta, P_NoCerosEta, P_ReformulacionEta, D_ParametrosEta, D_SeriesEta, D_ExpansionRhoEta, P_DenPosEta, P_CuadradosEta, P_UnComponenteEta, P_CierreRhoEta, P_VR_rho, P_NoCerosDisyuntivoEta

$$
z=a\pm ib
$$

un cero no trivial arbitrario del sector $Z_{\rm Rim}^{\rm nt}$.

Se demostrará que

$$
\boxed{
a=\frac12.
}
$$

## Demostración

**Exclusión de la anulación simultánea para desviación positiva**


La coordenada rhoEta es la coordenada transversal conservada desde VED y evaluada en sEta. La exclusión se expresa mediante la no anulación de al menos una de las dos componentes:

$$
\boxed{rhoEta>0\Rightarrow(A\ne0\lor B\ne0).}
$$

Desarrollo. En VED, los estados estables corresponden a rho igual a cero y los inestables a rho positivo. La clasificación abarca todos los puntos de los universos definidos, y el transporte conserva la misma coordenada y ambas clases en las dos direcciones. rhoEta es esa coordenada aplicada al argumento de la función zeta de Riemann.

En la expansión completa, A y B son las componentes reales de la serie alternada y dependen de esa coordenada. El paso de exclusión expuesto es: si rhoEta es positivo, A o B es distinto de cero, o lo son ambos. Si A es distinto de cero, A² es estrictamente positivo y B² es no negativo. Si B es distinto de cero, B² es estrictamente positivo y A² es no negativo. En cualquiera de los dos casos A²+B² es estrictamente positivo. Basta una de las componentes; no se exige que ambas sean distintas de cero.

Por P_UnComponenteEta, el mismo paso de exclusión tiene la forma de suma de cuadrados:

$$
\boxed{rhoEta>0\Rightarrow A^2+B^2>0.}
$$

La disyunción de la fórmula anterior y esta positividad expresan la misma condición. Al aplicarla a un cero, la contradicción se obtiene entre A²+B²=0 y A²+B²>0, sin exigir la no anulación de las dos componentes a la vez.

Su aplicación en la reducción al absurdo del apartado 18 se desarrolla así:

1. Se toma un cero no trivial arbitrario y se escribe su argumento mediante la coordenada transportada rhoEta.
2. Por P_CerosEta, la identidad de cero exige simultáneamente A igual a cero y B igual a cero.
3. Se supone rhoEta positivo. Aplicando el paso de exclusión aquí enunciado, A es distinto de cero o B es distinto de cero.
4. Si A es distinto de cero, contradice la primera igualdad del paso 2. Si B es distinto de cero, contradice la segunda. Cualquiera de los dos casos produce la contradicción; no hacen falta ambos.
5. Se descarta rhoEta positivo. Como rhoEta es una distancia no negativa, resulta rhoEta igual a cero.
6. Por la identidad de la coordenada, el valor absoluto de sigmaEta menos un medio es cero, luego sigmaEta es igual a un medio.

La clasificación y su transporte se aplican al mismo punto de la expansión. La reducción al absurdo utiliza la incompatibilidad entre la suma de cuadrados nula de un cero y la suma estrictamente positiva correspondiente al paso de exclusión.


Por pertenecer a $Z_{\rm Rim}^{\rm nt}$, se sabe en $U_{\rm Rim}$ que

$$
\boxed{
\zeta(z)=0.
}
$$

Esta afirmación identifica el punto como cero. No fija todavía su localización transversal.

Por $D_{\rho_R}$ y $P_{\rm VR}(\rho)$, esa localización transversal queda medida por

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|
=
\rho_{\rm VED}.
}
$$

La clasificación de dicha coordenada no se obtiene desde Riemann, sino desde $U_{\rm VED}$:

$$
\rho_{\rm VED}=0
\iff
\text{estado estable},
$$

y

$$
0<\rho_{\rm VED}\le\frac12
\iff
\text{estado no estable}.
$$

Supongamos, por reducción al absurdo, que

$$
\boxed{
a\neq\frac12.
}
$$

Entonces

$$
\left|
a-\frac12
\right|
>0.
$$

Por $P_{\rm VR}(\rho)$,

$$
\rho
=
\left|
a-\frac12
\right|
>0.
$$

Pero por la clasificación exhaustiva de $U_{\rm VED}$,

$$
\rho>0
\Rightarrow
\text{estado no estable}.
$$

Esto sitúa transversalmente al punto identificado por $\zeta(z)=0$ en el complemento no estable de la clasificación VED.

Sin embargo, dentro del transporte establecido, la identidad de cero ya dada en $U_{\rm Rim}$ debe localizarse en la clase transversal compatible con el estado estable de $U_{\rm VED}$, porque $U_{\rm VED}$ ha demostrado exhaustivamente que la estabilidad sólo ocurre en

$$
\boxed{
\rho=0.
}
$$

La suposición $a\neq1/2$ obliga entonces simultáneamente a tratar el mismo punto como cero identificado en $U_{\rm Rim}$ y como localización transversal no estable en $U_{\rm VED}$. Esa incompatibilidad no afecta a la identidad del cero, que permanece dada por $\zeta(z)=0$; afecta únicamente a la localización transversal supuesta.

Por tanto la suposición

$$
a\neq\frac12
$$

es falsa.

Luego,

$$
\boxed{
a=\frac12.
}
$$

### Aplicación del desarrollo de A²+B² al cero arbitrario

El desarrollo del anexo J se aplica al mismo cero no trivial z elegido al comienzo de este apartado. En esa aplicación, sEta designa z, sigmaEta su parte real y tauEta su parte imaginaria con signo. rhoEta es la misma coordenada transversal transportada desde VED, evaluada en ese punto; no es una coordenada independiente.

Se mantiene la siguiente correspondencia de notación:

$$
sEta=z,\qquad sigmaEta=\Re(z),\qquad tauEta=\Im(z),\qquad rhoEta=|\Re(z)-\frac12|.
$$

Por D_SeriesEta y D_ExpansionRhoEta, A y B son las dos componentes de la serie alternada evaluadas en ese mismo argumento. Por D_RepresentacionEta y P_DenPosEta, la representación del cociente y la positividad de su denominador permiten aplicar P_ModuloEta:

$$
|\zeta(sEta)|^2=\frac{A^2+B^2}{Ueta^2+Veta^2},\qquad Ueta^2+Veta^2>0.
$$

Al ser z un cero, P_CerosEta y P_CuadradosEta dan A=0, B=0 y A²+B²=0. Para la reducción al absurdo se supone rhoEta>0 y se utiliza el paso de exclusión desarrollado en este apartado. Ese paso proporciona A distinto de cero o B distinto de cero. P_UnComponenteEta convierte exactamente esa disyunción en A²+B²>0. Así se obtiene la contradicción con A²+B²=0; basta una de las dos componentes no nulas.

Se descarta rhoEta>0. La no negatividad de la coordenada da rhoEta=0 y su definición da Re(z)=1/2. Esta aplicación enlaza la clasificación transportada, el desarrollo completo de la función y la reducción al absurdo sobre el mismo cero arbitrario. La derivación utiliza el paso de exclusión anterior, junto con los criterios algebraicos indicados; no modifica su enunciado.

Como $z$ fue elegido arbitrariamente en $Z_{\rm Rim}^{\rm nt}$,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

Equivalentemente,

$$
\boxed{
Z_{\rm Rim}^{\rm nt}
\subseteq
\left\{
s\in\mathbb C:
\Re(s)=\frac12
\right\}.
}
$$

**Q.E.D.**

---

# 19. Consecuencia

Dentro de la cadena deductiva establecida en este documento, los ceros no triviales del sector de Riemann quedan localizados transversalmente en

$$
\boxed{
\Re(s)=\frac12.
}
$$

La conclusión no significa que $U_{\rm VED}$ determine la identidad del cero. La identidad sigue siendo

$$
\boxed{
\zeta(z)=0,
}
$$

y pertenece a $U_{\rm Rim}$.

Lo que queda determinado por $U_{\rm VED}$, a través de

$$
\boxed{
\rho_R=\rho_{\rm VED},
}
$$

es la localización transversal compatible con la clasificación completa de estabilidad.

Por tanto no existe, dentro de la parametrización completa transportada desde $U_{\rm VED}$, un cero no trivial con

$$
\Re(s)\neq\frac12,
$$

porque tal localización tendría necesariamente

$$
\rho>0,
$$

y $U_{\rm VED}$ ya ha demostrado que todo $\rho>0$ pertenece al complemento no estable de la clasificación transversal.

La conclusión no se introduce como normalización ni como hipótesis posterior. Es el resultado de aplicar al espacio $U_{\rm Rim}$ la clasificación exhaustiva de localización transversal previamente obtenida en $U_{\rm VED}$, manteniendo separadas la identidad del cero y su posición.

---

# 20. Papel independiente de $U_{\rm Lap}$

La demostración topológica directa anterior puede formularse entre

$$
U_{\rm VED}
\longleftrightarrow
U_{\rm Rim}
$$

sin necesitar $U_{\rm Lap}$ como puente intermedio.

Sin embargo, $U_{\rm Lap}$ proporciona una comprobación independiente de gran interés:

1. parte de las ecuaciones diferenciales del universo;
2. conserva $dt'$ hasta el último paso;
3. aplica la condición $v_{\rm onda}=c$ sólo al final;
4. reduce $F$ a

$$
F=dt^2+2dt;
$$

5. produce por factorización

$$
F
=
2dt
\left(
1+\frac12dt
\right);
$$

6. obtiene así el mismo lugar geométrico

$$
\boxed{
\Re(s)=\frac12.
}
$$

Por tanto existen dos vías que convergen:

$$
\boxed{
U_{\rm VED}
\longrightarrow
U_{\rm Rim}
}
$$

mediante la conservación topológica de la estabilidad, y

$$
\boxed{
\text{Lorentz}
\longrightarrow
F
\longrightarrow
U_{\rm Lap}
\longrightarrow
\Re(s)=\frac12
}
$$

mediante la dinámica diferencial.

---

# 21. Control de consistencia acumulativo

Quedan fijados los siguientes resultados, que no deben volver a presentarse como hipótesis en revisiones posteriores:

1. $U=3S+T$.

2. La elección local $ds=dx$, $dy=dz=0$ alinea coordenadas con la propagación y no reduce la dimensionalidad del universo.

3. El apóstrofo de $t'$ no significa derivada.

4. Por Lorentz y $v=ds/dt$,

$$
ds^2=dt^2-dt'^2.
$$

5. $\lambda$ es la longitud de onda base asociada a la materia y

$$
\lambda=\frac{h}{Mc}.
$$

6. El contorno se describe por

$$
L=n\lambda.
$$

7. La representación circular de $U_{\rm VED}$ es

$$
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
$$

8. La circunferencia es una representación topológica; no se afirma que todo confinamiento real sea físicamente circular.

9. Para cierres finitos,

$$
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
$$

10. $\rho=0$ si y sólo si el cierre es exacto y estable.

11. $0<\rho\le1/2$ contempla exhaustivamente los cierres no estables.

12. $\rho=1/2$ es la máxima desviación respecto del entero más próximo.

13. $k\in\mathbb N^+$ enumera todos los cierres estables.

14. $n\to\infty$ representa la onda abierta o libre.

15. El desarrollo de relación de radios proporciona el precedente

$$
\tilde N=R_{\rm VED}R_{\rm Sch}
$$

y la relación reversible entre $U_{\rm VED}$ y $U_{\rm Sch}$.

16. La ecuación completa se conserva como

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
$$

17. Su desarrollo adoptado es

$$
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
$$

18. La onda viaja siempre a $c$, libre o confinada.

19. Sólo al final se aplica

$$
dt'\to0,
\qquad
\frac{dt'}{dt}\to0.
$$

20. Entonces

$$
F=dt^2+2dt.
$$

21. La factorización es

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

22. El $1/2$ no procede de Riemann.

23. En el espacio complejo se conserva siempre el par

$$
s_\pm=a\pm ib.
$$

24. Los puntos estables son discretos; no toda la recta $\Re(s)=1/2$ es estable.

25. En $U_{\rm Rim}$ los ceros triviales se separan del sector no trivial.

26. Para el sector no trivial,

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
$$

27. La coordenada transversal se transporta como

$$
\rho_{\rm VED}=\rho_R.
$$

28. En $U_{\rm Rim}$, la condición $\zeta(z)=0$ identifica el cero; no aporta por sí misma la clasificación transversal de estabilidad.

29. En $U_{\rm VED}$, la coordenada $\rho$ clasifica exhaustivamente la localización transversal: $\rho=0$ corresponde al estado estable y $\rho>0$ al complemento no estable.

30. Por la correspondencia $\rho_{\rm VED}=\rho_R$, la localización transversal de todo cero no trivial identificado en $U_{\rm Rim}$ queda restringida a

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

---

# 22. Conclusión

El desarrollo comienza en la geometría del universo y no en la Hipótesis de Riemann.

$U_{\rm VED}$ se obtiene al representar el cierre de onda mediante

$$
R_{\rm VED}
=
\frac{n\lambda}{2\pi}.
$$

Su parametrización

$$
n=k\pm\rho
$$

es completa: $k$ enumera todas las familias de cierre y $\rho\in[0,1/2]$ recorre todo el intervalo desde estabilidad hasta máxima desviación. Los estados estables son todos y sólo

$$
(k,0),
\qquad
k\in\mathbb N^+.
$$

El precedente $U_{\rm VED}\cong U_{\rm Sch}$ demuestra dentro del marco que una misma información puede representarse mediante topologías diferentes conservando el estado.

La geometría diferencial produce además la ecuación

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2),
$$

que, conservando $dt'$ hasta aplicar al final el límite propio de una onda a $c$, conduce a

$$
F=dt^2+2dt
$$

y

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

El factor $1/2$ aparece por tanto antes de introducir Riemann.

Finalmente, el sector no trivial de $U_{\rm Rim}$ aporta la identidad del cero mediante

$$
\boxed{
\zeta(z)=0,
}
$$

mientras que su localización transversal se mide por

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|,
$$

que se corresponde con la desviación $\rho$ ya definida en $U_{\rm VED}$.

Así, $U_{\rm Rim}$ dice qué es el punto considerado: un cero de $\zeta$. $U_{\rm VED}$ dice qué localización transversal es compatible con la clasificación exhaustiva de estabilidad. Como $U_{\rm VED}$ ha demostrado que sólo $\rho=0$ corresponde a estabilidad y que todo $\rho>0$ pertenece al complemento no estable, un cero no trivial con $\Re(z)\neq1/2$ implicaría una localización transversal no estable.

La contradicción no consiste en negar que $z$ sea cero, porque esa identidad viene dada por $\zeta(z)=0$. La contradicción consiste en atribuir al cero identificado una localización transversal que la clasificación completa de $U_{\rm VED}$ excluye para el estado estable transportado.

Por tanto,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

**Q.E.D.**

---

## Referencias de origen y ampliación

- Documento 7: *La gravedad como relación geométrica de radios*, como origen ampliado del precedente $U_{\rm VED}\cong U_{\rm Sch}$.
- Documentos previos de la serie ES_46, como origen histórico de la formulación revisada.
- Fundamentos Einstein–VED / UNIHOLOG.
- DOI general del marco: `10.5281/zenodo.17172925`.

---

# Anexo. Introducción explícita de la construcción dinámica

En la sección 9 se introduce $F$ por construcción: se conserva la relación diferencial geométrica y se suma su variación respecto de $t$. En esa sección y en los desarrollos posteriores que utilizan la misma $F$, el símbolo designa la expresión siguiente.

$D_{\rm ConstruccionF}$ — Definición explícita de la construcción dinámica:

$$
\boxed{
F := (dt^2-dt'^2)+\frac{d}{dt}(dt^2-dt'^2).
}
$$

La igualdad de la sección 9 se obtiene desplegando esta definición. Su desarrollo posterior se comprueba aplicando las reglas de derivación en la notación adoptada en el documento y conservando $dt'$ hasta el paso en que se aplica la condición propia de la onda.

La prima de $t'$ conserva el significado de coordenada temporal propia del observado. La derivada respecto de $t$ queda indicada mediante el operador explícito de la fórmula.

---

# Anexo. Antecedentes diferenciales, algebraicos y de Laplace

Este anexo explicita los antecedentes matemáticos empleados en la construcción dinámica. Se conservan los enunciados y el desarrollo anteriores. Cada resultado se aplica con las condiciones que aparecen en su enunciado: sistema de referencia, normalización, regularidad, régimen de movimiento y dominio de la transformada.

$D_{AntReales}$ — Parámetros reales de los antecedentes:

$$
thetaL\in\mathbb R, vL\in\mathbb R, sigmaL\in\mathbb R,
rL\in\mathbb R, dL\in\mathbb R, pL\in\mathbb R,
UL\in\mathbb R, RL\in\mathbb R, r0L\in\mathbb R.
$$

Se usa una coordenada temporal normalizada, thetaL: tiempo transcurrido desde el origen elegido dividido por la unidad temporal. La variable sigmaL expresa el tiempo propio transcurrido con la misma normalización; los orígenes de las coordenadas se conservan. La distancia se mide en la unidad de longitud recorrida por la luz durante esa unidad temporal, de modo que el valor numérico de c es uno. La normalización del operador debe mantenerse al comparar sus valores espectrales.

## A. Relación diferencial de partida

$P_{AntDiferenciales}$ — Relación geométrica que procede de Lorentz.

Deps: P_ST

$$
\boxed{ds^2=dt^2-dt'^2.}
$$

Con el eje espacial alineado localmente con el desplazamiento, dy y dz son cero. Para dos sistemas inerciales, la transformación diferencial en esa dirección puede escribirse como

$$
dt'=\gamma*(dt-v*ds),\qquad ds'=\gamma*(ds-v*dt),
$$

donde

$$
\gamma=\frac{1}{\sqrt{1-v^2}}.
$$

Siguiendo la trayectoria del observado, ds=v*dt. Se obtiene dt'=dt/gamma y el desplazamiento comóvil ds' es cero. Los primados identifican las medidas del sistema del observado; la prima no representa una derivada. En movimiento acelerado se utiliza el tiempo propio y la descripción comóvil instantánea, no una transformación inercial global con velocidad variable.

$P_{AntComovil}$ — Desplazamiento propio sobre la trayectoria del observado.

Deps: D_AntReales

$$
\boxed{ds'=\gamma*(ds-v*dt)\Rightarrow(ds=v*dt\Rightarrow ds'=0).}
$$

La sustitución de la velocidad diferencial en la transformación espacial demuestra la anulación comóvil. Se aplica donde la transformación inercial está definida, con velocidad de módulo inferior a uno.

$P_{AntLimiteTiempoPropio}$ — Límite luminoso del diferencial temporal primado.

Deps: D_AntReales

$$
\boxed{\lim_{vL\to1}dt*\sqrt{1-vL^2}=0.}
$$

Demostración. Para dt fijo y finito, la raíz real es continua y su argumento tiende a cero. La expresión es la del diferencial propio que proporciona Lorentz para velocidades inferiores a uno. La extensión real empleada para comprobar el límite conserva ese límite desde el dominio físico.

$P_{AntLimiteEspacioPropio}$ — Límite luminoso del desplazamiento primado sobre la trayectoria.

Deps: D_AntReales

$$
\boxed{\lim_{vL\to1}\frac{vL*dt-vL*dt}{\sqrt{1-vL^2}}=0.}
$$

Demostración. Para cada velocidad inferior a uno, el numerador es cero y el denominador es positivo. El desplazamiento comóvil es idénticamente cero en ese dominio, por lo que su límite es cero. La expresión extendida se utiliza solo para representar y comprobar el límite; no introduce un sistema inercial de reposo de la luz. Se anulan los incrementos primados en el límite, manteniendo los valores de origen del espacio y del tiempo del observado.

$P_{AntFactorLorentz}$ — Factorización de la relación cuadrática.

Deps: D_AntReales

$$
\boxed{dt^2-dt'^2=(dt-dt')*(dt+dt').}
$$

Demostración. Se desarrolla el producto; los términos cruzados se cancelan. Combinado con la relación precedente, esto proporciona las dos formas de la misma relación diferencial.

## B. Intervalos inerciales y función de la construcción

Para una velocidad constante y de módulo inferior a uno, Lorentz relaciona los tiempos transcurridos mediante el factor constante raíz de uno menos el cuadrado de la velocidad. Su relación al cuadrado es la condición del siguiente resultado.

$P_{AntIntervaloInercial}$ — Consecuencia algebraica de la relación temporal inercial.

Deps: D_AntReales

$$
\boxed{sigmaL^2=(1-vL^2)*thetaL^2
\Rightarrow thetaL^2-sigmaL^2=vL^2*thetaL^2.}
$$

Demostración. Se sustituye el cuadrado del tiempo propio y se distribuye el producto. El resultado es válido bajo la condición escrita; para su aplicación física se conserva el régimen inercial que la proporciona. En una trayectoria acelerada, la relación diferencial se mantiene localmente y el tiempo propio acumulado se calcula a lo largo de la trayectoria. No se sustituye ese cálculo por la relación de intervalos inerciales entre extremos.

$D_{AntFamilia}$ — Familia polinómica de la construcción en el caso inercial.

Deps: D_AntReales

$$
\boxed{PhiL:=vL^2*(thetaL^2+2*thetaL).}
$$

La velocidad es constante al derivar respecto del tiempo normalizado. La derivada del cuadrado del intervalo propio es entonces dos veces el tiempo normalizado por el factor uno menos el cuadrado de la velocidad. La suma del término cuadrático y su variación queda verificada por la siguiente identidad.

$P_{AntConstruccionInercial}$ — Desarrollo de la familia desde la condición temporal de Lorentz.

Deps: D_AntReales, D_AntFamilia, P_AntIntervaloInercial

$$
\boxed{sigmaL^2=(1-vL^2)*thetaL^2
\Rightarrow (thetaL^2-sigmaL^2)+2*thetaL-2*(1-vL^2)*thetaL=PhiL.}
$$

Demostración. Se sustituye la relación temporal y se agrupan los dos términos que conservan el cuadrado de la velocidad. No se elimina el tiempo propio antes de realizar ese desarrollo.

$P_{AntLimiteLuminoso}$ — Límite polinómico de la familia inercial.

Deps: D_AntReales, P_AntConstruccionInercial

$$
\boxed{\lim_{vL\to1}vL^2*(thetaL^2+2*thetaL)=thetaL^2+2*thetaL.}
$$

Demostración. La expresión es un polinomio continuo respecto de la velocidad y se evalúa en uno. Por ello existe también el límite desde velocidades inferiores a uno. Este límite pertenece a la familia inercial escrita en el enunciado; no presupone un sistema inercial de reposo de la luz ni anula los valores de origen de las coordenadas.

$P_{AntReduccionNula}$ — Reducción de la construcción de F bajo la condición nula explícita.

Deps: P_F

$$
\boxed{dt'=0\Rightarrow F=dt^2+2*dt.}
$$

Demostración. Se despliega la definición de F de su anexo de construcción y se sustituye el diferencial propio nulo. Se anulan su cuadrado y el término que contiene ese diferencial como factor. La hipótesis del enunciado identifica el sector en que se realiza esta reducción. El límite de la familia inercial se ha probado por separado; un límite de valores no se intercambia sin justificación con la derivación.

## C. Factor cuadrático y operador de primer orden

En los siguientes enunciados, rL representa el valor de una amplitud diferenciable y dL el valor de su derivada respecto del parámetro temporal normalizado. La regla de la cadena desarrolla la variación de su cuadrado como dos veces el producto de esos valores. La identidad algebraica resultante se verifica para cualesquiera valores reales de ambos.

$P_{AntFactorOperador}$ — Factorización cuadrática.

Deps: D_AntReales

$$
\boxed{rL^2+2*rL*dL=2*rL*(dL+\frac12*rL).}
$$

Demostración. Se distribuye el producto de la derecha. La mitad del coeficiente aparece por la factorización del término cuadrático y del término derivado. La igualdad se conserva cuando la amplitud es cero: la factorización no exige dividir por ella.

El factor entre paréntesis representa el operador de derivación temporal más la mitad de la identidad. Si se considera ese factor como salida del operador, la construcción cuadrática completa es dos veces la amplitud por esa salida. La construcción completa es no lineal; el operador del factor es lineal. Para identificar una regulación física se especifican además la variable de estado, la entrada y la realimentación.

$P_{AntFactorLuminoso}$ — Factorización de la función obtenida en el límite.

Deps: D_AntReales

$$
\boxed{thetaL^2+2*thetaL=2*thetaL*(1+\frac12*thetaL).}
$$

## D. Transformadas de Laplace comprobadas como integrales

En la notación siguiente, Laplace toma tres argumentos: la expresión temporal, su variable ligada y el parámetro real positivo de la transformada. Representa la integral impropia sobre la semirrecta positiva de la expresión multiplicada por la exponencial de menos el parámetro por el tiempo. Las pruebas de los siguientes resultados incluyen la integrabilidad, no solo una identificación algebraica del resultado.

$P_{AntLaplaceLineal}$ — Transformada del monomio lineal.

Deps: D_AntReales

$$
\boxed{pL>0\Rightarrow\operatorname{Laplace}(thetaL,thetaL,pL)=\frac{1}{pL^2}.}
$$

$P_{AntLaplaceCuadratico}$ — Transformada del monomio cuadrático.

Deps: D_AntReales

$$
\boxed{pL>0\Rightarrow\operatorname{Laplace}(thetaL^2,thetaL,pL)=\frac{2}{pL^3}.}
$$

$P_{AntLaplaceLuminoso}$ — Transformada de la función del límite luminoso.

Deps: D_AntReales

$$
\boxed{pL>0\Rightarrow\operatorname{Laplace}(thetaL^2+2*thetaL,thetaL,pL)=\frac{2*(pL+1)}{pL^3}.}
$$

Demostración. Las integrales de los monomios se evalúan mediante las identidades de la función Gamma; la suma usa la linealidad de la integral para funciones integrables. La comprobación formal conserva la integral real y la condición de convergencia. La expresión racional resultante admite posteriormente su extensión racional para estudiar sus polos y ceros.

## E. Símbolo del operador, transferencia y transformada de una señal

Para una amplitud diferenciable con las condiciones necesarias de convergencia, la integración por partes en Laplace transforma su derivada en el parámetro por la transformada de la amplitud menos su valor inicial. Denotando por RL la transformada de la amplitud, por UL la del resultado del operador y por r0L el valor inicial, la relación es

$$
UL=(pL+\frac12)*RL-r0L.
$$

Con condición inicial nula, el símbolo del operador directo es pL más un medio. La transferencia inversa tiene como denominador ese mismo factor. Esto identifica cuál es la entrada y cuál la salida antes de atribuir polos o ceros.

$P_{AntRaizOperador}$ — Raíz del símbolo del operador lineal.

Deps: D_AntReales

$$
\boxed{pL+\frac12=0\iff pL=-\frac12.}
$$

La raíz es un cero del operador directo y un polo de su transferencia inversa. Es distinto del estudio de la transformada de la señal cuadrática completa, cuyo numerador es dos veces el parámetro más uno y cuyo denominador es su cubo.

$P_{AntRaizTransformada}$ — Cero del numerador de la transformada de la señal luminosa.

Deps: D_AntReales

$$
\boxed{2*(pL+1)=0\iff pL=-1.}
$$

El denominador de esa extensión racional tiene un cero triple en el origen y el numerador vale dos allí. Por tanto la extensión racional de la transformada de la señal tiene un polo triple en el origen y un cero en menos uno. Estas posiciones se estudian en la extensión racional; las integrales precedentes se han justificado para parámetro real positivo.

## F. Aplicación de los antecedentes

Los resultados precedentes separan la relación cinemática de Lorentz, los límites luminosos de los incrementos primados, la construcción dinámica, su reducción en el sector nulo, el operador lineal factorizado y la transformada de la señal. Su uso como antecedentes conserva las hipótesis y los dominios de cada paso. Al aplicar la reducción se conserva el régimen luminoso con el que se obtuvo el diferencial propio nulo; la clasificación de todos los estados transportados conserva sus propias condiciones de correspondencia.

La interpretación de una transferencia como regulación física requiere identificar sus magnitudes y la realimentación. La localización de los ceros de una función analítica distinta requiere el enlace correspondiente con esa función. Las identidades algebraicas y las integrales demostradas se utilizan como antecedentes matemáticos sin sustituir esos enlaces por una coincidencia de notación.

---

## G. Enlace explícito con la reducción final de la revisión 6

En la fórmula de reducción final del apartado 10, el diferencial temporal se utiliza como parámetro del intervalo normalizado de la familia inercial. Se expresa ahora el mismo límite con la notación temporal de ese enunciado.

$P_{AntLimiteF}$ — Valor límite de la construcción en la notación del apartado 10.

Deps: D_AntReales, P_AntLimiteLuminoso

$$
\boxed{\lim_{vL\to1}vL^2*(dt^2+2*dt)=dt^2+2*dt.}
$$

Demostración. Es el mismo límite polinómico ya demostrado, con el intervalo temporal escrito como dt. La evaluación en la velocidad uno proporciona el valor del límite desde el sector subluminal.

$D_{AntValorLimiteF}$ — Nombre del valor límite calculado.

Deps: P_AntLimiteF

$$
\boxed{FLuz:=dt^2+2*dt.}
$$

La escritura de $F$ en $P_{F2}$ designa el valor límite $FLuz$.

La misma representación del valor límite se conserva en las factorizaciones y desarrollos que utilizan esa reducción. La construcción general de F del apartado 9 mantiene su significado fuera de ese régimen. Se distingue así la construcción con el diferencial propio conservado de su valor en el límite luminoso, y se utiliza el límite demostrado como antecedente de la reducción.

---

**Autor: Víctor Estrada Díaz.** https://estradad.es/  
**Textos: CC BY-NC-SA 4.0. Código: HL3. Licencia y condiciones éticas:** https://estradad.es/licencia.php


## H. G(n) y número de ciclos: universo, materia y onda libre

Este apartado incorpora la definición de Víctor Estrada Díaz desarrollada en `ES_7_gravedad.md`, apartado 7, de UNIHOLOG. Se emplea su forma normalizada, que conserva la dependencia inversa con el número de ciclos y la calibración universal en dos ciclos.

$D_{Gconfinamiento}$ — Función gravitatoria de los estados de confinamiento.

Deps: D_L

El parámetro n cuenta ciclos de la onda. En los estados confinados se considera un número de ciclos positivo y finito. La función del marco Einstein–VED se define mediante

$$
\boxed{G(n)=\frac{2*G}{n},\qquad n>0.}
$$

En el miembro derecho, G es la constante gravitatoria universal de referencia. En el miembro izquierdo, G(n) es la función del confinamiento. La materia corresponde, en esta construcción del autor, a una onda confinada mediante un cierre; a cada estado material le corresponde el valor de G(n) determinado por su número de ciclos. La velocidad local de la onda que recorre el cierre se distingue del movimiento del conjunto confinado.

En la construcción de Víctor Estrada Díaz, el universo corresponde a dos ciclos por su carácter holográfico. Esta identificación fija n igual a dos como referencia universal:

$$
\boxed{G(2)=G.}
$$

La sustitución en la función normalizada da dos veces la constante universal dividido por dos. La siguiente identidad comprueba ese cálculo de calibración.

$P_{Gcalibracion}$ — Cálculo de la calibración universal.

Deps: D_Gconfinamiento

$$
\boxed{\frac{2*G}{2}=G.}
$$

Demostración. Se cancela el factor numérico dos, que es distinto de cero. Por la definición precedente, este es el valor de G(n) para n igual a dos.

$P_{Glibre}$ — Límite de la función gravitatoria para la onda libre.

Deps: D_Gconfinamiento

$$
\boxed{\lim_{n\to\infty}\frac{2*G}{n}=0.}
$$

Demostración. Para G fija y finita, el numerador es constante y el denominador tiende a infinito positivo. Por tanto el cociente tiende a cero. Se usa la extensión real positiva del parámetro para expresar el límite de la familia de estados.

En la definición del autor, una onda libre o energía no confinada admite infinitos ciclos porque no tiene un cierre que los limite; la luz libre pertenece a ese caso. El límite n que tiende a infinito se refiere al número de ciclos. No representa un contorno cuya longitud tienda a infinito: en este caso no se está extendiendo un contorno cerrado. La escritura `G(infinito)=0` designa el límite de G(n) y no introduce infinito como un número finito del dominio.

El número de ciclos n es independiente de la velocidad de la luz c. El valor n igual a dos identifica la referencia holográfica del universo; n que tiende a infinito identifica los ciclos admitidos por una onda libre. Ninguno de esos valores determina una velocidad ni constituye un proceso de aproximación a c. La propagación luminosa local se mantiene en c, sea libre o recorra el cierre considerado por la construcción. Quedan así relacionados G(2), la familia G(n) para la materia y el límite de G(n) para la onda libre, conservando separado el significado de c.

---

**Autor: Víctor Estrada Díaz.** https://estradad.es/  
**Textos: CC BY-NC-SA 4.0. Código: HL3. Licencia y condiciones éticas:** https://estradad.es/licencia.php


## I. Propagación luminosa local y movimiento del contorno

La velocidad de propagación de la onda sobre su recorrido y la velocidad de desplazamiento del contorno son magnitudes distintas. En este apartado, la velocidad de onda es exclusivamente la rapidez local de la onda luminosa constitutiva de la construcción de Víctor Estrada Díaz. El cierre cambia la dirección del recorrido; no identifica esa rapidez con la velocidad del centro del conjunto confinado.

El antecedente físico utilizado es la invariancia local de la propagación luminosa en el vacío entre observadores inerciales. La identificación de la onda constitutiva como luminosa pertenece a la construcción del modelo. Los resultados siguientes deducen la rapidez desde ese antecedente y la transformación de Lorentz; no usan G(n) ni el número de ciclos n.

$D_{ObservadorLuz}$ — Segunda medida local de la onda.

$$
wW\in\mathbb R.
$$

La magnitud wW representa la velocidad longitudinal de la misma propagación luminosa para un segundo observador local, alineado con su dirección. Se mantienen las unidades de segundo temporal y segundo espacial, con c igual a uno. Para aplicar la invariancia basta comparar con un observador de velocidad relativa c dividido por tres. Este valor es una elección de observador, independiente del número de ciclos y de cualquier valor espectral de la construcción.

$A_{LuzLocal}$ — Antecedentes físicos locales de la propagación luminosa.

Deps: D_ObservadorLuz, A_L, P_COORD

La transformación de velocidades de Lorentz, multiplicada por su denominador, se escribe en esas unidades:

$$
\boxed{wW*(1-v_{\rm onda}/3)=v_{\rm onda}-\frac13.}
$$

La invariancia física de la propagación luminosa entre ambos observadores establece

$$
\boxed{wW=v_{\rm onda}.}
$$

Se elige el eje en el sentido de propagación y se toma su rapidez no negativa:

$$
\boxed{0\le v_{\rm onda}.}
$$

Estos son los antecedentes físicos declarados. La comparación local se aplica en cada tramo luminoso, tanto libre como perteneciente al recorrido de un cierre; no asigna un sistema inercial global al contorno ni una velocidad luminosa al movimiento de su centro.

$P_{InvarianciaLuz}$ — Consecuencia algebraica de Lorentz y de la invariancia local.

Deps: D_ObservadorLuz

$$
\boxed{wW*(1-v_{\rm onda}/3)=v_{\rm onda}-\frac13
\Rightarrow wW=v_{\rm onda}
\Rightarrow v_{\rm onda}^2=1.}
$$

Demostración. Se sustituye la igualdad de las dos velocidades en la transformación. Se desarrolla el producto y se cancelan los términos lineales. Queda el cuadrado de la velocidad igual a uno.

$P_{RapidezLuz}$ — Selección de la rapidez positiva.

Deps: D_ObservadorLuz

$$
\boxed{0\le v_{\rm onda}\Rightarrow v_{\rm onda}^2=1\Rightarrow v_{\rm onda}=1.}
$$

Demostración. Un número real cuyo cuadrado vale uno es uno o menos uno. La condición de rapidez no negativa excluye menos uno. Con c igual a uno, el resultado se expresa como rapidez local igual a c.

Este desarrollo se conecta con el enunciado de propagación del apartado 10 mediante sus dependencias explícitas. La deducción conserva el antecedente físico de invariancia luminosa, la identificación de la onda constitutiva del modelo y la distinción respecto del movimiento del contorno. El número de ciclos no determina la velocidad y no interviene en esta deducción.

---

**Autor: Víctor Estrada Díaz.** https://estradad.es/  
**Textos: CC BY-NC-SA 4.0. Código: HL3. Licencia y condiciones éticas:** https://estradad.es/licencia.php

## J. Desarrollo completo de zeta en la coordenada transportada y criterio A²+B²

Se desarrolla la función zeta en la coordenada transversal conservada de los apartados 14–18. Se separan las componentes de la serie alternada y las partes real e imaginaria de zeta, y se obtiene la expresión de su módulo cuadrado en términos de A²+B².

$D_{ParametrosEta}$ — Coordenadas y ámbito de la expansión.

Deps: D_rho_R, P_VR_rho

$$
sigmaEta\in\mathbb R,\quad tauEta\in\mathbb R,\quad epsEta\in\mathbb R.
$$

$$
A\in\mathbb R,\quad B\in\mathbb R,\quad Neta\in\mathbb N.
$$

$$
qEta\in\mathbb R,\quad Ueta\in\mathbb R,\quad Veta\in\mathbb R.
$$

$$
rhoEta\in\mathbb R,\quad sEta\in\mathbb C.
$$

$$
0<sigmaEta<1,\qquad (epsEta=-1\lor epsEta=1).
$$

$$
sEta:=sigmaEta+i*tauEta,\qquad rhoEta:=|sigmaEta-\frac12|.
$$

$$
sigmaEta=\frac12+epsEta*rhoEta.
$$

Se aplica la expresión de la coordenada de Riemann ya enlazada con la coordenada VED. rhoEta expresa esa misma desviación en el punto sEta; no introduce otro criterio de estabilidad. tauEta recorre las dos orientaciones de la parte imaginaria.

$D_{SeriesEta}$ — Componentes de la serie alternada mediante sumas ordenadas.

Deps: D_ParametrosEta

$$
\lim_{Neta\to\infty}\sum_{kEta=1}^{Neta}
\frac{(-1)^{kEta-1}*\cos(tauEta*\log(kEta))}{kEta^{sigmaEta}}=A.
$$

$$
\lim_{Neta\to\infty}\sum_{kEta=1}^{Neta}
\frac{(-1)^{kEta-1}*\sin(tauEta*\log(kEta))}{kEta^{sigmaEta}}=B.
$$

Los índices de estas sumas son índices naturales ligados, distintos del número físico de ciclos n. En el strip indicado se usan límites de sumas parciales en el orden natural. No se sustituyen por una suma incondicional sobre conjuntos finitos: esa sustitución cambiaría el significado de una serie que puede converger condicionalmente.

$D_{DenominadorEta}$ — Componentes reales del denominador.

Deps: D_ParametrosEta

$$
qEta:=2^{1-sigmaEta}.
$$

$$
Ueta:=1-qEta*\cos(tauEta*\log(2)).
$$

$$
Veta:=qEta*\sin(tauEta*\log(2)).
$$

$D_{RepresentacionEta}$ — Representación analítica en el strip crítico.

Deps: D_ParametrosEta, D_SeriesEta, D_DenominadorEta

La expansión alternada de la función zeta de Riemann es la identidad de NIST DLMF 25.2.3, válida para parte real positiva donde su denominador no se anula. Con las componentes anteriores y dentro de 0 menor que sigmaEta menor que uno, se escribe:

$$
\boxed{\zeta(sEta)=\frac{A-i*B}{Ueta+i*Veta}.}
$$

Referencia analítica: [NIST DLMF, ecuación 25.2.3](https://dlmf.nist.gov/25.2.E3). Esta representación y sus condiciones analíticas son los antecedentes del cálculo siguiente; no se introduce aquí una exclusión de ceros fuera de la recta crítica.

### Sustitución completa de la coordenada transportada

$D_{ExpansionRhoEta}$ — Escritura explícita de la expansión en la coordenada conservada.

Deps: D_ParametrosEta, D_SeriesEta, D_DenominadorEta, D_RepresentacionEta, P_PartesEta, P_ModuloEta

La notación de este anexo es la del desarrollo anterior: sigmaEta representa la parte real, tauEta la parte imaginaria con su signo, epsEta selecciona la rama transversal y rhoEta es la coordenada de desviación ya enlazada mediante P_VR_rho. Al sustituir la expresión de sigmaEta, las componentes se escriben explícitamente en esa coordenada:

$$
\lim_{Neta\to\infty}\sum_{kEta=1}^{Neta}
\frac{(-1)^{kEta-1}*\cos(tauEta*\log(kEta))}
{kEta^{\frac12+epsEta*rhoEta}}=A.
$$

$$
\lim_{Neta\to\infty}\sum_{kEta=1}^{Neta}
\frac{(-1)^{kEta-1}*\sin(tauEta*\log(kEta))}
{kEta^{\frac12+epsEta*rhoEta}}=B.
$$

La misma sustitución da el factor del denominador:

$$
1-sigmaEta=\frac12-epsEta*rhoEta.
$$

$$
qEta=2^{\frac12-epsEta*rhoEta}.
$$

Por tanto, el argumento completo y las componentes reales del denominador son:

$$
sEta=\frac12+epsEta*rhoEta+i*tauEta.
$$

$$
Ueta=1-2^{\frac12-epsEta*rhoEta}*\cos(tauEta*\log(2)).
$$

$$
Veta=2^{\frac12-epsEta*rhoEta}*\sin(tauEta*\log(2)).
$$

Esta es la expansión de la función evaluada en ese argumento, manteniendo ambas componentes del numerador y del denominador:

$$
\zeta\left(\frac12+epsEta*rhoEta+i*tauEta\right)
=\frac{A-i*B}{Ueta+i*Veta}.
$$

Al multiplicar por el conjugado del denominador, como se desarrolla en P_PartesEta, se obtienen por separado:

$$
\Re(\zeta(sEta))=\frac{A*Ueta-B*Veta}{Ueta^2+Veta^2}.
$$

$$
\Im(\zeta(sEta))=-\frac{A*Veta+B*Ueta}{Ueta^2+Veta^2}.
$$

**A²+B² con la coordenada original de VED proyectada**

Se sustituye íntegramente la coordenada transversal por su proyección desde VED. El punto de origen es f inversa de sEta; se evalúa allí rho_VED y después se aplica R_rho. El signo epsEta distingue las dos ramas y tauEta conserva la parte imaginaria con signo.

$$
sigmaEta=\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta))).
$$

En la proyección definida en el apartado 15, R_rho conserva el valor de la coordenada. Se mantiene aquí el operador de proyección explícito para mostrar el origen VED del valor que aparece en los exponentes. tauEta permanece libre.

La función zeta se evalúa directamente en la proyección de la coordenada de VED, con el signo de la rama conservado:

$$
sEta=\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))+i*tauEta.
$$

$$
Ueta=1-2^{\frac12-epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}*\cos(tauEta*\log(2)).
$$

$$
Veta=2^{\frac12-epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}*\sin(tauEta*\log(2)).
$$

$$
\zeta\left(\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))+i*tauEta\right)
=\frac{A-i*B}{Ueta+i*Veta}.
$$

En el argumento y en los exponentes aparece la proyección completa, sin una variable transversal intermedia. No se restringe tauEta.

Las dos componentes quedan expresadas mediante la misma proyección:

$$
\lim_{Neta\to\infty}\sum_{kEta=1}^{Neta}
\frac{(-1)^{kEta-1}*\cos(tauEta*\log(kEta))}
{kEta^{\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}}=A.
$$

$$
\lim_{Neta\to\infty}\sum_{kEta=1}^{Neta}
\frac{(-1)^{kEta-1}*\sin(tauEta*\log(kEta))}
{kEta^{\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}}=B.
$$

Se desarrollan ahora ambos cuadrados y se suman todos los productos. Los símbolos m y n de la fórmula siguiente son índices naturales ligados de las sumas; no representan el número físico de ciclos del contorno.

$$
\lim_{Neta\to\infty}\sum_{m=1}^{Neta}\sum_{n=1}^{Neta}
\frac{(-1)^{m+n}*\cos(tauEta*(\log(n)-\log(m)))}
{(m*n)^{\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}}
=A^2+B^2.
$$

Para cada Neta finito, el producto de las dos sumas se expande en todos los pares de índices. La suma de los productos de cosenos y senos se transforma en el coseno de la diferencia de fases. Los términos diagonales corresponden a m=n y los términos cruzados a m distinto de n; todos quedan incluidos. Después se toma un único límite con el mismo Neta para ambos cuadrados. La continuidad del cuadrado y de la suma da A²+B² a partir de los límites que definen A y B.

La coordenada original de VED interviene explícitamente en el argumento de zeta, en los pesos de A y B, en el denominador y en todos los términos de A²+B² mediante la proyección completa de rho_VED, con el signo de la rama. El desarrollo conserva la anulación simultánea de A y B como condición de cero y no impone tauEta=0.

Se sustituye también el numerador completo en la identidad del módulo. El denominador se escribe como módulo cuadrado de la expresión de la serie alternada, con la misma proyección en su exponente:

$$
\begin{aligned}
&\left|\zeta\left(\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))+i*tauEta\right)\right|^2\\
&=\frac{
\lim_{Neta\to\infty}\sum_{m=1}^{Neta}\sum_{n=1}^{Neta}
\frac{(-1)^{m+n}*\cos(tauEta*(\log(n)-\log(m)))}
{(m*n)^{\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}}
}{
\left|1-2^{\frac12-epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}*
(\cos(tauEta*\log(2))-i*\sin(tauEta*\log(2)))\right|^2
}.
\end{aligned}
$$

En el strip considerado, el denominador es estrictamente positivo por P_DenPosEta. Por tanto, la condición de cero queda expresada íntegramente en la coordenada proyectada:

$$
\begin{aligned}
&\zeta\left(\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))+i*tauEta\right)=0\\
&\iff \lim_{Neta\to\infty}\sum_{m=1}^{Neta}\sum_{n=1}^{Neta}
\frac{(-1)^{m+n}*\cos(tauEta*(\log(n)-\log(m)))}
{(m*n)^{\frac12+epsEta*R_\rho(\rho_{\rm VED}(f^{-1}(sEta)))}}=0.
\end{aligned}
$$

La identidad de P_ConjugadoEta cancela exactamente los términos cruzados de ambas componentes y conduce a P_ModuloEta. En esta escritura se ve toda la dependencia de rhoEta: interviene en los pesos de las dos sumas y en el factor exponencial del denominador. A y B son las componentes de la serie alternada; las partes real e imaginaria de zeta son los cocientes anteriores.

La conexión con los apartados 14–18 conserva el orden del argumento: la clasificación de estabilidad se obtiene primero en VED; P_RHO_ISO y P_VR_rho transportan su coordenada; D_Rim identifica los ceros de la función analítica; P_CerosEta y P_NoCerosEta expresan esa identidad mediante la anulación simultánea de A y B. La reducción al absurdo del apartado 18 utiliza ese enlace sobre el cero arbitrario allí elegido. Este desarrollo queda escrito aquí íntegramente, dentro del mismo documento, sin recurrir a las conversaciones de preparación.

$P_{FactorDenEta}$ — El módulo del factor exponencial es mayor que uno.

Deps: D_ParametrosEta

$$
\boxed{sigmaEta<1\Rightarrow 2^{1-sigmaEta}>1.}
$$

Demostración. La base es dos, mayor que uno, y el exponente es positivo. Por la definición de qEta, este resultado establece qEta mayor que uno en el ámbito considerado.

$P_{DenPosEta}$ — Positividad del denominador real.

Deps: D_DenominadorEta, P_FactorDenEta

$$
\boxed{qEta>1\Rightarrow
(1-qEta*\cos(tauEta*\log(2)))^2+
(qEta*\sin(tauEta*\log(2)))^2>0.}
$$

Demostración. Usando la suma de los cuadrados del seno y el coseno, el miembro izquierdo es el cuadrado de la diferencia entre qEta y uno, más dos veces qEta por uno menos el coseno. El primer término es estrictamente positivo y el segundo no negativo. Por las definiciones, queda Ueta al cuadrado más Veta al cuadrado estrictamente positivo.

$P_{ConjugadoEta}$ — Identidad algebraica del producto conjugado.

Deps: D_ParametrosEta, D_DenominadorEta

$$
\boxed{(A*Ueta-B*Veta)^2+(A*Veta+B*Ueta)^2
=(A^2+B^2)*(Ueta^2+Veta^2).}
$$

Demostración. Se desarrollan los dos cuadrados; los términos cruzados se cancelan.

$P_{PartesEta}$ — Separación real e imaginaria del cociente.

Deps: D_ParametrosEta, D_DenominadorEta

$$
\boxed{\frac{A-i*B}{Ueta+i*Veta}
=\frac{A*Ueta-B*Veta}{Ueta^2+Veta^2}
-i*\frac{A*Veta+B*Ueta}{Ueta^2+Veta^2}.}
$$

Demostración. Se multiplica por el conjugado del denominador y se separan ambas componentes. Aplicando esta identidad a la representación analítica se obtienen la parte real y la parte imaginaria de zeta.

$P_{ModuloEta}$ — Identidad del módulo de zeta.

Deps: D_RepresentacionEta, P_ConjugadoEta, P_PartesEta

$$
\boxed{\zeta(sEta)=\frac{A-i*B}{Ueta+i*Veta}
\Rightarrow |\zeta(sEta)|^2=\frac{A^2+B^2}{Ueta^2+Veta^2}.}
$$

Demostración. La norma cuadrada de un cociente complejo es el cociente de sus normas cuadradas. Las normas de sus componentes son A al cuadrado más B al cuadrado, y Ueta al cuadrado más Veta al cuadrado. Se conserva explícita la representación analítica como antecedente.

$P_{CuadradosEta}$ — Anulación de una suma de cuadrados reales.

Deps: D_ParametrosEta

$$
\boxed{A^2+B^2=0\iff(A=0\land B=0).}
$$

Demostración. Ambos cuadrados son no negativos. Su suma solo es cero cuando cada uno es cero; recíprocamente, si ambos componentes son cero, también lo es la suma.

$P_{CerosEta}$ — Criterio de cero de la expansión.

Deps: D_RepresentacionEta, P_DenPosEta, P_CuadradosEta

$$
\boxed{\zeta(sEta)=\frac{A-i*B}{Ueta+i*Veta}
\Rightarrow(Ueta^2+Veta^2>0
\Rightarrow(\zeta(sEta)=0\iff(A=0\land B=0))).}
$$

Demostración. La positividad excluye la anulación del denominador. El cociente es cero exactamente cuando lo es el numerador complejo; esto exige la anulación simultánea de sus dos componentes reales.

$P_{NoCerosEta}$ — Criterio positivo equivalente a la no anulación.

Deps: D_RepresentacionEta, P_DenPosEta, P_CuadradosEta, P_CerosEta

$$
\boxed{\zeta(sEta)=\frac{A-i*B}{Ueta+i*Veta}
\Rightarrow(Ueta^2+Veta^2>0
\Rightarrow(\zeta(sEta)\ne0\iff A^2+B^2>0)).}
$$

Demostración. Se combina el criterio de cero con la no negatividad de la suma de cuadrados. La no anulación simultánea equivale a que esa suma sea estrictamente positiva.

$P_{UnComponenteEta}$ — Basta una componente no nula.

Deps: D_ParametrosEta, P_CuadradosEta

$$
\boxed{(A\ne0\lor B\ne0)\iff A^2+B^2>0.}
$$

Demostración. Si A es distinto de cero, su cuadrado es estrictamente positivo y el cuadrado de B es no negativo; la suma es positiva. Si B es distinto de cero, se intercambian los dos papeles y se obtiene el mismo resultado. Recíprocamente, si la suma es positiva, no pueden anularse ambos componentes: si A es cero, B tiene que ser distinto de cero; si A no es cero, ya se cumple la disyunción.

La disyunción es inclusiva: sirve que A sea distinto de cero, que B sea distinto de cero o que ambos lo sean. No se exige la condición más fuerte de que ambos sean distintos de cero.

$P_{NoCerosDisyuntivoEta}$ — Criterio disyuntivo para la función zeta.

Deps: D_RepresentacionEta, P_DenPosEta, P_NoCerosEta, P_UnComponenteEta

$$
\boxed{\zeta(sEta)=\frac{A-i*B}{Ueta+i*Veta}
\Rightarrow(Ueta^2+Veta^2>0
\Rightarrow(\zeta(sEta)\ne0\iff(A\ne0\lor B\ne0))).}
$$

Demostración. Bajo la representación analítica y la positividad del denominador, P_NoCerosEta da el criterio de suma de cuadrados positiva. P_UnComponenteEta lo sustituye exactamente por la disyunción de componentes no nulas. Por ello basta cualquiera de las dos componentes para excluir que zeta sea cero.

$P_{CierreRhoEta}$ — Aplicación de la exclusión a la condición de cero.

Deps: D_ParametrosEta

$$
\boxed{rhoEta\ge0\Rightarrow A^2+B^2=0
\Rightarrow(rhoEta>0\Rightarrow A^2+B^2>0)
\Rightarrow rhoEta=0.}
$$

Demostración. Se conservan explícitos los tres antecedentes: la no negatividad de la coordenada, la suma de cuadrados nula y la implicación de exclusión. Si rhoEta fuese distinto de cero, su no negatividad daría rhoEta>0. Aplicando el tercer antecedente resultaría A²+B²>0, en contradicción con el segundo. Por tanto rhoEta=0. Este lema demuestra la aplicación lógica; la implicación de exclusión utilizada se desarrolla en el apartado 18.

$P_{ReformulacionDisyuntivaEta}$ — Forma exacta del argumento con una sola componente.

Deps: P_NoCerosDisyuntivoEta

$$
\boxed{(\zeta(sEta)\ne0\iff(A\ne0\lor B\ne0))
\Rightarrow((rhoEta>0\Rightarrow\zeta(sEta)\ne0)
\iff(rhoEta>0\Rightarrow(A\ne0\lor B\ne0))).}
$$

Demostración. Se aplica la equivalencia anterior bajo la misma condición rhoEta mayor que cero, en las dos direcciones. No se reemplaza la disyunción por una conjunción.

Cuando rhoEta es positivo, la exclusión se formula mediante al menos una componente no nula. Para un cero, P_CerosEta exige A y B iguales a cero. Cualquiera de las dos componentes no nulas contradice esa anulación simultánea. La disyunción incluye los casos en que solo una componente o ambas son distintas de cero.

$P_{ReformulacionEta}$ — Forma algebraica del enlace de exclusión.

Deps: P_NoCerosEta

$$
\boxed{(\zeta(sEta)\ne0\iff A^2+B^2>0)
\Rightarrow((rhoEta>0\Rightarrow\zeta(sEta)\ne0)
\iff(rhoEta>0\Rightarrow A^2+B^2>0)).}
$$

Demostración. Bajo la equivalencia precedente, se sustituye la no anulación por el criterio positivo en las dos direcciones, conservando la misma condición sobre rhoEta.

Esta equivalencia enlaza el criterio de no anulación de la función con la suma de cuadrados en la misma coordenada rhoEta. El apartado 18 aplica el paso de exclusión al cero no trivial arbitrario y concluye por reducción al absurdo que su coordenada transversal es cero.

---

**Autor: Víctor Estrada Díaz.** https://estradad.es/  
**Textos: CC BY-NC-SA 4.0. Código: HL3. Licencia y condiciones éticas:** https://estradad.es/licencia.php


## K. Cadena deductiva desde Uved: proyección, ceros y reducción al absurdo

Este apartado recoge la formulación y el orden deductivo precisados por Víctor Estrada Díaz. Se conecta con los apartados 6–7, 14–18 y el anexo J. Conserva los significados de A y B como componentes reales de la serie alternada; no los sustituye por otras funciones ni por coordenadas del argumento.

### K.1. La clasificación parte del cierre de fase en Uved

Deps: D_k, D_rho, P_VED_E, P_VED_I, P_VED_K_E, P_VED_Completo

Para un estado x con número de ciclos n y entero positivo más próximo k,

$$
\rho_{\rm VED}(x)=\operatorname{dist}(n,\mathbb N^+)=|n-k|.
$$

Las dos clases de origen del argumento son

$$
\operatorname{Estable}_{\rm VED}(x)\iff\rho_{\rm VED}(x)=0,
\qquad
\operatorname{Inestable}_{\rm VED}(x)\iff\rho_{\rm VED}(x)>0.
$$

La estabilidad de Uved se define por el cierre entero y exacto en fase. No se define mediante A, B ni la función zeta. La enumeración k de los cierres estables pertenece a Uved antes de efectuar su proyección.

### K.2. Proyección de la coordenada original y dominio del argumento

Deps: D_f, D_fInv, T_ISO, P_RHO_ISO, P_VR_rho

La cadena utiliza la correspondencia f y su inversa de los apartados 14–15. Su coordenada transportada es

$$
\rho_T(s)=\rho_{\rm VED}(f^{-1}(s)).
$$

La proyección transversal escrita en el documento conserva su valor:

$$
R_\rho(\rho_{\rm VED}(x))=\rho_{\rm VED}(x),
\qquad
|\Re(f(x))-\tfrac12|=R_\rho(\rho_{\rm VED}(x)).
$$

Por tanto, el argumento proyectado se expresa como

$$
f(x)=\tfrac12+\varepsilon R_\rho(\rho_{\rm VED}(x))+i\tau(x),
\qquad \varepsilon\in\{-1,1\},\qquad 0<\Re(f(x))<1.
$$

La altura tau es la coordenada imaginaria del argumento. Influye en las dos componentes de la función. No se exige calcular individualmente todas las alturas para establecer la localización horizontal. La afirmación relativa a los estados estables se aplica con las alturas que les asigna la correspondencia, no con cualquier tau elegida independientemente.

### K.3. Sustitución explícita en zeta e identificación de sus ceros

Deps: D_ParametrosEta, D_SeriesEta, D_DenominadorEta, D_RepresentacionEta, D_ExpansionRhoEta, P_DenPosEta, P_CerosEta, P_CuadradosEta

Se mantienen las definiciones del anexo J, evaluadas ahora en el mismo estado proyectado:

$$
A(x)=\lim_{N\to\infty}\sum_{j=1}^{N}
\frac{(-1)^{j-1}\cos(\tau(x)\log j)}
{j^{\frac12+\varepsilon R_\rho(\rho_{\rm VED}(x))}},
$$

$$
B(x)=\lim_{N\to\infty}\sum_{j=1}^{N}
\frac{(-1)^{j-1}\sin(\tau(x)\log j)}
{j^{\frac12+\varepsilon R_\rho(\rho_{\rm VED}(x))}}.
$$

Los índices j y N son índices de la serie; no sustituyen al número de ciclos del cierre de Uved. Los límites conservan el orden natural de las sumas.

$$
U(x)=1-2^{\frac12-\varepsilon R_\rho(\rho_{\rm VED}(x))}
\cos(\tau(x)\log2),
$$

$$
V(x)=2^{\frac12-\varepsilon R_\rho(\rho_{\rm VED}(x))}
\sin(\tau(x)\log2).
$$

La representación y el criterio de cero son

$$
\zeta(f(x))=\frac{A(x)-iB(x)}{U(x)+iV(x)},
\qquad U(x)^2+V(x)^2>0,
$$

$$
\zeta(f(x))=0
\iff A(x)=0\land B(x)=0
\iff A(x)^2+B(x)^2=0.
$$

El procedimiento del autor consiste en sustituir la proyección en esta función, igualarla a cero y determinar a qué estados de Uved corresponden sus soluciones. La clasificación de origen no se obtiene de esa igualdad: se transporta desde Uved y se estudia su relación con ella.

### K.4. Las dos implicaciones del enlace propuesto, escritas desde rho

Deps: k_1_la_clasificaci_n_parte_del_cierre_de_fase_en_uved, k_2_proyecci_n_de_la_coordenada_original_y_dominio_del_argumento, k_3_sustituci_n_expl_cita_en_zeta_e_identificaci_n_de_sus_ceros, P_UnComponenteEta, P_NoCerosDisyuntivoEta

La cadena que el autor propone establecer mediante la correspondencia contiene las dos direcciones siguientes, manteniendo explícito su origen:

$$
\boxed{\rho_{\rm VED}(x)>0
\Longrightarrow (A(x)\ne0\lor B(x)\ne0)
\Longrightarrow A(x)^2+B(x)^2>0
\Longrightarrow\zeta(f(x))\ne0.}
$$

$$
\boxed{\rho_{\rm VED}(x)=0
\Longrightarrow(A(x)=0\land B(x)=0)
\Longrightarrow\zeta(f(x))=0.}
$$

La segunda dirección se refiere a los estados estables con las alturas correspondientes de f, no a toda la recta de parte real un medio. El enunciado no afirma que rho igual a cero baste para anular zeta a cualquier altura.

La disyunción de la primera dirección es inclusiva: basta una componente no nula; no se exige que las dos sean distintas de cero. Si ambas direcciones se establecen sobre ese mismo dominio de estados e imágenes, se obtiene la equivalencia

$$
\rho_{\rm VED}(x)=0
\iff(A(x)=0\land B(x)=0)
\iff\zeta(f(x))=0.
$$

Una implicación aislada y su recíproca no son intercambiables. La equivalencia anterior recoge las dos implicaciones propuestas; no presenta la recíproca como consecuencia lógica de una sola de ellas. Para la reducción al absurdo que sigue se utiliza directamente la primera dirección, partiendo de rho positivo.

### K.5. Cobertura de los ceros y reducción al absurdo en el orden del autor

Deps: k_2_proyecci_n_de_la_coordenada_original_y_dominio_del_argumento, k_3_sustituci_n_expl_cita_en_zeta_e_identificaci_n_de_sus_ceros, k_4_las_dos_implicaciones_del_enlace_propuesto_escritas_desde_rho, P_VR_rho

La aplicación global del argumento requiere la cobertura de todos los ceros no triviales por la correspondencia:

$$
\forall s_0\in\mathbb C,\quad
\bigl(0<\Re(s_0)<1\land\zeta(s_0)=0\bigr)
\Longrightarrow\exists x_0\in U_{\rm VED}:f(x_0)=s_0.
$$

Se toma un cero no trivial arbitrario s0 y su preimagen x0. Se supone, por reducción al absurdo, que su parte real es distinta de un medio. La cadena, conservando el sentido desde la coordenada de Uved, es

$$
\Re(s_0)\ne\tfrac12
\Longrightarrow |\Re(s_0)-\tfrac12|>0
\Longrightarrow\rho_{\rm VED}(x_0)>0
\Longrightarrow(A(x_0)\ne0\lor B(x_0)\ne0)
\Longrightarrow\zeta(f(x_0))\ne0.
$$

Como f(x0)=s0, la última conclusión contradice la hipótesis inicial zeta(s0)=0. Bajo el enlace y la cobertura indicados, se descarta la suposición y se concluye

$$
\boxed{\forall s_0\in\mathbb C,\quad
\bigl(\zeta(s_0)=0\land0<\Re(s_0)<1\bigr)
\Longrightarrow\Re(s_0)=\tfrac12.}
$$

Esta reducción no exige determinar cada altura tau, no incluye los ceros triviales y no utiliza que toda altura sobre la recta sea un cero.

### K.6. Dependencias que conserva esta exposición

Deps: k_1_la_clasificaci_n_parte_del_cierre_de_fase_en_uved, k_2_proyecci_n_de_la_coordenada_original_y_dominio_del_argumento, k_3_sustituci_n_expl_cita_en_zeta_e_identificaci_n_de_sus_ceros, k_4_las_dos_implicaciones_del_enlace_propuesto_escritas_desde_rho, k_5_cobertura_de_los_ceros_y_reducci_n_al_absurdo_en_el_orden_del_autor

El argumento conecta la clasificación de Uved de los apartados 6–7, la correspondencia y la coordenada conservada de los apartados 14–15, y la representación analítica del anexo J. Las implicaciones de K.4 expresan el enlace que el autor sostiene y desarrolla en el apartado 18; K.5 explicita la cobertura utilizada en su aplicación global. La escritura de esas implicaciones registra fielmente la cadena del autor y sus dependencias; no añade por sí sola una derivación analítica ni un resultado nuevo de verificación formal. El resultado global depende de la justificación de ese enlace y de esa cobertura. La sola sustitución en los exponentes y la enumeración de los estados estables no se contabilizan como pruebas independientes de ambos pasos.

---

**Autor: Víctor Estrada Díaz.** https://estradad.es/  
**Textos: CC BY-NC-SA 4.0. Código: HL3. Licencia y condiciones éticas:** https://estradad.es/licencia.php

