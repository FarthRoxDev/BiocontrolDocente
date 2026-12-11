# BiocontrolDocente

Proyecto de producción editorial para el curso de biocontrol del Lab Biocontrol CIB (TEC).
Convierte el material que entregan los docentes en tres entregables sincronizados por capítulo:

1. **Libro del productor** — libro de texto didáctico (A4, estilo escolar), con ejercicios y notas.
2. **Presentación** — mazo 16:9 que el expositor pasa mientras el productor sigue el libro.
3. **Edición docente** — el mismo libro con respuestas, guion de clase y notas ampliadas.

## Flujo de trabajo

```
material del docente (.pptx/.docx/.pdf)
  └─ build/scripts/ingerir_fuentes.py  ──>  01-fuente.md   (transcripción fiel)
  │                                    └─>  diseno/assets/capNN/  (imágenes extraídas)
       └─ skill redactar-capitulo      ──>  02-libro.md
            ├─ skill generar-ejercicios ──> 03-ejercicios.md
            ├─ skill generar-diapositivas ─> 05-diapositivas.md
            └─ skill edicion-docente    ──> 04-docente.md
                 └─ build/scripts/construir_*.py ──> salidas/ (PDF, PPTX)
```

## Montar el proyecto en otra máquina

Paso a paso para Windows en **`MONTAJE.md`**. Resumen:

```bash
pip install -r requisitos.txt
python -m playwright install chromium      # solo si no hay Chrome/Edge instalado
python3 build/scripts/comprobar_entorno.py # dice qué falta antes de construir nada
```

No hace falta Node: libro y presentación usan el mismo Playwright de Python.
`ingerir_fuentes.py` acepta archivos sueltos, comodines (los expande él mismo,
porque PowerShell no lo hace) o una carpeta entera con el material.

## El libro completo es la referencia

En clase se reparte **el libro completo**. Por eso hay **una sola paginación
para todo**: la del libro completo. Diapositivas («Libro pág. N»), guion
docente y ejercicios citan sus páginas, y el folleto de cada módulo es un
tramo del libro completo con los mismos folios. Da igual abrir el folleto o el
libro entero: la página 41 es la misma.

- La edición docente pagina **idéntica** a la del productor; las guías de clase
  van todas al final, en un apéndice, fuera del índice.
- Todo dice **«módulo»**, nunca «capítulo» (las carpetas `capNN` son internas).
- Los verificadores leen `salidas/libro-completo/mapas/capNN-paginas.json`.
  Construir solo el libro de un módulo no alcanza: sus páginas son otras.

## Comandos

```bash
python3 build/scripts/ingerir_fuentes.py contenido/fuentes/*.pptx --capitulo cap01 --docente "Nombre"
```

Secuencia completa para regenerar todo (el orden importa):

```bash
# 1. portadas de los folletos (también sirve como vista rápida de un módulo)
python3 build/scripts/construir_libro.py --capitulo capNN
python3 build/scripts/construir_libro.py --capitulo capNN --edicion docente
# 2. libro completo: mide la paginación de referencia
python3 build/scripts/construir_libro_completo.py
# 3. referencias a esas páginas, módulo por módulo
#    (si un módulo cambió de largo: ANTES de tocar el contenido guardar una
#    copia del libro completo y de salidas/libro-completo/mapas/, y aquí correr
#    remapear_paginas.py --antes copia.pdf --mapas-antes copia-mapas --escribir,
#    que mueve las páginas citadas en prosa según dónde quedó su contenido)
python3 build/scripts/realinear_paginas.py --capitulo capNN
# 4. reimprimir con los números buenos, en las dos ediciones
python3 build/scripts/construir_libro_completo.py
python3 build/scripts/construir_libro_completo.py --edicion docente
# 5. presentaciones y verificación
python3 build/scripts/construir_presentacion.py --capitulo capNN
python3 build/scripts/verificar_sync.py --capitulo capNN    # código 0
# 6. folletos por módulo y zips
python3 build/scripts/extraer_folletos.py
python3 build/scripts/empaquetar.py --todos
```

## Documentación del proyecto

| Archivo | Para qué |
|---|---|
| `docs/BITACORA.md` | Qué se hizo, en qué orden y por qué; errores encontrados y cómo se corrigieron |
| `docs/REGISTRO-DE-CAMBIOS.md` | Cada cambio en el contenido y el diseño, por módulo. **Base de la versión final** |
| `docs/PENDIENTES.md` | Lo que falta, agrupado por quién lo resuelve |
| `docs/CONSULTAS-A-DOCENTES.md` | Los correos para pedirle a cada docente lo que falta |

**Toda corrección, dato incorporado o cambio de diseño se anota en
`docs/REGISTRO-DE-CAMBIOS.md` en el momento en que se hace**, y lo que se
resuelve se tacha en `docs/PENDIENTES.md`. Sin eso no se puede armar la
versión final ni mostrarle a cada docente qué se tocó de su texto.

## Reglas del proyecto

- **Colores, tipografía y espaciado viven solo en `diseno/css/tokens.css`.** Usar `var(--bc-*)`;
  no introducir valores literales en otras hojas de estilo.
- **El formato de contenido está fijado en `contenido/ESQUEMA.md`.** Los bloques `:::nombre`
  son el contrato entre el contenido y los motores de maquetación.
- **No inventar datos técnicos.** Dosis, concentraciones, cepas comerciales y precios solo
  pueden salir de `01-fuente.md`. Si falta un dato, dejar
  `<!-- FALTA: confirmar con el docente -->` en su lugar. Un productor puede actuar sobre
  una cifra equivocada: este es el riesgo más serio del proyecto.
- **El contenido de muestra se marca `[MUESTRA]`** y no se atribuye a ningún docente.
- Cada capítulo declara en `meta.yaml` el docente que aportó el material.
- **Los originales de los docentes no se commitean** (están en `.gitignore`): viven en
  OneDrive. El repo versiona lo que sale de ellos — `01-fuente.md` y las imágenes
  extraídas a `diseno/assets/capNN/`, que el libro necesita para construirse.

## Docentes y módulos

La numeración del temario oficial **no coincide** con el orden de las carpetas
`capNN` (que nació del orden en que se pidió el demo). Las carpetas no se
renombran para no romper historial ni rutas de `diseno/assets/`; el número que
se imprime sale de `modulo:` en cada `meta.yaml`.

| Carpeta | Módulo del temario | Tema | Fuente ingerida | Docente |
|---|---|---|---|---|
| cap01 | 4 | Biofertilización y micorrizas | sí | MSc. William Watson Guido |
| cap02 | 1 | Material de siembra élite y semilla artificial | sí | MSc. Luis Barboza Fallas |
| cap03 | 3.1 | Monitoreo y control de insectos | sí | Dr. Randall Chacón Cerdas |
| cap04 | 2 | Salud del suelo y biocontrol de enfermedades y plagas | sí | Dr. William Rivera Méndez |
| cap05 | 3.2 | Tratamientos poscosecha | sí | *probablemente Randall Chacón — por confirmar* |

El temario completo está en `referencias/temario-capacitaciones.docx`.

Proyecto de Extensión: *Fortalecimiento de las capacidades productivas del sector hortícola
mediante la formación en biotecnología agrícola aplicada a la producción agropecuaria sostenible
para agricultores y extensionistas*. Tecnológico de Costa Rica.
