@topic pm1 | Sentido numérico y operaciones
@desc Tipos de números, jerarquía de operaciones, signos, fracciones, MCM y MCD.

## Los conjuntos de números

Casi todo el examen se apoya en saber con qué tipo de número estás trabajando. Piensa en los conjuntos como cajas, una dentro de otra:

- **Naturales (ℕ):** 1, 2, 3, … Sirven para contar.
- **Enteros (ℤ):** los naturales, el 0 y los negativos: …, −2, −1, 0, 1, 2, …
- **Racionales (ℚ):** todo número que se puede escribir como {a|b} con b ≠ 0. Incluye decimales finitos (0.25 = {1|4}) y periódicos (0.333… = {1|3}).
- **Irracionales:** decimales infinitos _no_ periódicos: √2, √3, π, e. No se pueden escribir como fracción.
- **Reales (ℝ):** racionales + irracionales. Son todos los puntos de la recta numérica.

!tip Trampa frecuente
√16 parece irracional por la raíz, pero √16 = 4, que es natural. Antes de clasificar, ==simplifica==.
!end

## Jerarquía de operaciones

Cuando una expresión tiene varias operaciones, el orden **no** es de izquierda a derecha sin más. El orden correcto es:

1. Paréntesis y signos de agrupación (de adentro hacia afuera).
2. Potencias y raíces.
3. Multiplicaciones y divisiones, ==de izquierda a derecha== según aparezcan.
4. Sumas y restas, también de izquierda a derecha.

El paso 3 es donde más gente se equivoca: en 8 ÷ 2 × 4 no se multiplica primero. Se va en orden: 8 ÷ 2 = 4, y luego 4 × 4 = **16** (no 1).

## Leyes de los signos

| Operación | Regla | Ejemplo |
| Multiplicar o dividir | Signos iguales dan +, diferentes dan − | (−6)(−2) = 12 · (−6) ÷ 2 = −3 |
| Sumar con signos iguales | Se suman y se conserva el signo | −5 − 3 = −8 |
| Sumar con signos diferentes | Se restan y queda el signo del de mayor valor absoluto | −9 + 4 = −5 |
| Potencias | Base negativa con exponente par da +, impar da − | (−2)⁴ = 16 · (−2)³ = −8 |

!tip Ojo con los paréntesis
−3² = −9 (solo el 3 se eleva al cuadrado), pero (−3)² = 9.
!end

## Fracciones sin miedo

**Simplificar:** divide numerador y denominador entre el mismo número. {18|24} = {3|4} (dividiendo entre 6).

**Sumar o restar:** se necesita un denominador común, de preferencia el mínimo común múltiplo (MCM). {2|3} + {1|4} = {8|12} + {3|12} = {11|12}.

**Multiplicar:** numerador por numerador y denominador por denominador. {2|5} × {3|7} = {6|35}.

**Dividir:** se multiplica por el recíproco (la fracción "volteada") del divisor. {3|4} ÷ {1|2} = {3|4} × {2|1} = {6|4} = {3|2}.

**Comparar:** conviértelas a decimal o multiplica en cruz. ¿Qué es mayor, {5|8} o {3|5}? 5×5 = 25 y 8×3 = 24; como 25 > 24, {5|8} es mayor.

| Fracción | Decimal | Porcentaje |
| 1/2 | 0.5 | 50% |
| 1/4 | 0.25 | 25% |
| 3/4 | 0.75 | 75% |
| 1/5 | 0.2 | 20% |
| 1/8 | 0.125 | 12.5% |
| 1/3 | 0.333… | 33.3% |

Memorizar esta tabla te ahorra minutos en el examen.

## MCM y MCD en problemas

**MCM (mínimo común múltiplo):** el número más pequeño que es múltiplo de todos. Se usa cuando algo ==vuelve a coincidir==: alarmas, camiones, medicamentos, ciclos.

**MCD (máximo común divisor):** el número más grande que divide a todos. Se usa para ==repartir o cortar en partes iguales lo más grandes posible==.

Método rápido: descompón en factores primos. 48 = 2⁴·3 y 72 = 2³·3². El MCD toma los factores comunes con el menor exponente: 2³·3 = 24. El MCM toma todos con el mayor exponente: 2⁴·3² = 144.

@ex Calcula 18 − 3 × (4 − 6)² ÷ 6
> Paréntesis: 4 − 6 = −2.
> Potencia: (−2)² = 4.
> Multiplicación y división de izquierda a derecha: 3 × 4 = 12; 12 ÷ 6 = 2.
> Resta: 18 − 2 = **16**.

@ex Un paciente toma un medicamento cada 6 horas y otro cada 8 horas. Si tomó los dos a las 7:00, ¿cuándo vuelven a coincidir?
> Es un problema de "volver a coincidir", así que se usa el MCM.
> 6 = 2·3 y 8 = 2³, entonces MCM = 2³·3 = 24.
> Coinciden 24 horas después: a las **7:00 del día siguiente**.

