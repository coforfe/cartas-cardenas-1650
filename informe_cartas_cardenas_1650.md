# Cartas de Alonso de Cárdenas al duque del Infantado (Londres, 1650 y 1653)

Archivo Histórico de la Nobleza (AHNOB), OSUNA,CT.13,D.1(1-37). PARES 3939367.
Visor: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3939367

## Estado (2026-12-28)

- Proyecto empezado hoy, en paralelo con el hilo que trabaja otras cartas.
- **Inventario hecho en el visor** sin descargar nada: `resultados/inventario_visor_v1.csv` (SHA-256 `e1850fa6…6ea28`).
- **Las 198 imágenes descargadas** con permiso de la persona usuaria, en `datos/raw/pares_3939367/` (detalle y SHA-256 en
  `datos/PROCEDENCIA.md`). Unos 1140-1240 × 1700 px por página: la cifra se lee bien (comprobado en la imagen 3).
- **Primera impresión de la cifra (imagen 3, inferido, sin contar todavía):**
  - mezcla sílabas escritas (er, no, el, si, na, ne, mo, mi, ra, re, ta, lo…), letras sueltas (n, m, q, e, x) y números de dos y tres
    cifras (35, 38, 43, 46, 124, 144, 163, 192…);
  - hay signos especiales y algunos llevan una «o» volada o una raya;
  - las sílabas podrían valer por sí mismas o ser parte de la tabla: se sabrá al alinear con el descifrado.
- **Parte apartada, elegida y sellada antes de transcribir nada:** cartas 13 (25-XI-1650, imágenes 75-78) y 26 (22-VIII-1653,
  imágenes 143-146). `resultados/apartado_v1.json`, SHA-256 `9632a3b9…5c5e`, commit local `d88b902` (git solo local, sin publicar).
  `analisis/recortar.py` se niega a recortar esas imágenes.
- **Protocolo de transcripción v1:** `analisis/protocolo_transcripcion.md`.
- **Carta 2 transcrita por el lector A (Claude):** cifra (imágenes 8-9, 27 renglones, 576 signos) y descifrado de la época
  (imágenes 10-11), en `resultados/transcripcion_v1_carta02_*_lectorA.txt`. Es una sola lectura, sin segundo lector.
- **Ninguna prueba hecha.**

## Las cartas (comprobado en el visor, salvo lo marcado)

- **198 imágenes y 37 cartas.** Cuadra con la signatura «D.1(1-37)». La ficha habla de «18 documentos»: la cifra no coincide y no se
  sabe a qué se refiere (NO VERIFICADO).
- **Dos tandas de cartas semanales:**
  - **cartas 1-18:** del 7-IX al 30-XII-1650, recibidas en **Roma** entre octubre de 1650 y febrero de 1651;
  - **cartas 19-37:** del 4-VII al 26-XII-1653, recibidas en **Palermo** (hasta la del 3-X) y después en **Mesina**.
  - Entre las dos tandas no hay nada de 1651-1652.
- **Inferido:** el duque estaba en Roma en 1650 y en Sicilia en 1653. Los lugares de recibo de las cubiertas apuntan a un virrey de
  Sicilia, aunque la ficha dice «Virrey de Nápoles». Hay que comprobarlo con una fuente impresa.
- **Forma de cada carta:**
  - cubierta, con «Londres, fecha», «D. Alonso de Cárdenas», el lugar y la fecha de recibo y un resumen («Da quenta a V. E. de lo que
    allí ocurre»);
  - la carta, que empieza en claro, sigue en **renglones de números de dos cifras mezclados con sílabas escritas** y acaba en claro con
    la fecha y la firma autógrafa de Cárdenas;
  - **el descifrado de la época**, en claro y de otra mano, en las hojas siguientes.
- **Excepciones:**
  - la carta 5 no tiene cubierta;
  - la carta 10 (4-XI-1650) lleva largos pasajes en claro mezclados con la cifra;
  - **la carta 36 (5-XII-1653) está toda en claro, sin cifra.** La cubierta dice «da q.ta de lo sucedido al Protector y entrada del
    embajador de Portugal», es decir, la proclamación de Cromwell como Lord Protector;
  - en la imagen 105 (descifrado de la carta 18) hay números sueltos entre el claro y una nota al margen. Falta mirarla de cerca.
- **Recuento:** 36 cubiertas, 83 imágenes de carta cifrada y 79 de claro. **Las 36 cartas cifradas tienen todas su descifrado
  detrás.** No hay ninguna carta cifrada sin descifrar a la vista; falta comprobar si algún descifrado se queda a medias.
