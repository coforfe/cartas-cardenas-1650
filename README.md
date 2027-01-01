# The cipher letters of Alonso de Cárdenas, ambassador in London, to the Duke of the Infantado, 1650-1653: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas#carta-1650).**

> **Status:**
> - **Two keys rebuilt and tested**, each with its prediction sealed before looking:
>   - table A (September to November 1650) reads three letters that were not used to build it, with 89-90 % of their lettering;
>   - table B (from November 1650 to 1653) reads two letters held out from the start, with 81 %.
> - **Every letter has its period decipherment** behind it. What is new is the key and the system, not the content.
> - **Table A had already been rebuilt by Brice Dudout**, without our knowing: it is the K2 key of [`albornoz1648`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/albornoz1648) on
>   Cyphersolver, taken from a 1649 paper of the embassy in Rome. The two reconstructions confirm each other. For table B we have found
>   no earlier reading. Entry on Cyphersolver: [`cardenas1650`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/cardenas1650). Reported on Cyphersolver (<!-- aviso -->[notice 4794](https://github.com/dbourdeau/cyphersolver/issues/4794); reserved earlier in [notice 4743](https://github.com/dbourdeau/cyphersolver/issues/4743)<!-- /aviso -->).
>   It **still needs** review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-they-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) ·
[Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [Limits](#limits) ·
[Reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 29 December 2026.*

Between 1650 and 1653 **Alonso de Cárdenas**, Philip IV's ambassador in London, wrote every week to the **Duke of the Infantado**,
ambassador in Rome and later Viceroy of Sicily. Thirty-seven letters survive in the Archivo Histórico de la Nobleza (Toledo),
OSUNA,CT.13,D.1(1-37), published by the Spanish Ministry of Culture on PARES. Thirty-six have a part in cipher and, behind it, the
decipherment made by the duke's secretariat.

This is a historical and linguistic study. «Cipher», «key» and «decipher» refer only to these seventeenth-century letters.

![On the left, lines of cipher with numbers and syllables, such as «et 60 es 173 53 40 55»; on the right, in ordinary handwriting, «De aqui lo que se offrece decir a V.E. es que el Rey no ha salido de Escocia»](docs/img/cartas_1650_cifra_y_descifrado.jpg)

*Letter 11, of 11 November 1650. Left, the beginning of the cipher (view 63 of the viewer); right, the beginning of the period
decipherment (view 66). Ministerio de Cultura. Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37), PARES 3939367; cropped.*

### What we know

- **There are two tables, not one** (checked): the letter of 4 November 1650 is read with table A (0.87) and that of 11 November no
  longer is (0.17); with table B it gives 0.87. The change falls between those two dates, and table B is still in use in 1653.
- **Both belong to the same family** (checked in the tests):
  - a consonant-vowel **written syllable** is read with another consonant and the same vowel: in table B, `no` = «co», `pe` = «de»,
    `ga` = «la»;
  - **two-digit numbers** go in rows of five: in table B, 50-54 = na ne ni no nu;
  - a **nomenclator** gives frequent words numbers of their own: in table B, 60 = «que», 173 = «rey» (king), 174 = «reyno» (kingdom);
  - there are **signs with no value**, such as the crossed 8, which opens and closes the passages.
- **The tables read text that was not used to build them** (checked): tests 1 and 2, below.

### What we do not know

- The nomenclator words that occur only a few times. The aligner gave some of them in pieces (161 = «ortug»); 14 were joined as an
  edition (`resultados/tabla_b_v2_palabras.tsv`), but other rare ones may still be split (160 = «port»).
- Whether the period decipherer made mistakes or left things out: we have not compared it letter by letter.
- Whether these tables are related to those of London 1624 and 1687, in the same series: we have not measured it.

<!-- contexto -->
## Historical context and people

**Why it was written.** After the execution of Charles I, England was a republic, and Spain was among the first powers to deal with it. Cárdenas reports to the Duke of the Infantado, ambassador in Rome and later Viceroy of Sicily, on the Scottish war, on the dealings with Portugal and France and, in 1653, on the war with Holland.

**What was worrying them.** That London would recognise the “tyrant of Portugal” and settle with France while Spain let the chance slip. At first Parliament would not even admit Cárdenas as ambassador: it opened his post. And the unpunished killing of the English resident in Madrid clouded everything.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_(Vel%C3%A1zquez).jpg"><img src="docs/img/retratos/1629_felipe_iv.jpg" width="110" alt="Portrait of Philip IV"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_IV_of_Spain">Philip IV</a></b><br>king; Cárdenas is his ambassador</sub></td>
</tr>
</table>

- *Writer:* **[Alonso de Cárdenas](https://en.wikipedia.org/wiki/Alonso_de_C%C3%A1rdenas_%28ambassador%29)** (c. 1592-1664), Philip IV's ambassador in London, where he stayed on after the execution of Charles I.
- *Recipient:* the **[Duke of the Infantado](https://en.wikipedia.org/wiki/Duke_of_the_Infantado)** (the title), Rodrigo de Sandoval y Mendoza: in 1650 as ambassador in Rome; in 1653 in Palermo and Messina (inferred from the covers).
- *Mentioned:* **[Oliver Cromwell](https://en.wikipedia.org/wiki/Oliver_Cromwell)**, from the Scottish campaign of 1650 to the dissolution of Parliament in 1653; **[Charles II](https://en.wikipedia.org/wiki/Charles_II_of_England)**, king in Scotland; **[Anthony Ascham](https://en.wikipedia.org/wiki/Anthony_Ascham)**, the English resident killed in Madrid in 1650; the “tyrant of Portugal”, John IV of Braganza; Mazarin; the Dutch deputies; the Portuguese envoys.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Philip IV:** Diego Velázquez, 1644; Frick Collection. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_%28Vel%C3%A1zquez%29.jpg)

</details>

<!-- /contexto -->

## What they say, in Spanish and English

The annotated reading, letter by letter, is in [`lectura_cartas_cardenas_1650.en.md`](lectura_cartas_cardenas_1650.en.md) (in Spanish,
[`lectura_cartas_cardenas_1650.md`](lectura_cartas_cardenas_1650.md)).

**In English.** In 1650 the English republic does not recognise Cárdenas as ambassador: his post is opened and his letter of credence
is only admitted months later. The letters follow Cromwell's campaign in Scotland and the ambassador's great fear: that London will
recognise the «tyrant of Portugal» and settle with France, while Spain lets the chance slip. Those of 1653 follow the war with Holland,
the peace talks, the Spanish silver seized by English ships and Cromwell's government, up to the dissolution of Parliament in December.

**En español.** En 1650 la república inglesa no reconoce a Cárdenas como embajador: le abren el correo y tardan meses en admitir su
carta de creencia. Las cartas siguen la campaña de Cromwell en Escocia y el gran temor del embajador: que Londres reconozca al
«tirano de Portugal» y se arregle con Francia, mientras España pierde la ocasión. Las de 1653 siguen la guerra con Holanda, las
negociaciones de paz, la plata española apresada por barcos ingleses y el gobierno de Cromwell, hasta la disolución del Parlamento
en diciembre.

**A sample line** (letter 11, line 2 of the cipher):

| | Text |
|:---:|:---:|
| Cipher | `et 60 es 173 53 40 55 gi po pe et no ni L? 56 lu a go r` |
| Table B, sign by sign | es que el rey no a sa li do de es co ci a se gu n lo s |
| Period decipherment | es que el Rey no ha salido de Escocia, segun los |
| English | that the King has not left Scotland, according to the |

<!-- clave -->

## The key and the cipher system

The embassy used two tables of the same family: table A until 4 November 1650 and table B from 11 November. In both, a written syllable changes its consonant and keeps its vowel, two-digit numbers go in rows of five, and there is a nomenclator of words and signs with no value. What follows is written by `analisis/clave_en_readme_v3.py` from the sealed tables and their later editions; it is not edited by hand. A «·» in the table stands for «any vowel».

#### Table A: 7 September to 4 November 1650 (letters 1-10)

**Written syllables.** A consonant-vowel syllable is read with another consonant and the same vowel:

| Written | Read | Example |
|:---:|:---:|:---:|
| `d·` | b· | `da` = ba |
| `l·` | p· | `la` = pa |
| `m·` | c· | `ma` = ca |
| `n·` | d· | `na` = da |
| `r·` | s· | `ra` = sa |
| `t·` | m· | `ta` = ma |
| `x·` | h· | `xa` = ha |

**Reversed syllables.** A vowel-consonant syllable changes its final consonant:

| Written | Read | Example |
|:---:|:---:|:---:|
| `·l` | ·s | `el` = es |
| `·r` | ·n | `er` = en |
| `·t` | ·l | `et` = el |

**Numbers in rows of five.** The first number of the row gives the consonant and the place gives the vowel (a, e, i, o, u):

| Row | Read |
|:---:|:---:|
| 25-29 | fa fe fi fo fu |
| 30-34 | ga ge gi go gu |
| 35-39 | la le li lo lu |
| 40-44 | na ne ni no nu |
| 45-49 | ra re ri ro ru |
| 50-54 | ta te ti to tu |
| 57-61 | ja je ji jo ju |

**Single letters, numbers and signs**: `2` n · `3` a · `4` s · `6` i · `7` v · `18` l · `19` m · `43` no · `55` que · `60` jo · `98` lo · `e` n · `f` o · `g` y · `ig` m · `m` r · `m4` lla · `m=` rr · `n` s · `p` x · `q` y · `t` c · `u` d · `van` rey · `x` e · `y` f

**Syllables that do not follow their row**: `da` ba · `de` be · `fe` che · `fo` yo · `lo` po · `pe` ye · `po` yo · `pu` yu · `qi` ne · `si` te · `so` ta · `ti` mi · `xe` ce

**Nomenclator: words with a sign of their own**: `10` aviso · `70` bien · `72` buenos · `74` como · `75` consejo · `85` consideracion · `93` conveniente · `124` ellos · `135` hecho · `136` particular · `144` mucho · `153` orden · `163` otra · `176` particular · `177` para · `179` quenta · `180` quanto · `192` resolucion · `207` señor · `2ot` satisfacion · `D` ingles · `dil` su magestad · `dol` estado · `fal` flandes · `fil` francia · `fol` frances · `gi` catolico · `go` ciudad · `gos` gente · `gu` guerra · `gus` guerra · `hac` haviendo · `lot` carta · `mil` mente · `mol` medio · `mul` ministro · `pol` portugal · `poz` portugal · `rog` secretaria · `sil` su magestad · `t-` aquello · `ten` tiempo · `tin` todos · `tos` trata · `vin` v.e.

**Signs with no value** (nulls or punctuation): `/` · `4*`

*Table A was closed and sealed before test 1. Later, as an edition, pe = ye, 2 = n and 4 = s were added: three values of Cyphersolver's K2 key (`albornoz1648`) that raise the match slightly (`resultados/edicion_tabla_a_v3.txt`), and seven more from Laura's letter and K2c: 153, 179, 180, hac, p, sil and pu (`resultados/edicion_tabla_a_v4.txt`). Word equivalents with few cases are less certain.*

#### Table B: 11 November 1650 to December 1653 (letters 11-37)

**Written syllables.** A consonant-vowel syllable is read with another consonant and the same vowel:

| Written | Read | Example |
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

**Reversed syllables.** A vowel-consonant syllable changes its final consonant: `ac` an · `as` al · `at` as · `ec` en · `es` el · `et` es · `ic` in · `oc` on · `ot` os · `uc` un · `us` ul

**Numbers in rows of five.** The first number of the row gives the consonant and the place gives the vowel (a, e, i, o, u):

| Row | Read |
|:---:|:---:|
| 30-34 | ba be bi bo bu |
| 35-39 | fa fe fi fo fu |
| 45-49 | ma me mi mo mu |
| 50-54 | na ne ni no nu |
| 55-59 | sa se si so su |
| 95-99 | na ne ni no nu |

**Single letters, numbers and signs**: `2` a · `3` a · `7` s · `8` b · `9` y · `10` n · `13` p · `16` i · `17` l · `20` l · `22` n · `23` p · `25` t · `26` x · `38` f · `40` a · `41` e · `42` i · `43` mi · `44` u · `60` que · `66` bi · `76` di · `79` d · `85` as · `93` el · `97` el · `120^+` pe · `141)` mto · `14^+` d · `2+` os · `20i` be · `2^+` dos · `3-` l · `36-` e · `3i` be · `4i` e · `5-` so · `60÷` qui · `6^+` e · `8^+` qua · `C_` a · `Ja` d · `L` a · `Lu` gu · `O_` lga · `P_` aq · `X` o · `a` n · `ae` an · `b-+` co · `d` b · `den` u · `don` en · `e` m · `ee` en · `er` uga · `et-` es · `f` l · `fen` anc · `ff` nz · `g` y · `h` g · `h-` g · `i` e · `ie` in · `l` x · `loi` b · `m` e · `miu` ci · `n` f · `o` a · `o^{8}` u · `oen` des · `p` i · `por` dos · `q` d · `r` s · `rim` ti · `s` t · `u` r · `ue` un · `x` o · `y` z · `{` a · `÷` ui

**Syllables that do not follow their row**: `ma` ma · `me` em · `qi` e

**Nomenclator: words with a sign of their own**: `67` buena · `83` spana · `84` anol · `98` stado · `108` genl · `109` guera · `111` c · `112` guera · `113` go · `118` ingles · `141` mento · `142` medio · `143` ministro · `144` negocio · `145` acion · `147` sario · `150` nabio · `156` tro · `157` ange · `160` port · `161` portugues · `162` portugues · `167` probincia · `168` paz · `169` per · `170` puert · `173` rey · `174` reyno · `177` repca · `180` sumagd · `193` tpo · `194` todo · `196` tambien · `201` e · `611` trata · `20-` ando · `37-` acer · `3^8-` tres · `4^+` uatro · `9-` como · `D` rmada · `bi` trata · `bl` trata · `dan` landa · `g-` como · `oan` olan · `oon` orden · `pun` araqu · `ral` resol · `san` sobre · `sen` serbo · `son` isfac · `til` trata · `tu` trata

**Signs with no value** (nulls or punctuation): `4` · `6` · `8-` · `∧`

*Table B is the sealed one (`resultados/em_B_todas.tsv`, used in test 2) with a later edition: the aligner had spread some nomenclator words across neighbouring signs (161 = «ortug», with the p on the sign before), and the 14 that raise the match with the period decipherment were joined (`resultados/tabla_b_v2_palabras.tsv`, `resultados/edicion_tabla_b_v2.txt`). Other rare signs may still give pieces (for example, 160 = «port»). Two values depend on the sign before: 169 after 120^+ reads «r» («per»), and ro after ro adds nothing. Only signs seen at least twice, whose leading value wins in 35 % of cases or more, are listed.*

<!-- /clave -->

## Recent changes and conclusions

### Table A was also used in Genoa, and seven new values · 1 January 2027

Diego de Laura, secretary of the embassy in Genoa, wrote on 18 March 1650 with the same table A:
[carta-laura-1650](https://github.com/coforfe/carta-laura-1650). That letter has a copy in clear, so it gives the value of signs that were
empty here. Four are confirmed in these letters against the period decipherment, and a fifth with one exception:

| Sign | Value | Where it is seen here |
|:---:|:---:|:---|
| 153 | orden | «ordenes», «por su orden», «en orden a», «de la orden» (letters 6, 9 and 10) |
| 180 | quanto | «en quanto pudiese», «quanto se continuan», «quanto puedo», «quanto pudiere» (letters 3, 4 and 9) |
| 179 | quenta | «dado ya quenta» (letter 7) |
| hac | haviendo | «haviendo pedido» (letter 10) |
| p | x | «expugnacion», «exito», «experiencias», «execucion» (letters 9 and 10); against, «protesto» (letter 3) |

With them enter *sil* = su Magestad, already in Brice Dudout's extension K2c, and *pu* = yu («ayudara», letter 9, once only). This is an
edition, not a test: the match of letters 1-10 goes from 0.8789 to 0.8813 (`resultados/edicion_tabla_a_v4.txt`). Of Laura's values,
209 = secretario stays out: it does not raise the match here. The places, one by one, are in `resultados/atestacion_valores_a_v4.tsv`.

That file also lists *xo* = ho («hostilidad», «homicidios», «ahorcados», «Orcades») and *xu* = hu («huviera», «humillaba», «hubo»; against,
«hara»), two values that table A already gave and that were still unconfirmed in the letter of 24 November 1649 of the folder
[`penaranda1649`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/penaranda1649).

### Table B was also used in Milan and Naples · 1 January 2027

The same key appears in two letters of 1650 and 1651 between the Marquis of Caracena, governor of Milan, and the Count of Oñate, viceroy
of Naples: [cartas-caracena-onate-1650](https://github.com/coforfe/cartas-caracena-onate-1650). So it was not only the cipher of the London embassy. Applied with nothing changed, it
agrees 88% with the plain copy of Oñate's letter; the best of 200 shuffled tables, 45%.

With the two series together the alignment has been repeated, word by word, and some 35 signs that had no value, or only a piece of the
word, are added or corrected. The most used:

| pon | fan | b- | q-, g- | 190 | tal | pen | ft | 38- | 33-, 37-, 77- | 187 | tt- | P | oin |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| para | Francia | consejo | como | señor | tanto | particular | conveniencia | habiendo | hacer | satisfacción | cual | aquella | ocasión |

Also, “156” is “otro” (it was “tro”), and the row *xa, xe, xi, xo* is “cha, che, chi, cho”. The full list, with the counts, is in
[`valores_para_cardenas_B.tsv`](https://github.com/coforfe/cartas-caracena-onate-1650/blob/main/resultados/valores_para_cardenas_B.tsv). The table above is still v2: it has not been
measured again with these values.

### The review of the 14 decipherments, corrected · 29 December 2026

![Three lines: what the copy said and what the photograph and the key say](docs/img/segunda_lectura_ejemplos.png)

*Lines from letters 28 and 26: the copy and the second reading. Ministerio de Cultura. Archivo Histórico de la Nobleza,
OSUNA,CT.13,D.1(1-37), PARES 3939367.*

- **The review of doubtful words we published earlier the same day had many mistakes of our own.** We had followed the reader's copy without
  comparing it with the key for the whole line. Do not use `descifrados_revision_v1.tsv`: `resultados/descifrados_revision_v2.tsv` replaces it.
- **What we did:** reread the 14 decipherments in full (428 lines) in the photographs, with the key for the whole line alongside. The full
  text is in `resultados/descifrados_segunda_lectura_v2.txt`.
- **Of the 140 doubts we had called settled, 59 were wrong,** 63 stay the same and 18 are made fuller. Of the 46 we had left doubtful, 45 now
  have a reading.
- **Now, of the 186:** 151 can be read in the photograph and the key gives the same, 24 can be read in the photograph alone, 10 are probable
  and 1 is still doubtful (whether the fleet was to sail with 80 ships or 180).
- **"Juamo" is nobody:** it is *su amo*, "his master", the King of Portugal, in letters 24 and 28. So is "Ramo" in letter 27.
- **142 copying mistakes that nobody had marked** (`resultados/descifrados_correcciones_no_marcadas_v2.tsv`). Those that change the sense:
  *los acreedores* (the creditors), not "los Sacerdotes" (the priests) (26); *200 thousand escudos*, not 30 thousand (28); *el Francés*, not
  "Olanda" (28); Monday *30 June*, not 23 (19); *la afrenta y la injuria* that princes were doing to Parliament (7).
- **Two summaries change** in the [commented reading](lectura_cartas_cardenas_1650.en.md): in letter 34 the Dutch negotiation is *muy viva*
  (very lively), not slow; and letter 27 is not about a punishment, but about the incident at Trapani between an English captain and the
  younger Van Tromp.
- **Limits.** This reading was made knowing the key: it is editing, not a test, and it does not change the result of tests 1 and 2 or the
  "match" column, which are still measured on the first copy. It was made by a single reader (a Claude Code session) and no person has
  reviewed it. Table B was derived from the first copies, with these mistakes in them: it should be derived again.

### Table A already existed: it is Brice Dudout's K2 · 29 December 2026

- Cyphersolver has recorded these letters as [`cardenas1650`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/cardenas1650) and repeated the 36 similarity figures with its own script.
- In doing so it saw that **table A is the K2 key of [`albornoz1648`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/albornoz1648)**, which Brice Dudout rebuilt in October from a 1649 paper
  for the embassy in Rome. 81 of the 91 signs the two share are the same (checked here with the K2 column of their `key_A.tsv`, which joins K2
  and its K2b additions, treating u/v and i/j as equal; 5 more differ only by b for v: da, de, di, do, du). That K2 unchanged gives 0.76
  to 0.86 on our letters 1 to 10 is Cyphersolver's figure (NOT VERIFIED here).
- The two reconstructions were made separately, so they confirm each other. They also show that London and Rome used the same cipher
  until November 1650 (inferred by Cyphersolver).
- **Table B is new:** we know of no earlier reading of it.
- Full answer in [notice 4794](https://github.com/dbourdeau/cyphersolver/issues/4794).
- **What Cyphersolver suggested, done as editing** (not tests: the letters have already been used), with the rule that a value enters
  only if it raises the match with the period decipherment:
  - **Five K2 values** that table A left without a value: pe = ye, 2 = n and 4 = s enter; a = h and 12 = d change nothing. They are rare
    signs: the match of letters 1-10 goes from 0.8785 to 0.8789 (`resultados/edicion_tabla_a_v3.txt`).
  - **Split words in table B:** the automatic alignment spread some nomenclator words across neighbouring signs (161 = "ortug", with the
    p on the sign before). Joined, 14 enter, among them 161 and 162 = *portugues*, 118 = *ingles*, 143 = *ministro*, 144 = *negocio*
    and 167 = *probincia*. The match of the table-B letters goes from 0.836 to 0.845 (`resultados/edicion_tabla_b_v2.txt`,
    `tabla_b_v2_palabras.tsv`).
  - **The doubts in the 14 decipherments** (*this first review had mistakes; the section above replaces it*)**:** a worksheet with the 268 words marked "[?]" and what the key gives at each place
    (`resultados/hoja_dudas_descifrados_v1.txt`). The key is a hint; to correct the copy, it has to be seen in the photograph. **All 14
    letters have been checked against the photographs** (`resultados/descifrados_revision_v1.tsv`, 186 places, because some neighbouring
    doubts go together): 73 are settled by the photograph and the key together, 67 by the photograph alone, and 46 remain doubtful.
    Examples: in letter 29, what had been copied as "frutos" is *son tan difficultosos*; in letter 26, "a la Corona" is *la Vitoria* (the
    key gives "vit"); in letter 7, the doubt at 042_02 is *sufrirles sus demasias*; in letter 34, "proseguía" is *quedaua*. The readers'
    copies are not changed: the decisions, each with its reason, are in that file. Letter 26 had already been used in test 2: there, only
    the copy is corrected.

### The two keys of the London embassy, rebuilt and tested · 28 December 2026

![Cipher of letter 11 and its period decipherment](docs/img/cartas_1650_cifra_y_descifrado.jpg)

*Letter 11 (11 Nov 1650), the first written with table B. Ministerio de Cultura. Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37),
PARES 3939367; cropped.*

- We transcribed the cipher and the period decipherment of the 36 letters in cipher.
- The embassy changed table between 4 and 11 November 1650.
- Both tables, rebuilt from the cipher-decipherment pairs, read letters that were not used to build them: 0.89-0.90 for A and 0.81 for B.
- With every letter read with its table, the match with the decipherment runs from 0.77 to 0.95.

## All the tests, in order

| Test | Question | Result | Verdict |
|:---:|:---|:---:|:---:|
| 1 | Does table A, closed and sealed, read letters 3, 4 and 5? | 0.891 · 0.886 · 0.898 (threshold 0.688) | **Confirmed** |
| 2 | Does table B read the held-out letters 13 and 26? | 0.810 · 0.805 (threshold 0.531); letter 13 with table A, 0.191 | **Confirmed** |

The full records, with controls and sealed predictions, are in [`informe_cartas_cardenas_1650.md`](informe_cartas_cardenas_1650.md)
(in Spanish).

## Limits

- **One reader per letter.** The cipher of each letter was copied by a single reader (Claude or a sub-agent that did not see the key).
  A second reader and a consensus version are still missing.
- **The match measures the lettering, not the meaning.** The missing 10-20 % mixes copying errors, doubtful signs, nomenclator words
  with few cases and spelling.
- **Table B** has 226 signs with a value. Those with few cases, above all the numbers from 100 to 199, are less certain.
- **The content was already known:** every cipher has its period decipherment. We have not read any passage that lacked one.

## How to reproduce it

The programs only read the transcriptions of these letters. The photos are not in the repository: they are downloaded from PARES, as
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) explains (in Spanish).

```bash
python3 -I analisis/prueba_cotejo.py . comprobar
python3 -I analisis/prueba_tabla_b.py . comprobar
python3 -I analisis/leer_todas.py .
python3 -I analisis/clave_en_readme_v3.py .
```

## Licence and credits

- **Photos:** Ministerio de Cultura. Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37),
  [PARES 3939367](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939367). Public-domain documents that «may be
  reproduced and used without prior permission», citing the source.
- **This work:** the code is under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcription, tables and reading made with Claude Code (Claude, by Anthropic), directed by the author.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
