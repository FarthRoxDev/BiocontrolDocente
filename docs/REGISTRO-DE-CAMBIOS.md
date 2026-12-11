# Registro de cambios

Lista de lo que se cambió en el contenido y en el diseño, para armar la
**versión final** y para poder mostrarle a cada docente qué se tocó de su texto.

**Cómo se lleva:** cada corrección, dato incorporado o cambio de diseño se
anota aquí en el momento en que se hace, bajo el módulo que corresponde y con
la fecha. Los cambios de código y de herramientas no van aquí: están en el
historial de git.

---

## Cambios generales (afectan a todos los módulos)

| Fecha | Cambio |
|---|---|
| 11 nov | Fondo de página blanco por defecto (antes crema; `--papel crema` lo recupera) |
| 26 nov | Portada en azul institucional PANTONE 295C con el logotipo TEC en versión negativa |
| 26 nov | Título de la obra: *Biotecnología agrícola aplicada. Guía para agricultores y extensionistas*. Serie: *Capacitación para el sector hortícola*. Reemplaza el provisional «Biocontrol en el lote» |
| 26 nov | Nombre del proyecto de extensión en portada y créditos; docente de cada módulo en créditos |
| 26 nov | Presentación entregada como `.pptx` editable |
| 4 dic | Azul en toda la estructura del libro (títulos, cintillos, índice, tablas, resumen, ejercicios, encabezados); verde solo en las cajas didácticas |
| 4 dic | Figuras, tablas y secciones numeradas con el número del **módulo** del temario (1, 2, 3.1, 3.2, 4), no con el de carpeta |
| 4 dic | Índice general con folio en cada sección |
| 4 dic | Se quita la numeración manual de 43 pies de figura y títulos de cuadro, que se imprimía dos veces |
| 4 dic | Las referencias en prosa del tipo «el Cuadro 4» pasan a «la Tabla 3.1.4», el rótulo que de verdad se imprime |
| 4 dic | Ejercicios titulados «Ejercicios del módulo N»; encabezado de página con el número de módulo |
| 7 dic | Presentaciones en azul TEC, con el verde solo en la viñeta de las listas; regla roja en la portada |
| 7 dic | Portadas de diapositivas: «Módulo N — Biotecnología agrícola aplicada» y el docente |
| 8 dic | **Una sola paginación: la del libro completo**, que es el que se reparte en clase. Las 757 referencias de página (diapositivas, guion docente, ejercicios y marcas del libro) pasan a las páginas del libro completo. Módulo 1: 8–33 · Módulo 2: 34–64 · Módulo 3.1: 65–103 · Módulo 3.2: 104–128 · Módulo 4: 129–151 |
| 8 dic | **El folleto de cada módulo es un tramo del libro completo**, con sus mismos folios y la portada del módulo. Da igual abrir el folleto o el libro entero |
| 8 dic | **La edición docente completa pagina idéntica a la del productor**: las cinco guías de clase van juntas al final, en un apéndice, fuera del índice general. Antes iban intercaladas y corrían todo desde el módulo 2 |
| 8 dic | **Todo dice «módulo»**: 158 apariciones de «capítulo» en texto, guion y diapositivas, más la apertura («Módulo 4», no «Capítulo 01»), el índice y el resumen de cada módulo |
| 8 dic | La instrucción de los ejercicios dice «Al final del módulo están las respuestas» |
| 11 dic | Nueva paginación tras el documento revisado de Rivera (el módulo 2 crece 3 páginas; el libro pasa de 151 a 154). Módulo 1: 8–33 · Módulo 2: 34–67 · Módulo 3.1: 68–106 · Módulo 3.2: 107–131 · Módulo 4: 132–154. Las 425 citas en prosa se trasladaron **por contenido** (`remapear_paginas.py`), no sumando un número fijo, porque el módulo 2 se estiró de forma desigual |
| 11 dic | **Citas a tablas, figuras y actividades corregidas en guiones y diapositivas.** 18 citas «Tabla X, página N» apuntaban una página antes de donde se imprime la tabla (módulos 2, 3.1, 3.2 y 4); 14 citas a actividades, lo mismo (módulos 1, 2, 3.1 y 4); los pies de 8 diapositivas de los módulos 3.1 y 3.2 decían «Figura 2 del libro, página 74» con la numeración vieja: ahora «Figura 3.1.2, página 75» |
| 11 dic | Guiones y notas del expositor dicen «Tabla 3.1.5», como el libro, en lugar del «Cuadro 4» del material del docente. En el módulo 3.1 la numeración no coincide (el libro tiene más tablas que la fuente): Cuadro 2 → Tabla 3.1.3, Cuadro 4 → 3.1.5, Cuadro 5 → 3.1.8, Cuadro 6 → 3.1.10, Cuadro 7 → 3.1.12 |
| 11 dic | Concordancia rota por el cambio de «Cuadro» a «Tabla» de diciembre: «Copie **el** Tabla 3.1.4», «**del** Tabla 2.1» → «la Tabla», «de la Tabla» (6 casos). En el módulo 3.1 además apuntaban a la tabla equivocada: la hoja de registro es la 3.1.5, no la 3.1.4; el historial de aplicaciones es la 3.1.12, no la 3.1.7; las situaciones que se confunden con resistencia, la 3.1.10, no la 3.1.6 |
| 11 dic | Bloque nuevo `:::referencias` para la bibliografía del docente: letra chica, sangría francesa, alineada a la izquierda. Va antes del resumen, que sigue cerrando el módulo |
| 11 dic | Las figuras verticales se imprimen con un alto máximo de 185 mm para que compartan página con el texto |
| 7 dic | **Edición docente idéntica al libro del productor hasta la guía.** Antes, los títulos de la guía de clase entraban al índice (41 entradas de más en un solo módulo) y la guía se insertaba entre el cuerpo y los ejercicios; todo se corría y las páginas que cita el guion no coincidían con el ejemplar del docente. Ahora la guía va al final de cada módulo, fuera del índice, y la clave conserva su salto de página |