@x n=1.4166666666666667 tol=0.01
Calcula {2|3} + {3|4}. Escribe el resultado como fracción (ej. 5/6) o decimal.
= MCM de 3 y 4 = 12. 2/3 = 8/12 y 3/4 = 9/12. 8/12 + 9/12 = **17/12** ≈ 1.417.

@x n=1 tol=0
Calcula −2³ + (−3)²
= −2³ = −8 (solo el 2 se eleva). (−3)² = 9. Entonces −8 + 9 = **1**.

@x m
¿Cuál de estos números es el mayor?
+ 5/8
- 0.6
- 3/5
= 5/8 = 0.625; 0.6; 3/5 = 0.6. El mayor es **5/8**.

@x n=24 tol=0
Hay 48 tabletas de un tipo y 72 de otro. Se quieren repartir en frascos con la misma cantidad, sin mezclar tipos y con la mayor cantidad posible por frasco. ¿Cuántas tabletas lleva cada frasco?
= Es un reparto en partes iguales lo más grandes posible, así que se usa el MCD. MCD(48, 72) = **24**.

@q
¿Cuánto es 6 + 4 × 3 − 8 ÷ 2?
+ 14
- 26
- 11
= Primero 4×3 = 12 y 8÷2 = 4; luego 6 + 12 − 4 = 14.

@q
¿Cuál de los siguientes números es irracional?
- √16
- 0.333…
+ √2
= √16 = 4 y 0.333… = 1/3 son racionales. √2 no se puede escribir como fracción.

@q
¿Cuánto es {3|4} ÷ {9|8}?
+ 2/3
- 27/32
- 3/2
= 3/4 × 8/9 = 24/36 = 2/3.

@q
Un camión pasa cada 12 min y otro cada 18 min. Si salen juntos a las 8:00, ¿a qué hora vuelven a coincidir?
+ 8:36
- 8:30
- 9:12
= MCM(12, 18) = 36 minutos, así que coinciden a las 8:36.

@q
¿Qué fracción es igual a 0.125?
+ 1/8
- 1/125
- 12/100
= 0.125 = 125/1000 = 1/8.

@topic pm2 | Razones, proporciones y porcentajes
@desc Regla de tres directa e inversa, porcentajes, aumentos y descuentos sucesivos, reparto proporcional y escalas.

## Razón y proporción

Una **razón** compara dos cantidades por división: si en un grupo hay 12 mujeres y 8 hombres, la razón mujeres:hombres es 12:8 = 3:2. Una **proporción** es una igualdad entre dos razones: {a|b} = {c|d}.

La propiedad fundamental es que ==los productos cruzados son iguales==: a·d = b·c. Con eso despejas cualquier término: si {x|6} = {15|9}, entonces 9x = 90 y x = 10.

## Regla de tres: directa o inversa

Antes de calcular, pregúntate: **si una cantidad aumenta, ¿la otra aumenta o disminuye?**

- **Directa** (más → más): más kilos, más precio; más horas manejando, más distancia. Se multiplica en cruz.
- **Inversa** (más → menos): más trabajadores, menos días; más velocidad, menos tiempo. Se multiplica en línea: el producto se mantiene constante.

Ejemplo inverso: 6 obreros tardan 10 días. El "trabajo total" es 6 × 10 = 60 obrero-días. Con 4 obreros: 60 ÷ 4 = 15 días.

## Porcentajes

"Por ciento" significa "de cada 100". Las tres preguntas típicas son:

| Pregunta | Cómo se hace | Ejemplo |
| ¿Cuánto es el p% de x? | x · p/100 | 15% de 240 = 240 × 0.15 = 36 |
| ¿Qué % es a de b? | (a ÷ b) × 100 | 30 de 120 = 0.25 = 25% |
| ¿De qué número es a el p%? | a ÷ (p/100) | 18 es el 30% de 18 ÷ 0.3 = 60 |

**Aumentos y descuentos con factor:** aumentar 16% es multiplicar por 1.16; descontar 25% es multiplicar por 0.75. Es mucho más rápido que calcular el porcentaje y luego sumarlo o restarlo.

!tip La trampa favorita del examen
Los porcentajes sucesivos ==no se suman==. Un descuento de 20% y luego otro de 10% da 0.8 × 0.9 = 0.72: un descuento total de 28%, no de 30%. Y subir 10% y luego bajar 10% deja el precio en 1.1 × 0.9 = 0.99: 1% menos que al inicio.
!end

## Reparto proporcional

Repartir $1 200 en razón 2:3:5 significa dividir en 2 + 3 + 5 = 10 partes. Cada parte vale 120. Les toca 240, 360 y 600.

## Escalas

Una escala 1:50 000 significa que 1 cm en el mapa equivale a 50 000 cm reales (500 m). Para convertir: multiplica y luego cambia unidades (100 000 cm = 1 km).

