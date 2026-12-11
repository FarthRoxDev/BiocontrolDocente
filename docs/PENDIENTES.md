# Pendientes

Lo que falta para la **versión final**, agrupado por quién lo resuelve.
Cuando algo se resuelve, se tacha aquí y se anota en `REGISTRO-DE-CAMBIOS.md`.

Los correos para pedir cada cosa están en `CONSULTAS-A-DOCENTES.md`.

---

## De los docentes

### MSc. Luis Barboza Fallas — Módulo 1, Material de siembra élite
Correo listo para enviar.
- [ ] Prendimiento aceptable al día 30 y a partir de cuándo reclamar al vivero
- [ ] Umbral de rechazo de un lote completo
- [ ] Aclimatación: duración de cada paso, % de sombra, rango de humedad
- [ ] Trasplante: profundidad de siembra y horas máximas del cepellón fuera de sombra
- [ ] Material preinoculado: dosis y almacenamiento de los productos del país
- [ ] Parcela testigo: tamaño mínimo y número de plantas a contar
- [ ] Semilla artificial: cultivos con disponibilidad en Costa Rica, protocolo y costo

### Dr. William Rivera Méndez — Módulo 2, Salud del suelo y biocontrol
Mandó el documento revisado el 11 dic. Correo actualizado con lo que falta.
- [x] ~~Las cuatro figuras (2.1 a 2.4)~~ — **llegaron el 11 dic**, en el libro
- [x] ~~Bibliografía~~ — **llegó el 11 dic** (23 referencias), al final del módulo
- [x] ~~Dirección de la plataforma de consulta de registros~~ — plataforma de insumos del SFE
- [x] ~~Manual de libre acceso~~ — se pide por correo al docente; así quedó en el libro
- [ ] Vida útil del cuarto nivel tecnológico
- [ ] Rangos adecuados de la Tabla 2.1 (su «Cuadro 2.1»: solo trae materia orgánica y conductividad)
- [ ] Tema del temario sin desarrollar: usos según preparación del suelo y etapa del cultivo
- [ ] Tema del temario sin desarrollar: casos concretos de biocontrol aplicado

### Dr. Randall Chacón Cerdas — Módulos 3.1 y 3.2
Correo listo para enviar.

*Insectos (3.1)*
- [ ] Umbrales de acción por plaga y cultivo
- [ ] Número de plantas o puntos por hectárea por recorrido
- [ ] Frecuencia de monitoreo
- [ ] Rotación por modo de acción: secuencia IRAC y duración de ventanas
- [ ] Confirmar dos descripciones del cuadro de revisión (tallos y raíces)

*Poscosecha (3.2)*
- [ ] **Confirmar autoría.** Todo indica que es suyo; hasta que lo confirme,
      el módulo sale sin autor en los créditos
- [ ] **Agua de lavado: concentración, pH y tiempo bajo normativa de Costa Rica.**
      El más urgente: es inocuidad de alimento que se vende
- [ ] Índices de madurez por cultivo
- [ ] Temperaturas, humedad relativa y tiempos máximos de almacenamiento

*Para los dos módulos*
- [ ] Los tres o cuatro cultivos reales de los productores que asistirán

### MSc. William Watson Guido — Módulo 4, Biofertilización
- [x] ~~Presentaciones comerciales~~ — **respondido el 7 dic**, incorporado
- [ ] *(menor, no bloquea)* Una imagen de su documento original venía en
      formato EMF, que el PDF no puede incrustar. Si interesa, pedirla en PNG.

---

## Del proyecto (no dependen de los docentes)

- [ ] **Siembra élite:** reescribir el capítulo desde la fuente completa. La
      guía en Word (5 041 palabras) se incorporó a la fuente, pero el texto del
      libro se redactó solo con la presentación. Aporta secciones enteras: ficha
      de recepción en finca, prueba de compatibilidad en frasco, material sexual
      frente a vegetativo, recepción y transporte, cómo leer una plántula.
      **Conviene hacerlo junto con la respuesta de Barboza**, para no tocarlo dos veces.
- [x] ~~¿Qué libro usa el productor en clase?~~ — **el libro completo** (decidido
      el 8 dic). Todo pasó a su paginación; los folletos por módulo son tramos
      del libro completo con sus mismos folios.
- [ ] **Orden y numeración de los módulos.** El temario numera 1, 2, 3.1, 3.2 y 4.
      El libro completo sigue ese orden. Decidir si la versión final conserva
      «3.1» y «3.2» o renumera de 1 a 5.
- [ ] **Edición docente:** la franja lateral de respuestas y el minutaje al
      margen descritos en `plantillas/docente/README.md` no están implementados.
      Hoy la guía docente va al final de cada módulo, a propósito: así la
      edición docente pagina igual que la del productor y las páginas que cita
      el guion valen en los dos ejemplares.
- [ ] **Guías docentes con nombres de archivo.** Varias guías impresas dicen
      «`meta.yaml`», «`05-diapositivas.md`» o «`02-libro.md`» (46 menciones en
      los cinco módulos). Son rutas internas: en la versión final deberían decir
      «la presentación», «el libro», etc.
- [ ] **PaperBanana + Three.js** (plan en `PLAN-paperbanana.md`): diferido.
      Sería un entregable aparte para el expositor, no parte del libro impreso.
- [ ] **Montaje local** en la computadora del usuario (`montar.bat`). Claude
      Code ya está instalado; falta clonar el repositorio en `C:\Proyectos`.

---

## Para cerrar la versión final

Cuando lleguen las respuestas:

1. Ingerir cada respuesta como fuente adicional del módulo
   (`ingerir_fuentes.py` con el archivo original y el nuevo).
2. Reemplazar cada marcador `FALTA` por el dato y anotarlo en el registro.
3. Reconstruir los cinco módulos y verificar sincronía y paginación.
4. Reconstruir los dos libros completos y los cinco zips.
5. Seguir la secuencia de `CLAUDE.md` (§ Comandos): el libro completo se
   construye **antes** de realinear, porque es la referencia de páginas.
6. Comprobar que no quede ningún `FALTA` en los libros:
   `grep -rn "FALTA: confirmar" contenido/capitulos/*/02-libro.md`
7. Pasada final de lectura completa, página por página.