---

## Módulo 1 — Material de siembra élite y semilla artificial
**MSc. Luis Barboza Fallas** · carpeta `cap02`

**Fuentes:** presentación `.pptx` del docente + guía en Word (incorporada el
11 nov; aporta un 51 % más de texto). *El texto del libro se redactó cuando
solo existía la presentación; la guía está en la fuente pero no se ha
reescrito el capítulo a partir de ella.* Ver `PENDIENTES.md`.

**Correcciones de redacción (4 dic)**

| Antes | Después | Por qué |
|---|---|---|
| la planta tiene que *aprender a controlar su propia agua* | tiene que *ajustar su manejo del agua* | No hay aprendizaje; así lo dice la propia fuente |
| el tallo *se estrangula* | el tallo *se machuca* | En la fuente, «estrangulamiento» es otro defecto distinto |
| Trasplante: *proteger raíces, humedad y tiempo* | Trasplante: *cuidar las raíces, la humedad y el tiempo* | El tiempo no se protege |
| *Se pierden en minutos* (diapositiva) | *Meses de cuidado se pierden en minutos* | El título no tenía sujeto |
| *Una bandeja dudosa* ya revuelta *no se puede hacer nada con ella* | *Con una bandeja dudosa* ya revuelta *no se puede hacer nada* | Anacoluto |
| *El material presenta* cinco desafíos | *Hay cinco desafíos por delante* | En un capítulo de material de siembra se leía como otra cosa |
| suele *ser que* se aceleró | suele *deberse a que* se aceleró | Sintaxis |
| *suelo malo* (diapositiva) | *suelo o riego deficientes* | Brusco y recortaba el libro |

Además: una celda del semáforo que contradecía al pie de su propia figura, y
dos calcos de oficina.

---

## Módulo 2 — Salud del suelo y biocontrol de enfermedades y plagas
**Dr. William Rivera Méndez** · carpeta `cap04`

**Fuente:** documento Word del docente (26 nov). Sin imágenes incrustadas; las
citas bibliográficas quedaron vacías al exportar. Reemplazado el 11 dic por la
versión revisada, con figuras y bibliografía (ver abajo).

**Correcciones de redacción (4 dic)**

