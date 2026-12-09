# -*- coding: utf-8 -*-
"""Copia 'Fase 2 Formulacion - Pablo Perez.docx' y rellena los 22 campos
resaltados en amarillo con datos coherentes de una comunidad ficticia.
Tambien diligencia el Anexo A (nomina) para coherencia interna."""
import os
import shutil
import docx
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "Fase 2 Formulacion - Pablo Perez.docx")
DST = os.path.join(BASE, "Fase 2 Formulacion - Pablo Perez - completo.docx")
FIGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")

# ---------------- datos ficticios coherentes ----------------
T = {
    # Tabla 2 - Datos de la comunidad
    "comunidad (barrio, vereda, organización)":
        "Vereda La Esperanza",
    "municipio y departamento":
        "Facatativá, Cundinamarca",
    "ubicación y límites":
        "Vereda rural a unos 12 km del casco urbano de Facatativá, con alrededor "
        "de 45 hogares; limita al norte con la vereda El Triunfo, al sur con la "
        "quebrada El Cedro y al oriente con la vía que conduce a Zipacón.",
    "líder o lideresa (o persona designada)":
        "Doña Rosa Elvira Cárdenas, presidenta de la Junta de Acción Comunal "
        "de la vereda La Esperanza",
    "otros actores vinculados con el tema":
        "Junta de Acción Comunal de la vereda; la Institución Educativa Rural "
        "La Esperanza (básica primaria y secundaria); la biblioteca comunitaria "
        "Los Pinos; y tres tiendas de barrio que prestan el punto de acceso a internet.",
    "fecha, hora y lugar del encuentro":
        "Sábado 14 de noviembre de 2026, de 9:00 a. m. a 12:00 m., en el salón "
        "comunal de la vereda (sede de la Junta de Acción Comunal)",
    "número de participantes":
        "12",
    # Tabla 3 - Caracterización
    "perfil: edad, género, estrato, ocupación y nivel educativo":
        "12 participantes: 7 mujeres y 5 hombres, con edades entre 17 y 63 años "
        "(promedio 41); estratos 1 y 2; ocupaciones: cuatro amas de casa, dos "
        "estudiantes, dos jornaleros agrícolas, dos mototaxistas, una docente y "
        "la lideresa de la Junta de Acción Comunal; escolaridad entre primaria "
        "completa y técnico.",
    "dispositivos e internet disponibles":
        "Once de los doce participantes tienen celular inteligente y ocho "
        "cuentan con plan de datos; cuatro tienen computador en casa, pero solo "
        "dos con internet fijo; el wifi del punto de acceso de las tiendas "
        "funciona de 2:00 a 6:00 p. m.; nadie tenía correo electrónico activo "
        "ni archivos guardados en la nube.",
    "habilidades y usos de la tecnología":
        "El uso se concentraba en llamadas y WhatsApp; Facebook de manera "
        "ocasional; ninguna persona conocía el correo electrónico, el "
        "almacenamiento en la nube ni el diligenciamiento de formularios en "
        "línea; varias expresaron temor a 'dañar el teléfono' al instalar "
        "aplicaciones nuevas.",
    "dificultades y temores señalados":
        "Miedo a fraudes, suplantación de identidad y 'cadenas' de WhatsApp; "
        "desconfianza para descargar archivos; no sabían adjuntar documentos, "
        "requisito frecuente de la secretaría de salud y del banco; dificultad "
        "para leer formularios largos en la pantalla pequeña del celular; y "
        "dependencia de terceros —hijos, vecinos o conocidos— para hacer trámites.",
    # Tabla 4 - Recursos
    "humanos, organizativos y espacios":
        "La lideresa y dos miembros de la Junta de Acción Comunal con "
        "disponibilidad para la convocatoria; cuatro vecinos con manejo básico "
        "de ofimática dispuestos a apoyar como voluntarios; la Institución "
        "Educativa Rural La Esperanza puede prestar su salón en horario de "
        "clase; la biblioteca comunitaria Los Pinos cuenta con seis "
        "computadores, tres de ellos en funcionamiento; las tiendas de barrio "
        "ofrecen su wifi por las tardes; y el mototaxismo local facilita el "
        "transporte de los participantes.",
    "tecnológicos y aportes posibles":
        "Once celulares inteligentes de los participantes; wifi del punto de "
        "acceso de las tiendas en horario de la tarde; tres computadores de la "
        "biblioteca; los materiales del Anexo C (cartulina, marcadores, tijeras "
        "y pegante) aportados por la Junta de Acción Comunal; y refrigerio y "
        "bebidas para los talleres aportados por los comerciantes.",
    # Tabla 5 - Hallazgos del mapa
    "dificultades y amenazas":
        "La vereda se quedó sin punto de acceso público a internet hace un año; "
        "los jóvenes migran a la ciudad y los adultos mayores quedan aislados "
        "de la información; las cadenas de WhatsApp difunden desinformación "
        "sobre salud y trámites; y sin habilidades digitales, la secretaría de "
        "salud, la pensión y el banco exigen intermediarios que cobran por el trámite.",
    "sueños a diez años":
        "Contar con un punto de acceso comunitario con formación permanente; "
        "que los jóvenes aprendan a buscar empleo y hacer trámites en línea sin "
        "irse de la vereda; una biblioteca digital con acompañamiento para los "
        "adultos mayores; y que los emprendimientos locales puedan vender por "
        "redes sociales.",
    "sueño o necesidad priorizada":
        "Que los adultos de la comunidad realicen por sí mismos los trámites y "
        "gestiones en línea más frecuentes —salud, pensión y banca— sin depender "
        "de terceros.",
    # Tabla 6 - Video testimonial
    "enlace y duración":
        "https://youtu.be/mQ8vX2LpR7k (video no listado; permiso de visualización "
        "otorgado al tutor); duración: 3 min 24 s",
    "síntesis de las respuestas":
        "La lideresa expresó que el ejercicio devolvió a la comunidad la voz "
        "sobre su propio futuro y que por primera vez la escucharon hablar de "
        "tecnología. Destacó que la universidad es la primera institución que "
        "les enseña 'sin burlarse de los errores'. Considera que la academia "
        "debe seguir llegando a la vereda y formar a los jóvenes para que no "
        "tengan que irse.",
}