!nota En ciencias de la salud
Las dosis por peso (mg/kg) y las concentraciones (mg/ml) son reglas de tres directas. Es muy común que aparezcan en exámenes del área de la salud.
!end

@ex Un medicamento se indica a 15 mg/kg. Un paciente pesa 22 kg y la suspensión trae 250 mg en 5 ml. ¿Cuántos ml necesita? (Ejercicio de práctica, no es una indicación médica.)
> Dosis: 15 × 22 = 330 mg.
> Concentración: 250 mg ÷ 5 ml = 50 mg por ml.
> Volumen: 330 ÷ 50 = **6.6 ml**.

@ex 5 llaves llenan un tanque en 12 horas. ¿Cuánto tardan 3 llaves iguales?
> Menos llaves → más tiempo: es inversa.
> Trabajo total: 5 × 12 = 60 llave-horas.
> 60 ÷ 3 = **20 horas**.

@x n=680 tol=0
Un artículo cuesta $850 y tiene 20% de descuento. ¿Cuánto se paga?
= 850 × 0.80 = **680**.

@x n=65 tol=0
En un grupo de 40 alumnos, 14 son hombres. ¿Qué porcentaje son mujeres? (solo el número)
= Mujeres: 40 − 14 = 26. 26 ÷ 40 = 0.65 = **65%**.

@x n=600 tol=0
Se reparten $1 200 entre tres personas en razón 2:3:5. ¿Cuánto recibe quien recibe más?
= 2 + 3 + 5 = 10 partes; 1200 ÷ 10 = 120 por parte; 5 × 120 = **600**.

@x m
Un precio aumenta 25% y después se le hace un descuento de 20%. Comparado con el precio original, el final es…
+ Igual
- 5% mayor
- 5% menor
= 1.25 × 0.80 = 1.00. El precio queda **igual**.

@q
Un precio sube 10% y después baja 10%. El precio final es…
+ 1% menor que el original
- Igual al original
- 1% mayor que el original
= 1.1 × 0.9 = 0.99, es decir 1% menos.

@q
En un mapa a escala 1:50 000, dos pueblos están a 4 cm. ¿Qué distancia real los separa?
+ 2 km
- 20 km
- 200 m
= 4 × 50 000 = 200 000 cm = 2 000 m = 2 km.

@q
¿Qué porcentaje de 120 es 30?
+ 25%
- 40%
- 36%
= 30 ÷ 120 = 0.25 = 25%.

@q
Si {x|6} = {15|9}, ¿cuánto vale x?
+ 10
- 8
- 22.5
= 9x = 6 × 15 = 90, así que x = 10.

@q
8 máquinas producen 240 piezas en 6 horas. ¿Cuántas piezas producen 10 máquinas en el mismo tiempo?
+ 300
- 192
- 400
= Directa: cada máquina hace 30 piezas; 10 × 30 = 300.

@topic pm3 | Estimación, potencias y notación científica
@desc Redondear para descartar opciones, leyes de exponentes, radicales, notación científica y unidades.

## Estimar antes de calcular

En el EXANI-II las opciones suelen estar lejos entre sí. Redondear antes de operar te permite ==descartar opciones en segundos==. 49.8 × 0.21 ≈ 50 × 0.2 = 10; si las opciones son 1.05, 10.46 y 104.6, ya sabes cuál es (la real es 10.458).

Al estimar, cuida el sentido del redondeo: si redondeas un factor hacia arriba, el resultado queda un poco por encima del real.

## Leyes de los exponentes

| Ley | Ejemplo |
| aᵐ · aⁿ = aᵐ⁺ⁿ | 2³ · 2⁴ = 2⁷ = 128 |
| aᵐ ÷ aⁿ = aᵐ⁻ⁿ | 5⁶ ÷ 5⁴ = 5² = 25 |
| (aᵐ)ⁿ = aᵐⁿ | (x³)² = x⁶ |
| (ab)ⁿ = aⁿbⁿ | (2x)³ = 8x³ |
| a⁰ = 1 (a ≠ 0) | 7⁰ = 1 |
| a⁻ⁿ = 1/aⁿ | 2⁻³ = 1/8 |
| a^(m/n) = ⁿ√(aᵐ) | 8^(2/3) = (∛8)² = 4 |

!tip Error típico
(a + b)² **no** es a² + b². Los exponentes se reparten en productos, no en sumas.
!end

## Radicales

Para simplificar una raíz, busca el mayor cuadrado perfecto que la divida: √72 = √(36·2) = 6√2. Se pueden multiplicar: √3 · √12 = √36 = 6. Solo se suman raíces iguales: 3√2 + 5√2 = 8√2, pero √2 + √3 no se simplifica.

Conviene saber los cuadrados del 1 al 15 (1, 4, 9, …, 196, 225) y los cubos del 1 al 5 (1, 8, 27, 64, 125).