- Las fechas que llevan «¿?» en el inventario se leyeron a tamaño de miniatura. Hay que confirmarlas con la imagen grande.
- Muchas primeras páginas llevan el sello «Cartas, Leg. 13, n.º 1» con un número debajo. No se ha leído a este tamaño.

## Carta 2: lo que se ve (2026-12-28)

**Comprobado en las imágenes:**
- La carta está fechada al pie «Londres 9 de sett[iembr]e 1650»; la cubierta dice 7-IX.
- El sello de la primera página dice «Cartas, Leg. 13, n.º 1» y, debajo, «2».
- La carta tiene dos partes:
  - el principio en claro: la enhorabuena por la rendición de «Portolongón» y por los progresos del archiduque en Francia;
  - 27 renglones de cifra, que acaban en claro con «Dios g[uar]de a V. E. muchos años como deseo».

**El descifrado de la época** cuenta dos asuntos:
- que el Consejo de Estado, resentido porque España no castiga a los culpables de la muerte de «su Residente», le ha abierto los
  pliegos de Flandes y se ha quedado con cartas para los jesuitas;
- que faltan cartas de Escocia, Portugal e Irlanda.

**Inferido:**
- «su Residente» es Anthony Ascham, el enviado del Parlamento asesinado en Madrid en junio de 1650;
- «Portolongón» es Porto Longone, rendido en agosto de 1650.
- Falta comprobarlo con una fuente impresa.

**Recuento descriptivo (no es una prueba), en `resultados/recuento_transcripcion_v1_carta02_cifra_lectorA.txt`:**
- 576 signos de 121 formas distintas:
  - 254 sílabas o grupos de letras (`ne`, `mi`, `mo`, `so`, `re`, `el`, `no`…);
  - 159 números, casi todos de dos cifras (55, 46, 36, 38, 42, 35…) y algunos de tres (136, 163, 176, 177, 207);
  - 147 letras sueltas (`n` 43, `e` 32, `m` 22, `g` 14, `x` 13…);
  - 16 figuras.
- El descifrado de esa parte tiene unas 450 sílabas.
- Que haya más signos que sílabas sugiere que algunos signos frecuentes, quizá las letras sueltas `n`, `e` o `m`, son nulos, o que
  algunas palabras se cifran letra a letra (inferido; está sin comprobar).
- **Repeticiones a la vista:**
  - `74 re xa m4 e` sale dos veces (008_01 y 009_15);
  - `7 x 42` sale tres veces;
  - `4* q` sale tres veces;
  - `ne 38 n` y `38 n` son muy frecuentes.

## Carta 2: alineación con el descifrado (2026-12-28)

La cifra de la carta 2 se ha leído contra su descifrado de la época para sacar una clave de trabajo.
- **Archivos:**
  - clave: `analisis/clave_trabajo.py`, que no está sellada y cambiará;
  - lectura: `resultados/alineacion_v1_carta02.txt`.
- **Advertencia:** la clave sale de esta misma carta, así que **que la lea no prueba nada todavía**.

**Comprobado aquí (medido):** con la clave de trabajo, 552 de los 562 signos tienen valor, y la lectura sigue el descifrado renglón a renglón.

**Inferido: el sistema tiene cuatro piezas**, de la misma familia que la tabla de Ronquillo de 1687.
- **Sílabas escritas que cambian la consonante y conservan la vocal** (fila):
  - n→d, m→c, r→s, t→m, l→p, d→b, x→h;
  - por ejemplo, `no` = do y `ma` = ca.
- **Sílabas inversas que cambian la consonante final:** l→s, r→n, t→l (`el` = es, `er` = en, `et` = el).
- **Números en filas de cinco**, una consonante por fila, con las vocales a e i o u:
  - 25-29 = f, 30-34 = g, 35-39 = l, 40-44 = n, 45-49 = r, 50-54 = t, 57-61 = j;
  - por ejemplo, 35 = la, 38 = lo, 46 = re, 52 = ti.
- **Signos con valor propio:**
  - letras sueltas: `m` = r, `e` = n, `n` = s, `x` = e, `f` = o, `3` = a, `55` = que…;
  - unas sílabas que no siguen la fila (`si` = te, `so` = ta, `ti` = mi, `lo` = po);
  - unos 30 signos de palabra entera: 207 señor, 75 consejo, 177 para, `fal` Flandes, `poz` Portugal, `D` embajador, `mul` ministro…;
  - `4*` y `/`, que parecen separadores o nulos.