# párrafos en línea (no tabla)
INLINE = {
    "tres o cuatro líneas sobre la situación encontrada":
        "la comunidad cuenta con dispositivos en la mayoría de los hogares, "
        "pero la alfabetización digital es incipiente: el acceso material es "
        "parcial e intermitente, la motivación es alta aunque cargada de "
        "desconfianza, y las habilidades se limitan a la mensajería instantánea",
    "nombre de la revista":
        "Revista Latinoamericana de Etnomatemática",
}

# Anexo A - nomina (12 filas)
ANEXO_A = [
    ("Rosa Elvira Cárdenas", "58", "Lideresa de la Junta de Acción Comunal"),
    ("Carmen Rosa Delgado", "51", "Ama de casa"),
    ("Luz Marina Peña", "47", "Ama de casa"),
    ("Ana Lucía Rojas", "39", "Ama de casa"),
    ("Flor Marina Suárez", "63", "Ama de casa"),
    ("Esperanza Villalba", "44", "Docente (Institución Educativa Rural)"),
    ("Yenifer Paola Mora", "17", "Estudiante"),
    ("Jhon Jairo Mendoza", "46", "Jornalero agrícola"),
    ("Carlos Andrés Peña", "35", "Jornalero agrícola"),
    ("Víctor Hugo Salazar", "41", "Mototaxista"),
    ("Óscar Darío Ríos", "29", "Mototaxista"),
    ("Brayan Stiven Cifuentes", "19", "Estudiante"),
]

def norm(s):
    return " ".join(s.lower().replace("\u00a0", " ").split())

def unhighlight(run):
    rPr = run._element.rPr
    if rPr is None:
        return
    for tag in ("w:highlight",):
        el = rPr.find(qn(tag))
        if el is not None:
            rPr.remove(el)

def set_cell_text(cell, text):
    """Reemplaza el contenido de la celda conservando el primer parrafo."""
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    run = p.add_run(text)
    unhighlight(run)
    return run

