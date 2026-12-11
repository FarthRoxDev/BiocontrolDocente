# Bitácora del proyecto

Qué se hizo, en qué orden y por qué. Para el detalle de cada cambio en el
contenido, ver `REGISTRO-DE-CAMBIOS.md`; para lo que falta, `PENDIENTES.md`.

**Proyecto de Extensión:** Fortalecimiento de las capacidades productivas del
sector hortícola mediante la formación en biotecnología agrícola aplicada a la
producción agropecuaria sostenible para agricultores y extensionistas.
Tecnológico de Costa Rica.

**Obra:** *Biotecnología agrícola aplicada. Guía para agricultores y
extensionistas.* Cinco módulos, cada uno en tres entregables: libro del
productor, presentación y edición docente.

---

## Equipo docente

| Módulo | Tema | Carpeta | Docente |
|---|---|---|---|
| 1 | Material de siembra élite y semilla artificial | cap02 | MSc. Luis Barboza Fallas |
| 2 | Salud del suelo y biocontrol de enfermedades y plagas | cap04 | Dr. William Rivera Méndez |
| 3.1 | Monitoreo y control de insectos | cap03 | Dr. Randall Chacón Cerdas |
| 3.2 | Tratamientos poscosecha | cap05 | *probablemente* Dr. Randall Chacón Cerdas — **por confirmar** |
| 4 | Biofertilización y micorrizas | cap01 | MSc. William Watson Guido |

Las carpetas `capNN` no siguen el orden del temario porque nacieron del orden
en que se pidió el primer demo. No se renombran (rompería el historial y las
rutas de imágenes): el número que se imprime sale de `modulo:` en cada
`meta.yaml`, y el libro completo ordena los módulos por ese campo.

---

## Cronología

### 10 de noviembre — el sistema
- El repositorio estaba vacío y el material de los docentes no era accesible
  desde la sesión (vivía en OneDrive). Se construyó todo el sistema con un
  capítulo de **muestra**, marcado `[MUESTRA]`, para probar el formato.
- Motores: ingesta del material (PPTX/DOCX/PDF → markdown, con extracción de
  imágenes), libro A4 en PDF, edición docente, presentación 16:9 en PDF y PPTX.
- **Sincronía libro ↔ presentación:** cada diapositiva declara la página del
  libro que acompaña y la muestra en pantalla («Libro pág. N»);
  `verificar_sync.py` comprueba que ese número sea verdad.
- Se descartó LaTeX: el libro necesita cajas de color y figuras a sangre, y
  HTML + CSS paginado comparte la hoja de estilo con la presentación.

### 11 de noviembre — el material real
- Llegan cuatro de los cinco materiales. Se ingieren; el `.pptx` de siembra
  élite traía 74 imágenes de las que solo 8 eran distintas (el resto, adornos
  de plantilla, se descartan por hash).
- Se descubre que la numeración del temario no coincide con las carpetas.
- **Biofertilización se reescribe desde el material real** y el usuario valida
  el tono: lenguaje de finca, frases cortas, «usted», sin perder lo técnico.
  Ejemplo del criterio: «biotrofos obligados» pasa a «sin raíz viva se mueren».
- Fondo blanco por defecto (antes crema).
- **Figuras:** se intentó generarlas con IA. Llegaron a 200×133 px (inservible
  para imprimir) y sin el mecanismo pedido. Se dibujaron como SVG vectorial; la
  de la micorriza se genera por ramificación recursiva con semilla fija.
- Agentes en paralelo producen siembra élite, insectos y poscosecha.
- Las fotos del material venían como PNG: el libro de siembra élite pesaba
  15 MB. Se escribió un optimizador que lo dejó en 2 MB.
- Llega la guía en Word de siembra élite (5 041 palabras, un 51 % más que la
  presentación) y se incorpora a su fuente.

### 26 de noviembre — el módulo que faltaba
- William Rivera entrega salud del suelo. El documento no traía ninguna
  imagen, aunque el texto cita cuatro figuras; las citas quedaron vacías y una
  dirección web aparece como «XXXXXXXXXXXXX».