| Antes | Después | Por qué |
|---|---|---|
| Carbono insoluble: *el que tarda cien años* | *…el que tarda cien años en formarse* | Se leía como que dura cien años |
| Bioprotección: *el paraguas grande* | Bioprotección: *la caja grande* | Calco de *umbrella term*; además la diapositiva ya decía «caja» |
| Registro: cómo saber si el producto *existe de verdad* | …si el producto *está inscrito* | El registro prueba inscripción, no existencia |
| Las labores: lo que usted hace *mata o salva* | Las labores: *cada práctica agresiva le cobra al suelo* | Eslogan sin objeto |
| Biocontrol: una estrategia *vieja* | …una estrategia *antigua* | Brusco |
| *Microorganismos sin carbono es botar la plata* (diapositiva) | *Microorganismos sin carbono: plata botada* | Concordancia |
| controlador biológico *de* hongos (ejercicio) | controlador biológico *a base de* hongos | Leído literal era un fungicida, lo contrario de la clave |
| *es plata contante* | *vale plata* | Modismo cortado («dinero contante y sonante») |

Además: siete calcos académicos («altamente susceptibles», «a nivel
internacional», «disponibles reglamentariamente», «en el marco de trabajo
de»…) y un contraste que la fuente no sostenía. La frase central del capítulo,
que es del docente, se dejó intacta.

**Documento revisado del docente (11 dic)** — `Capitulo_2._Salud_del_suelo_y_control_biológico.docx`

| Qué | Cómo quedó |
|---|---|
| Las cuatro figuras (2.1 a 2.4) | Llegaron como imágenes. Entran al libro: Figura 2.1 en «Calidad y salud» (pág. 37), 2.2 en «Las cuatro formas» (pág. 38), 2.3 en «Bioprotección» (pág. 46) y 2.4 en «Los cuatro niveles» (pág. 49). Las cuatro venían juntas al final del Word; su ubicación la decidimos por tema |
| 19 citas vacías «()» | Completas en el documento nuevo. La bibliografía (23 referencias) va al final del módulo, sección «Referencias» |
| Plataforma de registros («XXXXXXXXXXXXX») | Ahora es la plataforma de insumos del SFE (`app.sfe.go.cr/SFEInsumos/…`), con registros y contactos de registrante y distribuidor |
| Manual de libre acceso (en blanco) | El documento indica que la versión digital se pide por correo al docente (`wirivera@itcr.ac.cr`) |
| Guía docente y notas del expositor | Los avisos «la figura no venía» pasan a «mostrar la Figura 2.x del libro»; las direcciones remiten a la página impresa |
| Diapositiva de cierre | Apuntaba a «Criterios de calidad» (pág. 57); ahora al resumen (pág. 60), como en los demás módulos |
| Falso positivo del cambio capítulo → módulo | «dos módulos del manual» → «dos **categorías** del manual» (libro y nota de la diapositiva 13) |

Sigue pendiente: vida útil del cuarto nivel, rangos de la Tabla 2.1, usos por
etapa del cultivo y casos concretos de biocontrol (el documento revisado no los trae).

---

## Módulo 3.1 — Monitoreo y control de insectos en la agricultura
**Dr. Randall Chacón Cerdas** · carpeta `cap03`

**Fuente:** guía en Word del docente. Fue el material más completo.

**Correcciones de redacción (4 dic)**

| Antes | Después | Por qué |
|---|---|---|
| MIP por niveles: *empezar por abajo* | MIP por niveles: *empezar por lo preventivo* | Decía lo contrario del resto del capítulo; el nivel más bajo es el químico |
| actuar por el *nivel más bajo* que resuelva | actuar con el *nivel menos agresivo* que resuelva | Misma confusión |
| Resistencia: *el que cambia es el insecto* | Resistencia: *la que cambia es la población* | Idea lamarckiana que la propia sección desmonta |
| *Cómo se defiende* el insecto | *Cómo resiste* el insecto | Tres de los cuatro mecanismos son heredados, no una reacción |
| Niveles 1 y 2: prevenir y *sacar* | …prevenir y *retirar* | Coloquialismo brusco |
| El envés es el órgano que *nadie* revisa | …que *casi nadie* revisa | Exageraba más que el propio libro |
| Tipo de daño y *grupo asociado* (ejercicio) | *Lo que se ve y el tipo de daño* | El ejercicio no pide ningún grupo |

Además: seis calcos académicos en el cuerpo y comillas tipográficas.
Quedan dos descripciones del cuadro de revisión por confirmar con el docente.

---