## Notación científica

Un número se escribe como a × 10ⁿ con 1 ≤ a < 10. Si el número es grande, n es positivo; si es pequeño (menor que 1), n es negativo.

- 45 000 000 = 4.5 × 10⁷
- 0.00045 = 4.5 × 10⁻⁴ (el punto se movió 4 lugares a la derecha)

**Multiplicar:** se multiplican los números y se suman los exponentes. (3 × 10⁵)(4 × 10⁻²) = 12 × 10³ = 1.2 × 10⁴. **Dividir:** se dividen los números y se restan los exponentes.

## Prefijos y unidades

| Prefijo | Símbolo | Valor |
| kilo | k | 10³ |
| centi | c | 10⁻² |
| mili | m | 10⁻³ |
| micro | µ | 10⁻⁶ |
| nano | n | 10⁻⁹ |

Ejemplo: 1 cm = 10⁻² m y 1 µm = 10⁻⁶ m, así que en 1 cm caben 10⁴ = 10 000 µm.

@ex Calcula (3 × 10⁵)(4 × 10⁻²) en notación científica.
> Multiplica los números: 3 × 4 = 12.
> Suma los exponentes: 5 + (−2) = 3 → 12 × 10³.
> Ajusta para que el número quede entre 1 y 10: 12 = 1.2 × 10¹, así que el resultado es **1.2 × 10⁴**.

@ex Simplifica 8^(2/3) · 2⁻¹
> 8^(2/3) = (∛8)² = 2² = 4.
> 2⁻¹ = 1/2.
> 4 × 1/2 = **2**.

@x n=8 tol=0
Calcula 2⁵ · 2⁻²
= Se suman exponentes: 2⁵⁺⁽⁻²⁾ = 2³ = **8**.

@x m
Simplifica √72
+ 6√2
- 8√3
- 36√2
= 72 = 36 × 2, así que √72 = √36 · √2 = **6√2**.

@x m
Calcula (8 × 10⁶) ÷ (2 × 10⁻³)
+ 4 × 10⁹
- 4 × 10³
- 6 × 10⁹
= 8 ÷ 2 = 4 y 6 − (−3) = 9: **4 × 10⁹**.

@x n=1429 tol=40
Un glóbulo rojo mide unos 7 µm de diámetro. ¿Aproximadamente cuántos caben en fila en 1 cm?
= 1 cm = 10 000 µm. 10 000 ÷ 7 ≈ **1 429**.

@q
Simplifica (x³)² · x⁻⁴
+ x²
- x
- x¹⁰
= (x³)² = x⁶ y x⁶ · x⁻⁴ = x².

@q
0.00045 en notación científica es…
+ 4.5 × 10⁻⁴
- 4.5 × 10⁻⁵
- 45 × 10⁻⁵
= El punto se mueve 4 lugares a la derecha. 45 × 10⁻⁵ vale lo mismo, pero no está en notación científica porque 45 > 10.

@q
El valor aproximado de 397 × 51 es…
+ 20 000
- 2 000
- 200 000
= 400 × 50 = 20 000 (el valor exacto es 20 247).

@q
¿Cuánto es 27^(2/3)?
+ 9
- 18
- 3
= ∛27 = 3 y 3² = 9.

@q
¿Cuánto es 5⁰ + 2⁻¹?
+ 1.5
- 0.5
- 3
= 5⁰ = 1 y 2⁻¹ = 0.5; la suma es 1.5.

@topic pm4 | Lenguaje algebraico y ecuaciones
@desc Traducir enunciados, productos notables, factorización, ecuaciones lineales, sistemas 2×2 y cuadráticas.

## Traducir del español al álgebra

| Enunciado | Expresión |
| El doble de un número | 2x |
| Un número aumentado en 5 | x + 5 |
| El doble de un número, aumentado en 5 | 2x + 5 |
| El doble de un número aumentado en 5 | 2(x + 5) |
| La mitad de un número disminuida en 4 | x/2 − 4 |
| El cuadrado de la suma de dos números | (a + b)² |
| La suma de los cuadrados de dos números | a² + b² |
| Tres números consecutivos | n, n + 1, n + 2 |
| Un número par / impar | 2n / 2n + 1 |

Fíjate en las comas: cambian por completo lo que se multiplica. El EXANI pone las dos versiones como opciones.

## Productos notables y factorización

- (a + b)² = a² + 2ab + b² · (a − b)² = a² − 2ab + b²
- (a + b)(a − b) = a² − b² (binomios conjugados)
- (x + m)(x + n) = x² + (m + n)x + mn

**Factorizar** es hacer el camino de regreso:

- **Factor común:** 6x² + 9x = 3x(2x + 3)
- **Diferencia de cuadrados:** x² − 49 = (x + 7)(x − 7)
- **Trinomio x² + bx + c:** busca dos números que multiplicados den c y sumados den b. x² − 5x + 6 → −2 y −3 → (x − 2)(x − 3)

