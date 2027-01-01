# Cartas en cifra de Alonso de Cárdenas, embajador en Londres, al duque del Infantado, 1650-1653: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1650).**

> **Estado:**
> - **Dos claves reconstruidas y probadas**, cada una con su predicción sellada antes de mirar:
>   - la tabla A (septiembre a noviembre de 1650) lee tres cartas que no se usaron para sacarla, con el 89-90 % de su letra;
>   - la tabla B (desde noviembre de 1650 hasta 1653) lee dos cartas apartadas desde el principio, con el 81 %.
> - **Cada carta tiene su descifrado de la época** detrás. Lo nuevo es la clave y el sistema, no el contenido.
> - **La tabla A ya la había reconstruido Brice Dudout**, sin que lo supiéramos: es la clave K2 de [`albornoz1648`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/albornoz1648) de
>   Cyphersolver, sacada de un papel de 1649 de la embajada en Roma. Las dos reconstrucciones se confirman una a otra. De la tabla B no
>   hemos encontrado ninguna lectura anterior. Ficha en Cyphersolver: [`cardenas1650`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/cardenas1650). Avisado en Cyphersolver (<!-- aviso -->[aviso 4794](https://github.com/dbourdeau/cyphersolver/issues/4794); antes, reservada en el [aviso 4743](https://github.com/dbourdeau/cyphersolver/issues/4743)<!-- /aviso -->).
>   **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) ·
[Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) ·
[Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 29 de diciembre de 2026.*

Entre 1650 y 1653 **Alonso de Cárdenas**, embajador de Felipe IV en Londres, escribía cada semana al **duque del Infantado**, embajador
en Roma y luego virrey de Sicilia. Se conservan 37 cartas en el Archivo Histórico de la Nobleza (Toledo), OSUNA,CT.13,D.1(1-37), que el
Ministerio de Cultura publica en PARES. Treinta y seis llevan una parte en cifra y, detrás, el descifrado que hizo la secretaría del duque.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estas cartas del siglo XVII.

![A la izquierda, renglones de cifra con números y sílabas, como «et 60 es 173 53 40 55»; a la derecha, en letra corriente, «De aqui lo que se offrece decir a V.E. es que el Rey no ha salido de Escocia»](docs/img/cartas_1650_cifra_y_descifrado.jpg)

*Carta 11, del 11 de noviembre de 1650. A la izquierda, el principio de la cifra (imagen 63 del visor); a la derecha, el principio del
descifrado de la época (imagen 66). Ministerio de Cultura. Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37), PARES 3939367;
recortado.*

### Lo que sabemos

- **Hay dos tablas, no una** (comprobado): la carta del 4 de noviembre de 1650 se lee con la tabla A (0,87) y la del 11 de noviembre ya
  no (0,17); con la tabla B da 0,87. El cambio cae entre esas dos fechas, y la tabla B sigue en uso en 1653.
- **Las dos son de la misma familia** (comprobado en las pruebas):
  - una **sílaba escrita** de consonante y vocal se lee con otra consonante y la misma vocal: en la tabla B, `no` = «co», `pe` = «de»,
    `ga` = «la»;
  - los **números de dos cifras** van en filas de cinco: en la tabla B, 50-54 = na ne ni no nu;
  - un **nomenclátor** da números propios a palabras frecuentes: en la tabla B, 60 = «que», 173 = «rey», 174 = «reyno»;
  - hay **signos sin valor**, como el 8 cruzado, que abre y cierra los pasajes.
- **Las tablas leen texto que no se usó para sacarlas** (comprobado): pruebas 1 y 2, abajo.

### Lo que no sabemos

- Las palabras del nomenclátor que salen pocas veces. El alineador daba algunas en trozos (161 = «ortug»); se juntaron 14 como edición
  (`resultados/tabla_b_v2_palabras.tsv`), pero otras raras pueden seguir partidas (160 = «port»).
- Si el descifrador de la época se equivocó u omitió algo: no lo hemos comparado letra a letra.
- Si estas tablas son parientes de las de Londres de 1624 y 1687, de la misma serie: no lo hemos medido.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Tras la ejecución de Carlos I, Inglaterra era una república, y España fue de las primeras potencias en tratar con ella. Cárdenas informa al duque del Infantado, embajador en Roma y luego virrey de Sicilia, de la guerra de Escocia, de los tratos con Portugal y Francia y, en 1653, de la guerra con Holanda.

**Qué preocupaba.** Que Londres reconociera al «tirano de Portugal» y se arreglara con Francia mientras España perdía la ocasión. Al principio el Parlamento ni siquiera admitía a Cárdenas como embajador: le abría el correo. Y la muerte en Madrid del residente inglés, sin castigo, lo enturbiaba todo.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_(Vel%C3%A1zquez).jpg"><img src="docs/img/retratos/1629_felipe_iv.jpg" width="110" alt="Retrato de Felipe IV"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Felipe_IV_de_Espa%C3%B1a">Felipe IV</a></b><br>rey; Cárdenas es su embajador</sub></td>
</tr>
</table>

- *Escribe:* **[Alonso de Cárdenas](https://es.wikipedia.org/wiki/Alonso_de_C%C3%A1rdenas_%28embajador%29)** (h. 1592-1664), embajador de Felipe IV en Londres, donde siguió después de la ejecución de Carlos I.
- *Recibe:* el **[duque del Infantado](https://es.wikipedia.org/wiki/Ducado_del_Infantado)** (el título), Rodrigo de Sandoval y Mendoza: en 1650, como embajador en Roma; en 1653, en Palermo y Mesina (inferido por las cubiertas).
- *Se menciona a:* **[Oliver Cromwell](https://es.wikipedia.org/wiki/Oliver_Cromwell)**, de la campaña de Escocia de 1650 a la disolución del Parlamento en 1653; **[Carlos II](https://es.wikipedia.org/wiki/Carlos_II_de_Inglaterra)**, rey en Escocia; **[Anthony Ascham](https://es.wikipedia.org/wiki/Anthony_Ascham)**, el residente inglés muerto en Madrid en 1650; el «tirano de Portugal», Juan IV de Braganza; Mazarino; los diputados de Holanda; los enviados de Portugal.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Felipe IV:** Diego Velázquez, 1644; Frick Collection. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_%28Vel%C3%A1zquez%29.jpg)

</details>

<!-- /contexto -->

## Qué dicen, en español y en inglés

La lectura comentada, carta por carta, está en [`lectura_cartas_cardenas_1650.md`](lectura_cartas_cardenas_1650.md) (en inglés,
[`lectura_cartas_cardenas_1650.en.md`](lectura_cartas_cardenas_1650.en.md)).

**En español.** En 1650 la república inglesa no reconoce a Cárdenas como embajador: le abren el correo y tardan meses en admitir su
carta de creencia. Las cartas siguen la campaña de Cromwell en Escocia y el gran temor del embajador: que Londres reconozca al
«tirano de Portugal» y se arregle con Francia, mientras España pierde la ocasión. Las de 1653 siguen la guerra con Holanda, las
negociaciones de paz, la plata española apresada por barcos ingleses y el gobierno de Cromwell, hasta la disolución del Parlamento
en diciembre.

**In English.** In 1650 the English republic does not recognise Cárdenas as ambassador: his post is opened and his letter of credence
is only admitted months later. The letters follow Cromwell's campaign in Scotland and the ambassador's great fear: that London will
recognise the «tyrant of Portugal» and settle with France, while Spain lets the chance slip. Those of 1653 follow the war with Holland,
the peace talks, the Spanish silver seized by English ships and Cromwell's government, up to the dissolution of Parliament in December.

**Un renglón de ejemplo** (carta 11, renglón 2 de la cifra):

| | Texto |
|:---:|:---:|
| Cifra | `et 60 es 173 53 40 55 gi po pe et no ni L? 56 lu a go r` |
| Tabla B, signo a signo | es que el rey no a sa li do de es co ci a se gu n lo s |
| Descifrado de la época | es que el Rey no ha salido de Escocia, segun los |

<!-- clave -->

## La clave y el sistema de cifrado

La embajada usó dos tablas de la misma familia: hasta el 4 de noviembre de 1650, la A; desde el 11 de noviembre, la B. En las dos, la sílaba escrita cambia la consonante y conserva la vocal, los números de dos cifras van en filas de cinco y hay un nomenclátor de palabras y signos sin valor. Lo que sigue lo escribe `analisis/clave_en_readme_v3.py` desde las tablas selladas y sus ediciones posteriores; no se corrige a mano. Un «·» en la tabla quiere decir «cualquier vocal».

#### Tabla A: del 7 de septiembre al 4 de noviembre de 1650 (cartas 1-10)

**Sílabas escritas.** Una sílaba de consonante y vocal se lee con otra consonante y la misma vocal:

| Se escribe | Se lee | Ejemplo |
|:---:|:---:|:---:|
| `d·` | b· | `da` = ba |
| `l·` | p· | `la` = pa |
| `m·` | c· | `ma` = ca |
| `n·` | d· | `na` = da |
| `r·` | s· | `ra` = sa |
| `t·` | m· | `ta` = ma |
| `x·` | h· | `xa` = ha |

**Sílabas al revés.** Una sílaba de vocal y consonante cambia la consonante final:

| Se escribe | Se lee | Ejemplo |
|:---:|:---:|:---:|
| `·l` | ·s | `el` = es |
| `·r` | ·n | `er` = en |
| `·t` | ·l | `et` = el |

**Números por filas de cinco.** El primero de la fila da la consonante y el puesto da la vocal (a, e, i, o, u):

| Fila | Se lee |
|:---:|:---:|
| 25-29 | fa fe fi fo fu |
| 30-34 | ga ge gi go gu |
| 35-39 | la le li lo lu |
| 40-44 | na ne ni no nu |
| 45-49 | ra re ri ro ru |
| 50-54 | ta te ti to tu |
| 57-61 | ja je ji jo ju |

**Letras, números y signos sueltos**: `2` n · `3` a · `4` s · `6` i · `7` v · `18` l · `19` m · `43` no · `55` que · `60` jo · `98` lo · `e` n · `f` o · `g` y · `ig` m · `m` r · `m4` lla · `m=` rr · `n` s · `p` x · `q` y · `t` c · `u` d · `van` rey · `x` e · `y` f

**Sílabas que no siguen su fila**: `da` ba · `de` be · `fe` che · `fo` yo · `lo` po · `pe` ye · `po` yo · `pu` yu · `qi` ne · `si` te · `so` ta · `ti` mi · `xe` ce

**Nomenclátor: palabras con signo propio**: `10` aviso · `70` bien · `72` buenos · `74` como · `75` consejo · `85` consideracion · `93` conveniente · `124` ellos · `135` hecho · `136` particular · `144` mucho · `153` orden · `163` otra · `176` particular · `177` para · `179` quenta · `180` quanto · `192` resolucion · `207` señor · `2ot` satisfacion · `D` ingles · `dil` su magestad · `dol` estado · `fal` flandes · `fil` francia · `fol` frances · `gi` catolico · `go` ciudad · `gos` gente · `gu` guerra · `gus` guerra · `hac` haviendo · `lot` carta · `mil` mente · `mol` medio · `mul` ministro · `pol` portugal · `poz` portugal · `rog` secretaria · `sil` su magestad · `t-` aquello · `ten` tiempo · `tin` todos · `tos` trata · `vin` v.e.

**Signos sin valor** (nulos o de puntuación): `/` · `4*`

*La tabla A se cerró y se selló antes de la prueba 1. Después, como edición, se añadieron pe = ye, 2 = n y 4 = s, tres valores de la clave K2 de Cyphersolver (`albornoz1648`) que suben un poco el parecido (`resultados/edicion_tabla_a_v3.txt`), y siete más con la carta de Laura y K2c: 153, 179, 180, hac, p, sil y pu (`resultados/edicion_tabla_a_v4.txt`). Las equivalencias de palabra con pocos casos son menos seguras.*

#### Tabla B: del 11 de noviembre de 1650 a diciembre de 1653 (cartas 11-37)

**Sílabas escritas.** Una sílaba de consonante y vocal se lee con otra consonante y la misma vocal:

| Se escribe | Se lee | Ejemplo |
|:---:|:---:|:---:|
| `c·` | j· | `ca` = ja |
| `d·` | d· | `da` = da |
| `f·` | y· | `fa` = ya |
| `g·` | l· | `ga` = la |
| `l·` | g· | `la` = ga |
| `m·` | c· | `ma` = ca |
| `n·` | c· | `na` = ca |
| `p·` | d· | `pa` = da |
| `r·` | t· | `ra` = ta |
| `s·` | r· | `sa` = ra |
| `x·` | c· | `xa` = ca |
| `y·` | p· | `ya` = pa |

**Sílabas al revés.** Una sílaba de vocal y consonante cambia la consonante final: `ac` an · `as` al · `at` as · `ec` en · `es` el · `et` es · `ic` in · `oc` on · `ot` os · `uc` un · `us` ul

**Números por filas de cinco.** El primero de la fila da la consonante y el puesto da la vocal (a, e, i, o, u):

| Fila | Se lee |
|:---:|:---:|
| 30-34 | ba be bi bo bu |
| 35-39 | fa fe fi fo fu |
| 45-49 | ma me mi mo mu |
| 50-54 | na ne ni no nu |
| 55-59 | sa se si so su |
| 95-99 | na ne ni no nu |

**Letras, números y signos sueltos**: `2` a · `3` a · `7` s · `8` b · `9` y · `10` n · `13` p · `16` i · `17` l · `20` l · `22` n · `23` p · `25` t · `26` x · `38` f · `40` a · `41` e · `42` i · `43` mi · `44` u · `60` que · `66` bi · `76` di · `79` d · `85` as · `93` el · `97` el · `120^+` pe · `141)` mto · `14^+` d · `2+` os · `20i` be · `2^+` dos · `3-` l · `36-` e · `3i` be · `4i` e · `5-` so · `60÷` qui · `6^+` e · `8^+` qua · `C_` a · `Ja` d · `L` a · `Lu` gu · `O_` lga · `P_` aq · `X` o · `a` n · `ae` an · `b-+` co · `d` b · `den` u · `don` en · `e` m · `ee` en · `er` uga · `et-` es · `f` l · `fen` anc · `ff` nz · `g` y · `h` g · `h-` g · `i` e · `ie` in · `l` x · `loi` b · `m` e · `miu` ci · `n` f · `o` a · `o^{8}` u · `oen` des · `p` i · `por` dos · `q` d · `r` s · `rim` ti · `s` t · `u` r · `ue` un · `x` o · `y` z · `{` a · `÷` ui

**Sílabas que no siguen su fila**: `ma` ma · `me` em · `qi` e

**Nomenclátor: palabras con signo propio**: `67` buena · `83` spana · `84` anol · `98` stado · `108` genl · `109` guera · `111` c · `112` guera · `113` go · `118` ingles · `141` mento · `142` medio · `143` ministro · `144` negocio · `145` acion · `147` sario · `150` nabio · `156` tro · `157` ange · `160` port · `161` portugues · `162` portugues · `167` probincia · `168` paz · `169` per · `170` puert · `173` rey · `174` reyno · `177` repca · `180` sumagd · `193` tpo · `194` todo · `196` tambien · `201` e · `611` trata · `20-` ando · `37-` acer · `3^8-` tres · `4^+` uatro · `9-` como · `D` rmada · `bi` trata · `bl` trata · `dan` landa · `g-` como · `oan` olan · `oon` orden · `pun` araqu · `ral` resol · `san` sobre · `sen` serbo · `son` isfac · `til` trata · `tu` trata

**Signos sin valor** (nulos o de puntuación): `4` · `6` · `8-` · `∧`

*La tabla B es la sellada (`resultados/em_B_todas.tsv`, la de la prueba 2) con una edición posterior: el alineador repartía algunas palabras del nomenclátor entre signos vecinos (161 = «ortug», con la p en el signo de antes), y se juntaron las 14 que suben el parecido con el descifrado de la época (`resultados/tabla_b_v2_palabras.tsv`, `resultados/edicion_tabla_b_v2.txt`). Otros signos que salen pocas veces pueden seguir dando trozos (por ejemplo, 160 = «port»). Dos valores dependen del signo anterior: 169 tras 120^+ se lee «r» («per»), y ro tras ro no añade nada. Solo se listan los signos vistos al menos dos veces y con un valor que gana en el 35 % de los casos o más.*

<!-- /clave -->

## Cambios recientes y conclusiones

### La tabla A servía también en Génova, y siete valores nuevos · 1 de enero de 2027

Diego de Laura, secretario de la embajada en Génova, escribió el 18 de marzo de 1650 con la misma tabla A:
[carta-laura-1650](https://github.com/coforfe/carta-laura-1650). Como esa carta tiene copia en claro, da el valor de signos que aquí
estaban vacíos. Cuatro se confirman en estas cartas, con el descifrado de la época delante, y un quinto con una excepción:

| Signo | Vale | Dónde se ve aquí |
|:---:|:---:|:---|
| 153 | orden | «ordenes», «por su orden», «en orden a», «de la orden» (cartas 6, 9 y 10) |
| 180 | quanto | «en quanto pudiese», «quanto se continuan», «quanto puedo», «quanto pudiere» (cartas 3, 4 y 9) |
| 179 | quenta | «dado ya quenta» (carta 7) |
| hac | haviendo | «haviendo pedido» (carta 10) |
| p | x | «expugnacion», «exito», «experiencias», «execucion» (cartas 9 y 10); en contra, «protesto» (carta 3) |

Con ellos entran *sil* = su Magestad, que ya estaba en la ampliación K2c de Brice Dudout, y *pu* = yu («ayudara», carta 9, una sola vez). Es una
edición, no una prueba: el parecido de las cartas 1-10 pasa de 0,8789 a 0,8813 (`resultados/edicion_tabla_a_v4.txt`). De Laura queda fuera
209 = secretario, que aquí no sube el parecido. Los sitios, uno a uno, están en `resultados/atestacion_valores_a_v4.tsv`.

Ese archivo recoge además *xo* = ho («hostilidad», «homicidios», «ahorcados», «Orcades») y *xu* = hu («huviera», «humillaba», «hubo»; en contra,
«hara»), dos valores que la tabla A ya daba y que en la carta del 24 de noviembre de 1649 de la carpeta
[`penaranda1649`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/penaranda1649) seguían sin confirmar.

### La tabla B servía también en Milán y Nápoles · 1 de enero de 2027

La misma clave aparece en dos cartas de 1650 y 1651 entre el marqués de Caracena, gobernador de Milán, y el conde de Oñate, virrey de
Nápoles: [cartas-caracena-onate-1650](https://github.com/coforfe/cartas-caracena-onate-1650). No era, por tanto, solo la cifra de la embajada de Londres. Aplicada sin cambiar nada,
coincide en un 88 % con la copia en claro de la carta de Oñate; la mejor de 200 tablas barajadas, en un 45 %.

Con las dos series juntas se ha repetido la alineación, palabra por palabra, y unos 35 signos que no tenían valor o tenían solo un trozo
de la palabra quedan añadidos o corregidos. Los más usados:

| pon | fan | b- | q-, g- | 190 | tal | pen | ft | 38- | 33-, 37-, 77- | 187 | tt- | P | oin |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| para | Francia | consejo | como | señor | tanto | particular | conveniencia | habiendo | hacer | satisfacción | cual | aquella | ocasión |

También «156» es «otro» (antes «tro»), y la fila *xa, xe, xi, xo* es «cha, che, chi, cho». La lista completa, con los recuentos, está en
[`valores_para_cardenas_B.tsv`](https://github.com/coforfe/cartas-caracena-onate-1650/blob/main/resultados/valores_para_cardenas_B.tsv). La tabla de más arriba sigue siendo la v2: no se
ha vuelto a medir con estos valores.

### Corregida la revisión de los 14 descifrados · 29 de diciembre de 2026

![Tres renglones: lo que decía la copia y lo que dicen la foto y la clave](docs/img/segunda_lectura_ejemplos.png)

*Renglones de las cartas 28 y 26: la copia y la segunda lectura. Ministerio de Cultura. Archivo Histórico de la Nobleza,
OSUNA,CT.13,D.1(1-37), PARES 3939367.*

- **La revisión de dudas que publicamos este mismo día tenía muchos errores nuestros.** Habíamos seguido la copia del lector sin compararla
  con la clave del renglón entero. No hay que usar `descifrados_revision_v1.tsv`: la sustituye `resultados/descifrados_revision_v2.tsv`.
- **Qué hemos hecho:** releer enteros los 14 descifrados (428 renglones) en la foto, con toda la clave del renglón al lado. El texto
  completo está en `resultados/descifrados_segunda_lectura_v2.txt`.
- **De las 140 dudas que dábamos por resueltas, 59 estaban mal,** 63 quedan igual y 18 se afinan. De las 46 que dejábamos dudosas, 45 tienen
  ya lectura.
- **Ahora, de las 186:** 151 se leen en la foto y la clave da lo mismo, 24 se leen solo en la foto, 10 son probables y 1 sigue dudosa (si la
  armada iba a salir con 80 navíos o con 180).
- **«Juamo» no es nadie:** es *su amo*, el rey de Portugal, en las cartas 24 y 28. «Ramo», en la 27, también.
- **142 errores de copia que nadie había marcado** (`resultados/descifrados_correcciones_no_marcadas_v2.tsv`). Los que cambian el sentido:
  *los acreedores*, no «los Sacerdotes» (26); *200 mil escudos*, no 30 mil (28); *el Francés*, no «Olanda» (28); el lunes *30 de junio*, no
  23 (19); *la afrenta y la injuria* que los príncipes hacían al Parlamento (7).
- **Cambian dos resúmenes** de la [lectura comentada](lectura_cartas_cardenas_1650.md): en la carta 34 la negociación con Holanda va *muy
  viva*, no lenta; y la 27 no habla de un castigo, sino del suceso de Trápani entre un capitán inglés y el joven Van Tromp.
- **Límites.** Esta lectura se ha hecho conociendo la clave: es edición, no prueba, y no cambia el resultado de las pruebas 1 y 2 ni la
  columna «parecido», que siguen medidas con la copia primera. La hizo un solo lector (una sesión de Claude Code) y ninguna persona la ha
  revisado. La tabla B se sacó con las copias primeras, con estos errores dentro: habría que repetirla.

### La tabla A ya existía: es la K2 de Brice Dudout · 29 de diciembre de 2026

- Cyphersolver ha registrado estas cartas como [`cardenas1650`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/cardenas1650) y ha repetido las 36 medidas de parecido con su propio programa.
- Al hacerlo vio que **la tabla A es la clave K2 de [`albornoz1648`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/albornoz1648)**, que Brice Dudout reconstruyó en octubre desde un papel de
  1649 para la embajada en Roma. Coinciden 81 de los 91 signos que tienen las dos (comprobado aquí con la columna K2 de su `key_A.tsv`, que junta la K2
  y sus adiciones K2b, igualando u/v e i/j; otros 5 solo cambian b por v: da, de, di, do, du). Que la K2 sin cambios dé de 0,76 a 0,86
  en nuestras cartas 1 a 10 lo dice Cyphersolver (NO VERIFICADO aquí).
- Las dos reconstrucciones se hicieron por separado, así que se confirman una a otra. Además muestran que Londres y Roma usaban la misma
  cifra hasta noviembre de 1650 (inferido por Cyphersolver).
- **La tabla B es nueva:** no le conocemos lectura anterior.
- Respuesta completa en el [aviso 4794](https://github.com/dbourdeau/cyphersolver/issues/4794).
- **Lo que proponía Cyphersolver, hecho como edición** (no son pruebas: las cartas ya se usaron), con la regla de que un valor entra
  solo si sube el parecido con el descifrado de la época:
  - **Cinco valores de la K2** que la tabla A dejaba sin valor: entran pe = ye, 2 = n y 4 = s; a = h y 12 = d no cambian nada. Son signos
    raros: el parecido de las cartas 1-10 pasa de 0,8785 a 0,8789 (`resultados/edicion_tabla_a_v3.txt`).
  - **Palabras partidas en la tabla B:** el emparejamiento automático repartía algunas palabras del nomenclátor entre signos vecinos
    (161 = «ortug», con la p en el signo de antes). Juntadas, entran 14, entre ellas 161 y 162 = *portugues*, 118 = *ingles*,
    143 = *ministro*, 144 = *negocio* y 167 = *probincia*. El parecido de las cartas de la tabla B pasa de 0,836 a 0,845
    (`resultados/edicion_tabla_b_v2.txt`, `tabla_b_v2_palabras.tsv`).
  - **Las dudas de los 14 descifrados** (*esta primera revisión tenía errores; vale la del apartado de encima*)**:** hoja de trabajo con las 268 palabras marcadas «[?]» y lo que da la clave en cada sitio
    (`resultados/hoja_dudas_descifrados_v1.txt`). La clave es una pista; para corregir la copia hace falta verlo en la foto. **Revisadas
    las 14 cartas con las fotos** (`resultados/descifrados_revision_v1.tsv`, 186 sitios, porque algunas dudas vecinas van juntas): 73
    quedan resueltos con la foto y la clave a la vez, 67 con la foto sola y 46 siguen dudosos. Ejemplos: en la carta 29, lo que se había
    copiado como «frutos» es *son tan difficultosos*; en la carta 26, «a la Corona» es *la Vitoria* (la clave da «vit»); en la carta 7,
    la duda de 042_02 es *sufrirles sus demasias*; en la carta 34, «proseguía» es *quedaua*. Las copias de los lectores no se cambian:
    las decisiones, cada una con su motivo, van en ese archivo. La carta 26 ya estaba gastada en la prueba 2: allí solo se corrige la copia.

### Las dos claves de la embajada de Londres, reconstruidas y probadas · 28 de diciembre de 2026

![Cifra de la carta 11 y su descifrado de la época](docs/img/cartas_1650_cifra_y_descifrado.jpg)

*Carta 11 (11-XI-1650), la primera escrita con la tabla B. Ministerio de Cultura. Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37),
PARES 3939367; recortado.*

- Transcribimos la cifra y el descifrado de la época de las 36 cartas cifradas.
- La embajada cambió de tabla entre el 4 y el 11 de noviembre de 1650.
- Las dos tablas, reconstruidas desde los pares cifra-descifrado, leen cartas que no se usaron para sacarlas: 0,89-0,90 la A y 0,81 la B.
- Leídas todas las cartas con su tabla, el parecido con el descifrado va de 0,77 a 0,95.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Veredicto |
|:---:|:---|:---:|:---:|
| 1 | ¿La tabla A, cerrada y sellada, lee las cartas 3, 4 y 5? | 0,891 · 0,886 · 0,898 (umbral 0,688) | **Confirmada** |
| 2 | ¿La tabla B lee las cartas apartadas 13 y 26? | 0,810 · 0,805 (umbral 0,531); la 13 con la tabla A, 0,191 | **Confirmada** |

Las fichas completas, con controles y predicciones selladas, están en
[`informe_cartas_cardenas_1650.md`](informe_cartas_cardenas_1650.md).

## Límites

- **Un solo lector por carta.** La cifra de cada carta la copió un solo lector (Claude o un subagente que no veía la clave). Falta un
  segundo lector y una versión de consenso.
- **El parecido mide la letra, no el sentido.** El 10-20 % que falta mezcla errores de copia, signos dudosos, palabras del nomenclátor
  con pocos casos y ortografía.
- **La tabla B** tiene 226 signos con valor. Los de pocos casos, sobre todo los números de 100 a 199, son menos seguros.
- **El contenido ya se conocía:** cada cifra tiene su descifrado de la época. No hemos leído ningún pasaje que no lo tuviera.

## Cómo reproducirlo

Los programas solo leen las transcripciones de estas cartas. Las fotos no van en el repositorio: se descargan de PARES, como explica
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba_cotejo.py . comprobar
python3 -I analisis/prueba_tabla_b.py . comprobar
python3 -I analisis/leer_todas.py .
python3 -I analisis/clave_en_readme_v3.py .
```

## Licencia y créditos

- **Fotos:** Ministerio de Cultura. Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37),
  [PARES 3939367](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939367). Documentos de dominio público que
  «pueden reproducirse y utilizarse sin permiso previo», citando la fuente.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcripción, tablas y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