**Choques:** nueve signos no cuadran o piden dos valores. Están anotados en la cabecera de la alineación y pueden ser errores míos de
transcripción o del secretario:
- `33` (go, pero también «estos»);
- `75` (consejo, pero también «fa-ltando»);
- `L`, `t` y `fo`;
- 42 en «continue»;
- «Jesuitas».

**Siguiente:**
- transcribir y alinear otras cartas no apartadas (1, 19 y 23, y alguna de 1653) para ver si la clave se mantiene;
- cerrarla y sellarla;
- solo entonces, leer las cartas 13 y 26.

## Cartas 1 y 23: la clave de la carta 2 en otras cartas (2026-12-28)

Las dos cartas se leyeron a ciegas con la clave de trabajo sacada solo de la carta 2 (versión `014a6e74…`), antes de mirar su
descifrado. Las lecturas se guardaron en commits locales: `914ee6c` para la carta 23 y `48bf4a9` para la carta 1. No es una prueba
sellada: no se escribió antes cuánto tenía que salir.

**Carta 1 (1650): la clave funciona fuera de la carta de la que salió** (comprobado).
- 705 de 744 signos tienen valor (95 %).
- La lectura sale en castellano seguido y coincide con el descifrado de la época casi renglón a renglón (ver
  `resultados/lectura_ciega_v1_carta01_con_clave_carta02.txt` frente a `resultados/transcripcion_v1_carta01_descifrado_lectorA.txt`).
  Un ejemplo: «los escoceses… tratan de alargar la guerra y no venir con ellos a jornada sin grandes ventajas».
- La lectura a ciegas dio además «disturbo causaban» donde yo había leído mal el descifrado («disturbaban»).
- **Errores de los signos con valor,** contados a ojo: unos 15 de 705. Los principales:
  - `D` vale «ingleses», no «embajador» (dos veces);
  - lo que transcribí como `g` vale p en «presbiterianos» y «procuran», así que quizá confundo dos signos, g y q (hay que volver
    a mirar las fotos);
  - `po`, `lo` y `f` fallan en un sitio cada uno.

**Carta 23 (1653): la clave de 1650 no lee nada** (comprobado). Inferido: en 1653 Cárdenas usa otra tabla, con sílabas como `pa`,
`pe`, `ga`, `ge`, `sa` y `ye` y números como 56, 60 y 8. Las cartas 19 a 37 necesitan su propia clave.

**Clave de trabajo ampliada** después del cotejo (versión `4e9167d8…`):
- 22 signos nuevos: `fol` franceses, `fil` Francia, `van` rey, `tos` trata, 124 ellos, 144 mucho, 192 resolución, 135 hecho, `ten`
  tiempo…;
- `D` cambia a «ingleses».
- Con ella, la carta 1 queda en un 98 % de signos con valor y la carta 2 en un 99 %. Las dos se han usado ya para sacarla, así que
  esas cifras no prueban nada.

**Siguiente:**
- revisar en las fotos la diferencia entre g y q;
- transcribir una tercera carta de 1650 y leerla a ciegas, esta vez con una predicción sellada;
- cerrar la clave de 1650, sellarla y leer la carta 13;
- empezar aparte la clave de 1653, con la carta 26 como apartada.

## Pruebas

### Prueba 1 · La clave de 1650 lee cartas que no se usaron para sacarla (2026-12-28)

- **Scripts:** `analisis/prueba_cotejo.py`, `analisis/clave_1650_v2.py` (congelada) y `analisis/clave_trabajo_v1.py` (para el control).
- **Semilla:** 20370001.
- **Orden:**
  1. calibración (commit `8bba2c0`);
  2. predicción sellada (`af057e8`);
  3. transcripción y lectura a ciegas de las cartas 3-5 (`fa0db79`);
  4. descifrados y comprobación (`3781349`).
- **Resultados:** `resultados/prueba01_calibracion.json` y `resultados/prueba01_resultado.json`.
- **Predicción sellada:** commit local `af057e8`.

**Antes de mirar:**
- **Medida:** el parecido (proporción de letras en común, con la ortografía normalizada) entre la lectura de la cifra con la clave y el
  descifrado de la época.
- **Controles:**
  - positivo: la carta 1 leída con la clave sacada solo de la carta 2 dio 0,893;
  - negativos: cartas cruzadas, 0,197 y 0,185; clave barajada, 0,482 como mucho.