- Se confirma la autoría de cuatro módulos.
- **Identidad TEC:** el logotipo se extrae del Manual de Identidad como SVG
  vectorial; portada en azul PANTONE 295C (#002855); nombre del proyecto en
  portada y créditos.
- El título provisional «Biocontrol en el lote», inventado al principio y
  repetido en el encabezado de cada página, se reemplaza por el definitivo.
- La presentación pasa a entregarse **editable** (cajas de texto nativas de
  PowerPoint) en vez de una imagen por diapositiva.

### 4 de diciembre — consistencia y libro completo
- El azul pasa de la portada a **toda la estructura**: títulos, cintillos,
  índice, tablas, resumen, numeración. El verde queda en las cajas didácticas,
  donde es código de color y no decoración.
- **Revisión de redacción** de los cinco módulos. Más de 40 correcciones; las
  importantes son metáforas que describían mal el mecanismo (ver registro).
- **Libro completo:** los cinco módulos en un solo PDF, con paginación
  continua, portada general e índice general, en el orden del temario.

### 7 de diciembre — segunda ronda
- Las presentaciones seguían en verde: el cambio de color no se había llevado
  a la hoja de las diapositivas ni al constructor del `.pptx`. Corregido.
- William Watson responde con las presentaciones comerciales, el único hueco
  de su módulo. Se incorpora.
- Se detecta que el material de poscosecha probablemente es de Randall Chacón.
- **La edición docente no paginaba igual que el libro del productor.** Los
  títulos de la guía de clase entraban al índice y la guía se insertaba antes
  de los ejercicios: cada «libro, página N» del guion apuntaba a otra página en
  el ejemplar del docente. Ahora la guía va al final de cada módulo y las dos
  ediciones coinciden página por página hasta donde empieza la guía.

### 8 de diciembre — una sola paginación
- Se decide que en clase se reparte **el libro completo**. Hasta ahora
  diapositivas, guion y ejercicios citaban las páginas del folleto de cada
  módulo (todos empezaban en la 4), que no coinciden con el libro completo.
- Se pasa todo a la paginación del libro completo. Antes de reescribir se
  comprobó que la diferencia entre folleto y libro completo era **constante
  dentro de cada módulo** (+4, +30, +59, +100, +125): así el traslado de las
  757 referencias es exacto. Después se verificó que cada página citada cae
  dentro del rango de su módulo.
- Los folletos por módulo pasan a ser tramos del libro completo con sus mismos
  folios. La edición docente completa lleva las guías en un apéndice final, y
  sus páginas 3 a 151 son idénticas a las del productor (verificado página por
  página).
- Todo dice «módulo»; antes se mezclaba con «capítulo».

### 11 de diciembre — llega el documento revisado de Rivera
- William Rivera mandó su capítulo corregido: trae las cuatro figuras, las
  citas completas, la bibliografía (23 referencias) y la dirección de la
  plataforma del SFE. No trae los otros cuatro datos que se le pidieron.
- El contenedor de trabajo se había reiniciado: se perdieron `salidas/` y los
  originales locales (los dos se regeneran o viven en OneDrive). Se
  reinstalaron dependencias con `requisitos.txt`; `comprobar_entorno.py` en
  verde.
- Antes de tocar nada se construyó el libro completo y se guardó como
  referencia («antes»). Las figuras alargan el módulo 2 de forma desigual,
  así que sumar un número fijo a las páginas citadas no servía. Se escribió
  `remapear_paginas.py`: compara el texto de cada página vieja con el libro
  nuevo y mueve cada cita a donde quedó su contenido; si la página abría una
  sección, la cita sigue a la sección.
- Al revisar a mano las citas del módulo 2 aparecieron errores **anteriores**
  y repartidos en todos los módulos: tablas, figuras y actividades citadas una
  página antes de donde se imprimen, pies de diapositiva con la numeración
  vieja de figuras, y concordancias rotas del cambio «Cuadro» → «Tabla»
  («el Tabla 3.1.4»), algunas apuntando además a la tabla equivocada. Se
  verificaron todas contra el PDF y se corrigieron.
- La bibliografía, puesta después del resumen, separaba el título «Resumen del
  módulo» de su recuadro. Las referencias pasan antes del resumen.

---

## Errores propios encontrados y corregidos

Se documentan porque se repiten fácil, sobre todo con trabajo en paralelo.

| Error | Cómo se detectó | Arreglo |
|---|---|---|
| Marcas de página corridas una página | `verificar_sync` | `realinear_paginas.py`, que corrige solas las referencias |
| Guion docente citando 16 diapositivas cuando el mazo tenía 18 | revisión manual | el guion cita número **y** título de cada diapositiva |
| Aviso HTML antes del front-matter, que corría el capítulo una página | `verificar_sync` (el PDF se veía bien) | el front-matter va siempre primero |
| Numeración por carpeta (módulo 1 con tablas «2.x») | revisión del usuario | el prefijo sale del módulo; admite «3.1» |
| Índice general sin folios en las secciones | revisión del usuario | se miden todas contra el PDF |
| Número de figura impreso dos veces (43 casos) | revisión del usuario | pies y títulos sin número a mano |
| Ejercicios del libro completo impresos como código | revisión del usuario | una sola macro de ejercicios para las dos salidas |
| Presentaciones en verde tras el cambio a azul | verificación pedida por el usuario | mismo criterio de color en libro y diapositivas |
| Edición docente con 2 páginas de corrimiento y ejercicios ~18 páginas más atrás | lo señaló un agente al integrar un módulo | guía al final y fuera del índice; se verifica que las dos ediciones coincidan |

| Concordancia «el Tabla» y tablas equivocadas tras reemplazar «Cuadro N» por «Tabla M.N» | revisión de citas al integrar a Rivera | se mapea cada cuadro de la fuente a la tabla que de verdad se imprime, y se verifica contra el PDF |
| Citas a tablas y actividades una página antes de donde se imprimen | cruce automático de «Tabla X, página N» con el PDF | se corrigen con la página real; queda el cruce como verificación |
| Portada del mazo y marca de apertura sin realinear (no tienen sección) | rango de páginas por módulo | `remapear_paginas.py` también mueve los `pagina:` sin sección |

**Lección general:** las piezas que se referencian entre sí (libro, mazo, guion,
índice) se desfasan cuando se generan por separado. Los verificadores
automáticos atraparon las mismas fallas que no se veían a simple vista.

---

## Reglas que gobiernan el contenido

1. **No se inventa ningún dato técnico.** Dosis, concentraciones, umbrales,
   cepas y precios solo salen del material del docente. Donde falta, va
   `<!-- FALTA: confirmar con el docente -->`.
2. **No se adivina la autoría.** Si no está confirmada, `docente: null`.
3. **Las metáforas tienen que describir bien el mecanismo.** Una frase linda
   que dice algo falso es peor que una plana.
4. Los colores institucionales viven solo en `diseno/css/tokens.css`.
5. Los originales de los docentes no se versionan; sí su transcripción
   (`01-fuente.md`) y las imágenes extraídas.