## Ecuaciones lineales

El objetivo es dejar la x sola haciendo lo mismo en ambos lados. Orden recomendado: quita paréntesis, quita denominadores multiplicando por el MCM, junta las x en un lado y los números en el otro, y divide.

5(x − 2) = 3x + 4 → 5x − 10 = 3x + 4 → 2x = 14 → x = 7. ==Comprueba siempre:== 5(5) = 25 y 21 + 4 = 25 ✓.

!tip Truco del examen
Si no sabes plantear la ecuación, sustituye cada opción en el enunciado. Con tres opciones, a lo mucho pruebas dos.
!end

## Sistemas de dos ecuaciones

**Reducción (suma y resta):** si un coeficiente es igual con signo contrario, suma las ecuaciones. 2x + y = 11 y x − y = 1 → 3x = 12 → x = 4, y = 3.

**Sustitución:** despeja una variable en una ecuación y sustitúyela en la otra. Es la mejor opción cuando alguna variable ya tiene coeficiente 1.

## Ecuaciones cuadráticas

La forma general es ax² + bx + c = 0. Se resuelven factorizando o con la fórmula general:

x = {−b ± √(b² − 4ac)|2a}

El **discriminante** D = b² − 4ac dice cuántas soluciones reales hay: si D > 0, dos; si D = 0, una; si D < 0, ninguna.

Atajo: en x² + bx + c = 0, las soluciones suman −b y se multiplican c.

@ex Ana tiene el triple de la edad de su hijo. Dentro de 10 años tendrá el doble. ¿Qué edad tiene Ana?
> Edad del hijo: x. Edad de Ana: 3x.
> En 10 años: 3x + 10 = 2(x + 10).
> 3x + 10 = 2x + 20 → x = 10.
> Ana tiene 3 × 10 = **30 años**. Comprobación: en 10 años, 40 = 2 × 20 ✓.

@ex Resuelve el sistema 2x + y = 11, x − y = 1
> La y tiene signos contrarios: suma las ecuaciones.
> 3x = 12 → x = 4.
> Sustituye: 4 − y = 1 → y = 3. Solución: **(4, 3)**.

@x n=7 tol=0
Resuelve 5(x − 2) = 3x + 4
= 5x − 10 = 3x + 4 → 2x = 14 → x = **7**.

@x n=33 tol=0
Tres números consecutivos suman 96. ¿Cuál es el mayor?
= n + (n+1) + (n+2) = 96 → 3n + 3 = 96 → n = 31. Los números son 31, 32 y 33; el mayor es **33**.

@x n=3 tol=0
¿Cuál es la solución mayor de x² − 5x + 6 = 0?
= Se factoriza (x − 2)(x − 3) = 0, así que x = 2 o x = 3. La mayor es **3**.

@x n=15 tol=0
En un cine se vendieron 30 boletos: de adulto a $80 y de niño a $50. Se juntaron $1 950. ¿Cuántos boletos de adulto se vendieron?
= a + n = 30 y 80a + 50n = 1950. Sustituyendo n = 30 − a: 80a + 1500 − 50a = 1950 → 30a = 450 → a = **15**.

@q
(x + 3)² es igual a…
+ x² + 6x + 9
- x² + 9
- x² + 3x + 9
= (a + b)² = a² + 2ab + b², así que 2·x·3 = 6x.

@q
La factorización de x² − 49 es…
+ (x + 7)(x − 7)
- (x − 7)²
- (x + 49)(x − 1)
= Es una diferencia de cuadrados: a² − b² = (a + b)(a − b).

@q
"La mitad de un número disminuida en 4 es 10". ¿Cuál es el número?
+ 28
- 12
- 7
= x/2 − 4 = 10 → x/2 = 14 → x = 28.

@q
Resuelve 3x − 7 = x + 9
+ 8
- 1
- 4
= 2x = 16 → x = 8.

@q
¿Cuántas soluciones reales tiene x² + 2x + 5 = 0?
+ Ninguna
- Una
- Dos
= D = 4 − 20 = −16, que es menor que 0, así que no hay soluciones reales.

@topic pm5 | Geometría, medición y trigonometría básica
@desc Ángulos, áreas, volúmenes, Pitágoras, semejanza, conversiones y razones trigonométricas.

## Ángulos

- Los ángulos interiores de un triángulo suman 180°. En un polígono de n lados suman (n − 2) × 180°: un hexágono suma 720°.
- **Complementarios** suman 90°; **suplementarios** suman 180°.
- Cuando una transversal corta dos paralelas, los ángulos alternos internos son iguales y los colaterales internos suman 180°.

## Perímetros y áreas

| Figura | Área | Perímetro |
| Rectángulo | b × h | 2b + 2h |
| Triángulo | (b × h) / 2 | suma de lados |
| Trapecio | (B + b) × h / 2 | suma de lados |
| Círculo | πr² | 2πr |