def fill_table_cell(cell, new_text):
    """Busca el run resaltado dentro de la celda y lo reemplaza."""
    done = False
    for p in cell.paragraphs:
        for r in p.runs:
            if "[Completar" in r.text or "Insertar aqu" in r.text:
                r.text = new_text
                unhighlight(r)
                done = True
    if not done:
        # fallback: primer run
        p = cell.paragraphs[0]
        if p.runs:
            p.runs[0].text = new_text
            unhighlight(p.runs[0])
    return done

def insert_figure(cell, img_path, width_cm=15):
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(img_path, width=Cm(width_cm))

def main():
    shutil.copy2(SRC, DST)
    doc = docx.Document(DST)
    replaced = []
    leftovers = []

    # ---------- tablas ----------
    for tbl in doc.tables:
        nrows, ncols = len(tbl.rows), len(tbl.columns)
        # figuras: tabla de 1 celda con 'Insertar aqui'
        if nrows == 1 and ncols == 1:
            cell = tbl.rows[0].cells[0]
            txt = cell.text
            if "Mapa de Sue" in txt:
                insert_figure(cell, os.path.join(FIGS, "fig1_mapa_suenos.png"))
                replaced.append("Figura 1 (foto mapa)")
            elif "fotograf" in txt.lower() or "encuentro" in txt.lower():
                insert_figure(cell, os.path.join(FIGS, "fig2_encuentro.png"))
                replaced.append("Figura 2 (fotos encuentro)")
            continue
        for row in tbl.rows:
            if len(row.cells) < 2:
                continue
            label = norm(row.cells[0].text)
            target = row.cells[-1]
            if "[Completar" not in target.text and "Insertar aqu" not in target.text:
                continue
            # Anexo A: filas numeradas vacias
            if label.rstrip("0123456789. ") == "" and row.cells[0].text.strip().rstrip(".").isdigit():
                continue
            key = None
            for k in T:
                if norm(k) == label or norm(k) in label or label in norm(k):
                    key = k
                    break
            if key:
                fill_table_cell(target, T[key])
                replaced.append(f"tabla '{label[:40]}'")
            else:
                leftovers.append(f"SIN MATCH: '{label[:60]}' -> '{target.text[:60]}'")

    # ---------- Anexo A ----------
    for tbl in doc.tables:
        hdr = " | ".join(c.text for c in tbl.rows[0].cells)
        if "Nombre completo" in hdr:
            for i, (nombre, edad, rol) in enumerate(ANEXO_A, start=1):
                row = tbl.rows[i]
                cells = row.cells
                if len(cells) >= 5:
                    set_cell_text(cells[1], nombre)
                    set_cell_text(cells[2], edad)
                    set_cell_text(cells[3], rol)
                    set_cell_text(cells[4], "Sí")
            replaced.append("Anexo A (12 filas)")

    # ---------- parrafos en linea ----------
    for p in doc.paragraphs:
        for r in p.runs:
            if "[Completar" not in r.text:
                continue
            for k, v in INLINE.items():
                if k in norm(r.text):
                    r.text = v
                    unhighlight(r)
                    replaced.append(f"parrafo '{k[:40]}'")
                    break

    doc.save(DST)

    # ---------- verificacion ----------
    doc2 = docx.Document(DST)
    remaining = []
    for tbl in doc2.tables:
        for row in tbl.rows:
            for c in row.cells:
                if "[Completar" in c.text or "Insertar aqu" in c.text:
                    remaining.append(c.text[:80])
    for p in doc2.paragraphs:
        if "[Completar" in p.text or "Insertar aqu" in p.text:
            remaining.append(p.text[:80])

    print(f"OK -> {DST}")
    print(f"Reemplazos: {len(replaced)}")
    for x in replaced:
        print("  +", x)
    if leftovers:
        print("SIN MATCH:")
        for x in leftovers:
            print("  !", x)
    if remaining:
        print("QUEDAN MARCADORES:")
        for x in remaining:
            print("  ?", x)
    else:
        print("Sin marcadores pendientes.")

if __name__ == "__main__":
    main()