- **Umbral:** 0,688.
- **Predicción:** las cartas 3, 4 y 5 lo superan las tres.
- **Refutación:** que dos o más queden por debajo.

**Resultado:** **confirmada.** La carta 3 da 0,891, la 4 da 0,886 y la 5 da 0,898.

**Límite:**
- **Un solo lector, que conocía la clave:** transcribí yo cifra y descifrado, y la carta 5 sobre la imagen entera.
- **Descifrado de la carta 4:** tiene trozos del claro copiados por el descifrador; se pusieron entre corchetes y no cuentan.
- **Control independiente, que no es una prueba sellada:** las cartas 6, 7 y 9 copiadas por el lector B, que no vio la clave, dan
  0,82, 0,81 y 0,88 con la misma clave.

## Hallazgo: la tabla cambió en noviembre de 1650 (2026-12-28)

Las cartas 12 (18-XI-1650) y 16 (16-XII-1650), copiadas por el lector B, no se leen con la clave de 1650: dan 0,08 y 0,06 de parecido.
Usan las mismas sílabas que la carta 23, de 1653 (`pe`, `ga`, `yo`, `pa`, 56, 60, 8).

**Inferido:**
- **Dos tablas:**
  - la **tabla A**, de septiembre a principios de noviembre de 1650 (cartas 1-9; falta mirar la 10 y la 11);
  - la **tabla B**, desde mediados de noviembre de 1650 hasta 1653.
- **Cartas apartadas:** las dos, la 13 (25-XI-1650) y la 26 (22-VIII-1653), serán probablemente de la tabla B. La tabla A ya está
  probada por la prueba 1.

## Qué se puede hacer con esto

Como cada cifra tiene su descifrado, aquí no se trata de leer un texto desconocido, sino de **reconstruir la tabla de la embajada** y
comprobarla. Eso permite:

1. **Saber si la tabla de 1650 es la misma que la de 1653.** Si cambió, se ve dónde y cuánto.
2. **Comparar con las tablas ya hechas en la serie:**
   - la de 1624 (Coloma, `CartaLondres1624`);
   - la K6A de 1627-1632 (`CartaAytona1629`);
   - la de Felipe IV a Antonio Ronquillo de 1645 (PARES 3939447, sin descargar);
   - la de 1687 (`CartaLondres1687/analisis/tabla_1687.py`).

   La pregunta es si son de la misma familia: tablas por filas de cinco (ra, re, ri, ro, ru), cómo se escriben la raya y el 7, y qué
   números son nulos.
3. **Ver si el descifrador de la época se equivocó u omitió algo.** Sería la parte de «edición».
4. Si la tabla de 1653 está muy cerca de la de 1687, puede ayudar a cerrar los signos dudosos de la lectura de 1687. Eso se haría
   desde el hilo de 1687, no desde aquí.

## Plan de trabajo (propuesto, sin empezar)

1. **Descargas:** hechas (198 imágenes, 2026-12-28).
2. **Apartar antes de mirar.** Se propone apartar dos cartas enteras, una de cada tanda, y dejarlo escrito y sellado antes de
   transcribir el resto. Por ejemplo, la 13 (25-XI-1650, 3 páginas de cifra) y la 26 (22-VIII-1653, 2 páginas).
3. **Transcribir la cifra** de unas cuantas cartas de 1650 y de 1653, separando el número base de la raya, el punto y las sílabas
   escritas, como en 1687. Transcribir también su descifrado.
4. **Alinear** la cifra con el descifrado, reconstruir la tabla y sellarla.
5. **Prueba:** aplicar la tabla sellada a las cartas apartadas y compararla con su descifrado. Se fija antes un umbral de acierto y un
   control negativo (por ejemplo, la tabla de otra carta de la serie).
6. **Comparar** con las tablas de la serie (punto 2 del apartado anterior).
7. Escribir la edición comentada en español y en inglés, si se publica.

## Pruebas

Ninguna todavía.

## Procedencia y derechos

- Imágenes: Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37), PARES
  (https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939367).
- Según la ficha, son documentos de dominio público que «pueden reproducirse y utilizarse sin permiso previo», con mención al Ministerio
  de Cultura y cita del archivo, la signatura y la URL de PARES (comprobado el 2026-12-28).
- Reservado en Cyphersolver: https://github.com/dbourdeau/cyphersolver/issues/4743