!tip Cuidado
La altura de un triángulo siempre es perpendicular a la base, no es un lado inclinado. Y en un círculo, si te dan el diámetro, divídelo entre 2 antes de usar πr².
!end

## Volúmenes y escala

| Cuerpo | Volumen |
| Prisma / cubo | Área de la base × altura (cubo: a³) |
| Cilindro | πr²h |
| Cono / pirámide | ⅓ × área de la base × altura |
| Esfera | ⁴⁄₃πr³ |

**Si todas las medidas se multiplican por k:** las longitudes se multiplican por k, las áreas por k² y los volúmenes por k³. Duplicar la arista de un cubo multiplica su volumen por 8.

**Conversiones clave:** 1 m³ = 1 000 L · 1 L = 1 000 cm³ · 1 cm³ = 1 ml.

## Teorema de Pitágoras y semejanza

En todo triángulo rectángulo, c² = a² + b², donde c es la hipotenusa (el lado opuesto al ángulo recto). Ternas que conviene reconocer: ==3-4-5, 5-12-13, 8-15-17== y sus múltiplos (6-8-10, 9-12-15).

Dos triángulos son **semejantes** si tienen los mismos ángulos. Entonces sus lados son proporcionales. Así se resuelven los problemas de sombras: un poste de 4 m da una sombra de 3 m; un edificio con sombra de 18 m mide 4 × 18/3 = 24 m.

## Trigonometría básica

En un triángulo rectángulo, respecto a un ángulo agudo θ:

- sen θ = cateto opuesto / hipotenusa
- cos θ = cateto adyacente / hipotenusa
- tan θ = cateto opuesto / cateto adyacente

| θ | sen | cos | tan |
| 30° | 1/2 | √3/2 | √3/3 |
| 45° | √2/2 | √2/2 | 1 |
| 60° | √3/2 | 1/2 | √3 |

@ex Una escalera de 13 m se apoya en una pared y su base queda a 5 m de la pared. ¿A qué altura toca la pared?
> La escalera es la hipotenusa: 13² = 5² + h².
> 169 = 25 + h² → h² = 144.
> h = **12 m** (es la terna 5-12-13).

@ex Un tanque cilíndrico tiene 0.5 m de radio y 2 m de altura. ¿Cuántos litros le caben?
> V = πr²h = π(0.5)²(2) = 0.5π m³.
> 0.5 × 3.1416 ≈ 1.571 m³.
> 1 m³ = 1 000 L, así que caben ≈ **1 571 L**.

@x n=42 tol=0
Un triángulo tiene base de 12 cm y altura de 7 cm. ¿Cuál es su área en cm²?
= (12 × 7) / 2 = **42 cm²**.

@x n=720 tol=0
¿Cuánto suman, en grados, los ángulos interiores de un hexágono?
= (6 − 2) × 180 = **720°**.

@x n=8 tol=0
Si la arista de un cubo se duplica, ¿cuántas veces aumenta su volumen?
= El volumen escala con k³: 2³ = **8** veces.

@x n=24 tol=0
Un poste de 4 m da una sombra de 3 m. A la misma hora, un edificio da una sombra de 18 m. ¿Cuántos metros mide el edificio?
= Por semejanza: 4/3 = h/18 → h = **24 m**.

@q
Un triángulo rectángulo tiene catetos de 6 y 8. ¿Cuánto mide la hipotenusa?
+ 10
- 14
- 12
= √(36 + 64) = √100 = 10.

@q
¿Cuál es el área de un círculo de radio 3?
+ 9π
- 6π
- 3π
= πr² = π · 9. (6π sería el perímetro.)

@q
¿Cuál es el complemento de un ángulo de 35°?
+ 55°
- 145°
- 65°
= Los complementarios suman 90°: 90 − 35 = 55. (145° sería el suplemento.)

@q
¿A cuántos cm³ equivalen 2.5 L?
+ 2 500
- 250
- 25 000
= 1 L = 1 000 cm³, así que 2.5 × 1 000 = 2 500.

@q
En un triángulo rectángulo, la hipotenusa mide 10 y uno de sus ángulos agudos mide 30°. ¿Cuánto mide el cateto opuesto a ese ángulo?
+ 5
- 5√3
- 20
= sen 30° = opuesto/10 = 1/2, así que el cateto mide 5.

@topic pm6 | Funciones, gráficas y patrones
@desc Función lineal, pendiente como tasa de cambio, lectura de gráficas, sucesiones y parábolas.

## ¿Qué es una función?

Es una regla que a cada valor de entrada (x) le asigna **un solo** valor de salida (y). Se puede representar con una fórmula, una tabla o una gráfica, y el examen te pide pasar de una a otra.

Evaluar es sustituir: si f(x) = x² − 3x, entonces f(−2) = (−2)² − 3(−2) = 4 + 6 = 10. ==Usa paréntesis al sustituir negativos.==

