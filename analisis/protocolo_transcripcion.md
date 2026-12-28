# Protocolo de transcripción (versión 1, 2026-12-28)

Adaptado del de la carta de 1687 (`CartaLondres1687/analisis/protocolo_transcripcion.md`). Se anota lo que se ve, sin suponer qué
significa. Se transcribe sobre los recortes ampliados de `datos/derivados/recortes/` (hechos con `analisis/recortar.py`), mirando
también la imagen entera.

## Archivos

- **Cifra:** `resultados/transcripcion_v1_cartaNN_cifra_lectorX.txt`, una línea de texto por renglón de la carta:
  `NNN_LL: signo signo signo…`, donde NNN es la imagen y LL el renglón de cifra dentro de esa imagen, contando desde 01.
  - Los renglones en claro no se copian aquí. Si un renglón mezcla cifra y claro, el claro va entre corchetes: `[claro: Dios guarde…]`.
- **Descifrado de la época:** `resultados/transcripcion_v1_cartaNN_descifrado_lectorX.txt`, una línea por renglón, `NNN_LL: texto`.
  - Ortografía de la época sin modernizar, salvo que las abreviaturas se desarrollan entre corchetes cuando son seguras: `V[uestra]
    E[xcelencia]`. Lo dudoso, `[¿?]` o `palabra[?]`.
  - Las manchas de tinta que tapan letras se marcan `[mancha]`.
- **Lectores:** el archivo de un lector no se corrige nunca. Las decisiones van en una versión de consenso aparte, con su motivo.
  El lector A es Claude (sesión del 2026-12-28).

## Qué es un signo

Los signos van separados por espacios, uno a uno y de izquierda a derecha, como los separa el secretario.

### Formas base

- **Sílabas y grupos de letras:** en minúscula, como se ven: `el`, `ne`, `re`, `xa`, `mil`, `fal`, `tin`…
- **Letras sueltas:** `n m e x f g q t y b`.
  - `g` es la letra de bajada en lazo.
  - `q` es la de bajada recta. Si no se distingue, `g?`.
- **Números:** en cifras.
  - El 7 se escribe como «ɔ» o «>» (en «37», «47», «177», «207»…): se anota `7`.
  - El 4 pequeño, dentro de un número («42», «48», «47»), parece una q: se anota `4`.
  - El 2 parece una z: se anota `2`.
- **Figuras:**
  - `4*`: el 4 grande con lazo, a veces en el margen izquierdo, que aparece suelto. Por ejemplo, abre y cierra la cifra en la carta 2.
  - `3`: la figura como «ʒ», suelta. No se sabe si es el número 3.
  - `L`: el ángulo o gancho «∠» suelto.
  - `D`: el óvalo con trazo.
  - `/`: la barra oblicua, que se anota como un signo más.
  - `OT?`: otra forma.

### Marcas (siempre después de la base, en este orden)

| Marca | Significado |
|:---:|:---|
| `=` | Raya encima (`m=`) |
| `-` | Raya que lo cruza (`t` cruzada es `t-` solo si la cruz es distinta de la de la t normal) |
| `^o` | «o» volada encima (`mi^o`) |
| `'` | Tilde o acento encima (`mi'`, `na'`) |
| `.` | Punto suelto a su derecha a media altura o abajo (`18.`, `tu.`) |
| `,,` | Dos comas debajo o a la derecha (`55,,`) |
| `?` | El lector duda |

- El punto de la i y la tilde de la ñ no se anotan.
- Lo tachado por el secretario se anota entre corchetes: `[tachado: ta]`.
- La tinta que se transparenta de la otra cara no es signo: en estas hojas pasa mucho y hay que mirar el grosor y el color.
- Si no se distingue nada, `XX`.

No se corrige un signo porque «así saldría una sílaba conocida» ni para que cuadre con el descifrado.
