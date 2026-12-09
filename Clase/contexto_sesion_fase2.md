# Contexto para continuar: Fase 2 Formulación (PSSU 700004)

- Fecha de corte: 2026-12-09. Plazo de entrega en campus: 2026-12-10.
- Estudiante: Pablo Javier Alejandro Pérez Jiménez.
- Documento vigente: `Fase 2 Formulacion - Pablo Perez final v5.pdf` (y `.docx`), en la raíz del repositorio. La v4 se conserva como referencia.
- Hallazgos completos de la revisión: `claude_code/hallazgos_revision_fase2_v4.md`.

## Qué exige la guía y la rúbrica

- PDF con normas APA 7 que incluya: portada, introducción, diagnóstico solidario (con el Mapa de Sueños), formulación del plan de acción solidaria, conclusiones y referentes.
- Mapa de Sueños construido presencialmente y de forma colectiva, con materiales físicos. Sin herramientas digitales, plataformas de diseño ni IA. Con fotografías de la construcción.
- Video testimonial del líder o lideresa de 2 a 4 minutos, público, con las tres preguntas de la guía, y consentimiento firmado (líder con cédula y teléfono, y estudiante).
- Plan de acción vinculado al diagnóstico, a los 17 ODS y al programa académico.
- Plantilla "Fase 2 – Formulación" de la universidad, sin las indicaciones de la plantilla.
- Según la transcripción: tabla de contenido con páginas, portada con programa académico y tutor, mención de la red social X, y la comunidad nombrada en la introducción.
- Rúbrica: "Supera lo esperado" (135–150), "Satisfactorio" (91–135), "No satisfactorio" (0–90). El uso de IA sin validación cae en "No satisfactorio".

## Estado

- Revisión adversarial completa. 18 hallazgos, de los cuales 3 críticos: indicios de IA en la Figura 2, consentimiento del líder ausente, y enlace de video que responde 404.
- Los archivos de revisión están en `claude_code/` y `Clase/`. Destino de publicación: `juliomario11/apa_borrar`, rama `main`.
- Pendiente: push a GitHub, que requiere credenciales válidas del usuario.

## Pendientes para el estudiante, en orden de prioridad

- [ ] 1. Confirmar el origen de la Figura 2 con el archivo original y sus metadatos. Figura retirada del v5; queda un espacio en blanco del mismo tamaño para pegar la foto real. Si no es una foto real de la sesión, no pegarla.
- [ ] 2. Adjuntar el consentimiento firmado del líder (con cédula y teléfono) y la hoja física de asistencia firmada.
- [ ] 3. Verificar que el video sea público y funcione. Corregir el enlace en la Tabla 6. Enlace sin cambios por decisión del usuario.
- [x] 4. Agregar tabla de contenido con páginas; nombrar programa y tutor en la portada; mencionar la red social X; nombrar la comunidad en la introducción.
  - Pendiente dentro del apartado de X: enlaces reales de las publicaciones.
- [ ] 5. Corregir "seis pasos" frente a "cinco pasos", el error de "autorización del tutor" para imágenes y video, y la frase "impresos con imágenes".
  - [x] "seis pasos" cambiado a "cinco pasos".
  - [x] "autorización del tutor" cambiada a "de la lideresa".
  - [ ] Frase "impresos con imágenes": pendiente confirmar el origen de los paneles.
- [ ] 6. Decidir con el tutor si se necesitan gráficos y si los 4 ODS son suficientes.
- [ ] ~~7. Revisar en Turnitin antes de entregar.~~ Omitido por decisión del usuario.

## Restricciones

- No hacer commit ni push sin pedido explícito.
- No inventar datos, firmas, enlaces ni fotografías para completar el documento.
- No usar `devin/fill_doc.py` ni `devin/gen_figs.py` para regenerar el documento: contienen datos ficticios.
- El token de GitHub quedó expuesto en el chat. Revocarlo y crear uno nuevo. No guardarlo en archivos.

## Rutas útiles

- Transcripción: `Clase/transcripcion.txt`. Aviso: `Clase/aviso_recta_final.txt`.
- Guía y rúbrica en texto: `devin/review/`.
- Imágenes extraídas del PDF: `/tmp/review/pdfimg/` (temporal, se pierde al reiniciar).
- Texto del PDF: `/tmp/review/final_pdf.txt` (temporal).
- Copia del repositorio remoto usada para leer el aviso: `/tmp/apa_remote/` (temporal).