## Módulo 3.2 — Tratamientos poscosecha
**Autoría por confirmar** (probablemente Dr. Randall Chacón Cerdas) · carpeta `cap05`

**Fuente:** documento Word. No nombra ningún cultivo concreto.

**Correcciones de redacción (4 dic)**

| Antes | Después | Por qué |
|---|---|---|
| El agua de lavado: *si solo lee una página, lea esta* | El agua de lavado: *donde el producto sano se contamina* | Sonaba a folleto y era falso: el bloque ocupa dos páginas |
| *Tres causas, y una se esconde* (diapositiva) | *Tres causas, y una no se ve* | La causa no se esconde; lo que no se ve es el daño |
| Hay tres madureces y no son *la misma* | …no son *lo mismo* | Concordancia |
| el preenfriamiento *remueve* el calor | …*retira* el calor | Anglicismo: *remover* es revolver |
| modifican *respuestas del hospedero* | modifican *la respuesta del propio fruto* | Jerga sin glosario |
| *demasiada* alta | *demasiado* alta | Adverbio |
| *Sombra ya.* | *Sombra de inmediato.* | Brusco |

El bloque de inocuidad del agua de lavado (50–200 ppm, pH 6,0–7,5, 1–2 min,
con la advertencia de la fuente) no se tocó.

---

## Módulo 4 — Biofertilización y micorrizas
**MSc. William Watson Guido** · carpeta `cap01`

**Fuentes:** documento Word del docente (11 nov) + **información faltante**
enviada por el docente (7 dic): presentaciones comerciales.

**Datos incorporados del docente**

| Fecha | Qué | Dónde |
|---|---|---|
| 7 dic | Siete tipos de presentación (líquida, polvo mojable, polvo soluble, granulado, sustrato sólido inoculado, gel o pasta, soporte orgánico) con ventajas, limitaciones, aplicación y almacenamiento | Sección nueva *Presentaciones comerciales*, punto 4.2 del temario |
| 7 dic | Presentaciones disponibles en Costa Rica por grupo (HMA, solubilizadores de P, fijadores de N, PGPR), con las salvedades del docente | Misma sección |

Con esto el módulo queda **sin ningún dato pendiente** en el libro.

Cómo quedó (7 dic): sección nueva *Presentaciones comerciales* entre PGPR y
«Cuándo aplicar», con las dos tablas, un glosario (polvo mojable, polvo
soluble, granulado, drench, fertirriego, deriva, rizobios) y una precaución
con los cuatro errores caros (calor en la líquida, filtros tapados con polvo
mojable, granulado por el inyector, refrigeración de rizobios). Ejercicio 14
nuevo, un caso de campo sobre el inyector de riego; diapositiva 12 nueva; el
guion docente cubre el tramo sin pasar de 90 minutos, recortando de secciones
con holgura y sin tocar la página de compatibilidad. El libro pasa de 23 a 26
páginas y el mazo de 18 a 19 diapositivas.

El FALTA anterior mencionaba también el *peletizado*; el docente no lo
incluyó y no se agregó por nuestra cuenta.

**Correcciones de redacción (26 nov)**

| Antes | Después | Por qué |
|---|---|---|
| Micorrizas: el hongo que *le alarga la raíz* | …el hongo que *explora donde la raíz no llega* | Sonaba mal y era inexacto: el hongo no alarga la raíz |
| Fijadores de nitrógeno: *sacarlo* del aire | …*tomarlo* del aire | Coloquial y brusco |
| Solubilizadores: *abrir lo que* está bajo llave | …*liberar el que* está bajo llave | Más preciso |
| PGPR: *los* que mandan señales | PGPR: *las bacterias* que mandan señales | Concordancia |
| Con qué *NO* se puede mezclar | Con qué *no* se puede mezclar | La mayúscula gritaba |
| *Abren* el fósforo bloqueado (diapositiva, 7 dic) | *Liberan* el fósforo bloqueado | El mazo no había heredado la corrección del libro |

**Decisiones de contenido**
- El cuadro de compatibilidad usa «Compatible / Espaciar / No mezclar» en vez
  de los círculos de color del original: en impresión no se distinguen.
- Los porcentajes de la investigación (50 % menos N, 25 % más rendimiento) se
  presentan como techos reportados, no como promesa.