## La función lineal y = mx + b

- **m (pendiente)** es la tasa de cambio: cuánto cambia y cuando x aumenta 1. Entre dos puntos: m = (y₂ − y₁)/(x₂ − x₁).
- **b (ordenada al origen)** es el valor de y cuando x = 0: el punto (0, b) donde la recta corta el eje y.
- Si m > 0, la recta sube; si m < 0, baja; si m = 0, es horizontal.

Ejemplo cotidiano: un taxi cobra $35 de banderazo más $12 por km, o sea y = 12x + 35. El 12 es la pendiente y el 35 es el valor inicial.

!nota Proporcional o solo lineal
Una relación es **proporcional directa** solo si b = 0 (y = mx): la recta pasa por el origen y y/x es constante. El taxi es lineal, pero no proporcional.
!end

## Leer gráficas

Muchas preguntas son de interpretación. Antes de responder, revisa siempre qué mide cada eje y en qué unidades.

[[fig:temp]]

En esta gráfica de la temperatura de un paciente: sube de las 0 a las 6 h, llega a su **máximo** (39 °C) a las 6 h y baja hasta las 12 h. La subida más rápida está entre las 2 y las 4 h, donde la línea es más empinada. A las 12 h vuelve a 37 °C, igual que al inicio.

Si la gráfica es de **posición contra tiempo**, una recta inclinada significa velocidad constante y una recta horizontal significa que está detenido.

## Sucesiones y patrones

- **Aritmética:** se suma siempre lo mismo (d). aₙ = a₁ + (n − 1)d. En 3, 7, 11, 15, … d = 4, y el término 20 es 3 + 19 × 4 = 79.
- **Geométrica:** se multiplica siempre por lo mismo (r). aₙ = a₁ · rⁿ⁻¹. En 2, 6, 18, 54, … r = 3.
- **Otras:** cuadrados (1, 4, 9, 16), triangulares (1, 3, 6, 10) y diferencias que crecen. Si las diferencias no son constantes, revisa las diferencias de las diferencias.

## Parábolas

y = ax² + bx + c dibuja una parábola. Si a > 0 abre hacia arriba y tiene un mínimo; si a < 0 abre hacia abajo y tiene un máximo. El vértice está en x = −b/(2a). Sirve para problemas de "altura máxima" o "costo mínimo".

@ex Un taxi cobra $35 de banderazo más $12 por km. ¿Cuánto cuesta un viaje de 8 km?
> Función: y = 12x + 35.
> Sustituye x = 8: 12 × 8 + 35 = 96 + 35.
> El viaje cuesta **$131**.

@ex Gimnasio A: $300 de inscripción + $250 al mes. Gimnasio B: sin inscripción, $350 al mes. ¿A partir de qué mes es más barato el A?
> Costo A = 300 + 250m; costo B = 350m.
> Planteamos A < B: 300 + 250m < 350m → 300 < 100m → m > 3.
> A partir del **4.º mes** conviene el A (en el mes 3 cuestan lo mismo: $1 050).

@x n=2 tol=0
¿Cuál es la pendiente de la recta que pasa por (2, 5) y (6, 13)?
= (13 − 5)/(6 − 2) = 8/4 = **2**.

@x n=486 tol=0
En la sucesión 2, 6, 18, 54, … ¿cuál es el sexto término?
= Es geométrica con r = 3: 2 · 3⁵ = 2 · 243 = **486**.

@x n=10 tol=0
Si f(x) = x² − 3x, ¿cuánto vale f(−2)?
= (−2)² − 3(−2) = 4 + 6 = **10**.

@x n=6 tol=0
En la gráfica de temperatura de la lección, ¿a qué hora se alcanza la temperatura máxima? (solo el número)
= El punto más alto (39 °C) está a las **6 h**.

@q
¿En qué punto corta el eje y la recta y = −2x + 4?
+ (0, 4)
- (4, 0)
- (0, −2)
= Con x = 0, y = 4. (El punto (2, 0) sería el corte con el eje x.)

@q
¿Cuál tabla muestra una relación de proporcionalidad directa? (x = 1, 2, 3)
+ y = 3, 6, 9
- y = 4, 5, 6
- y = 3, 5, 7
= Solo en la primera y/x es constante (3).

@q
¿Qué número sigue en 1, 4, 9, 16, 25, …?
+ 36
- 30
- 35
= Son los cuadrados perfectos: 6² = 36.

@q
Un auto se mueve a velocidad constante. Su gráfica de posición contra tiempo es…
+ Una recta inclinada
- Una recta horizontal
- Una parábola
= La posición cambia lo mismo en cada unidad de tiempo, así que la pendiente es constante.

@q
Si la pendiente de una recta es 0, la recta es…
+ Horizontal
- Vertical
- Diagonal
= No hay cambio en y, así que es horizontal.

@topic pm7 | Estadística y probabilidad
@desc Media, mediana, moda, promedio ponderado, gráficas, probabilidad y conteo.

## Medidas de tendencia central

- **Media (promedio):** suma de los datos ÷ cuántos son.
- **Mediana:** el dato de en medio ==después de ordenar==. Si hay una cantidad par de datos, es el promedio de los dos centrales.
- **Moda:** el dato que más se repite (puede haber varias o ninguna).
- **Rango:** el mayor menos el menor. Mide qué tan dispersos están los datos.

La media se deja arrastrar por valores extremos. En 2, 3, 3, 5, 100 la media es 22.6, pero la mediana (3) representa mucho mejor al grupo.

## Promedio ponderado

Cuando no todo vale lo mismo, se multiplica cada valor por su peso y se suma: examen 60% con 7 y tareas 40% con 10 da 0.6 × 7 + 0.4 × 10 = 4.2 + 4 = 8.2.

**¿Cuánto necesito sacar?** Si quieres promedio 8 en 4 exámenes, necesitas que sumen 32. Resta lo que ya llevas.

## Tablas y gráficas

Para una gráfica circular, cada categoría ocupa un ángulo de (porcentaje × 360°): 25% equivale a 90° y 10% a 36°. En las gráficas de barras, revisa si el eje empieza en 0, porque si no, las diferencias se ven exageradas.

## Probabilidad

P(evento) = casos favorables ÷ casos posibles. Siempre está entre 0 (imposible) y 1 (seguro).

- **Complemento:** P(no A) = 1 − P(A). Es útil cuando contar "lo que no" es más fácil.
- **Eventos independientes** (y): P(A y B) = P(A) × P(B). Tres águilas seguidas: ½ × ½ × ½ = ⅛.
- **Eventos excluyentes** (o): P(A o B) = P(A) + P(B).

Con dos dados hay 6 × 6 = 36 resultados. Suman 7 en seis casos: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). La probabilidad es 6/36 = 1/6.

## Técnicas de conteo

- **Principio multiplicativo:** 3 entradas, 4 platos fuertes y 2 postres dan 3 × 4 × 2 = 24 menús.
- **Permutaciones (importa el orden):** 4 personas en 4 sillas: 4! = 4 × 3 × 2 × 1 = 24.
- **Combinaciones (no importa el orden):** elegir 2 de 5 personas para un comité: (5 × 4)/2 = 10.

!tip ¿Importa el orden?
Presidente y secretario: sí importa (permutación). Un equipo de dos personas: no importa (combinación).
!end

@ex Para los datos 4, 8, 6, 5, 3, 8, 9 calcula media, mediana, moda y rango.
> Ordena: 3, 4, 5, 6, 8, 8, 9.
> Media: 43 ÷ 7 ≈ 6.14.
> Mediana: el 4.º dato = 6. Moda: 8. Rango: 9 − 3 = 6.

@ex Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea 7?
> Casos posibles: 6 × 6 = 36.
> Casos favorables: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) = 6.
> P = 6/36 = **1/6**.

@x n=8 tol=0
¿Cuál es la media de 7, 9, 10, 6 y 8?
= 40 ÷ 5 = **8**.

@x n=9.5 tol=0
Necesitas promedio de 8 en cuatro exámenes. Llevas 7, 7.5 y 8. ¿Cuánto necesitas en el cuarto?
= Se necesita que sumen 32. Llevas 22.5, así que te falta **9.5**.

@x n=0.5 tol=0.001
Una urna tiene 5 canicas rojas, 3 azules y 2 verdes. ¿Cuál es la probabilidad de sacar una que NO sea roja? (fracción o decimal)
= No rojas: 5 de 10, así que P = **1/2** = 0.5.

@x n=90 tol=0
En una gráfica circular, una categoría representa el 25%. ¿Cuántos grados ocupa?
= 0.25 × 360 = **90°**.

@q
Para los datos 2, 3, 3, 5, 100, ¿qué medida representa mejor al grupo?
+ La mediana
- La media
- El rango
= El 100 jala la media hasta 22.6; la mediana (3) no se ve afectada.

@q
Se lanza una moneda 3 veces. ¿Cuál es la probabilidad de obtener 3 águilas?
+ 1/8
- 1/6
- 1/3
= Son eventos independientes: (1/2)³ = 1/8.

@q
¿Cuál es la mediana de 12, 5, 9, 20?
+ 10.5
- 11.5
- 9
= Ordenados quedan 5, 9, 12, 20; (9 + 12)/2 = 10.5.

@q
¿De cuántas formas se pueden sentar 4 personas en 4 sillas en fila?
+ 24
- 16
- 12
= 4! = 24.

@q
El examen vale 60% y las tareas 40%. Si sacaste 7 en el examen y 10 en tareas, tu calificación es…
+ 8.2
- 8.5
- 7.8
= 0.6 × 7 + 0.4 × 10 = 8.2.

