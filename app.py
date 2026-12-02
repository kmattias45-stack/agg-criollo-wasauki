"""Interfaz del diario de Agg Criollo Wasauki."""
import json
from datetime import date
from pathlib import Path

import streamlit as st

RAIZ = Path(__file__).resolve().parent
MESES = {"10": "Octubre", "11": "Noviembre"}
DIAS = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")


def cargar_diario():
    """Lee la ficha y ordena las entradas por fecha."""
    diario = json.loads((RAIZ / "datos" / "diario.json").read_text(encoding="utf-8"))
    return diario["identidad"], sorted(diario["entradas"], key=lambda entrada: entrada["fecha"])


def fecha_legible(fecha):
    """Devuelve una fecha en español."""
    dia = date.fromisoformat(fecha)
    return f"{DIAS[dia.weekday()].capitalize()} {dia.day} de {MESES[fecha[5:7]].lower()}"


def filtrar_entradas(entradas):
    """Muestra los filtros y devuelve las entradas seleccionadas."""
    izquierda, derecha = st.columns(2)
    mes = izquierda.selectbox("Mes", ["Todos", *MESES.values()])
    temas = derecha.multiselect("Temas", sorted({entrada["tema"] for entrada in entradas}))
    return [
        entrada for entrada in entradas
        if (mes == "Todos" or MESES[entrada["fecha"][5:7]] == mes)
        and (not temas or entrada["tema"] in temas)
    ]


def mostrar_fotos(fotos):
    """Organiza las fotos en filas de hasta tres, en el orden recibido."""
    for inicio in range(0, len(fotos), 3):
        columnas = st.columns(3)
        for columna, (nombre, pie) in zip(columnas, fotos[inicio:inicio + 3]):
            columna.image(str(RAIZ / "fotos" / nombre), caption=pie, width="stretch")


def mostrar_entrada(entrada):
    """Presenta el relato, la reflexión y las fotos de una fecha."""
    with st.container(border=True):
        st.caption(f"{fecha_legible(entrada['fecha'])} · {entrada['tema']}")
        st.subheader(entrada["titulo"])
        st.markdown(entrada["relato"])
        if entrada["dificultad"]:
            st.markdown(f"**Dificultades** · {entrada['dificultad']}")
        st.markdown(f"**Reflexión** · {entrada['reflexion'] or 'Pendiente en el diario original.'}")
        mostrar_fotos([(nombre, f"Foto {orden}") for orden, nombre in enumerate(entrada["fotos"], 1)])


def principal():
    """Construye la portada, la línea del tiempo y la galería."""
    st.set_page_config(page_title="Diario de Agg Criollo Wasauki", page_icon="🥚", layout="wide")
    identidad, entradas = cargar_diario()
    portada, ficha = st.columns([3, 2], vertical_alignment="center")
    with portada:
        st.title("🥚 Agg Criollo Wasauki")
        st.markdown("### Diario de aventuras")
        total_fotos = sum(len(entrada["fotos"]) for entrada in entradas)
        st.caption(f"Octubre–noviembre de 2026 · {len(entradas)} entradas · {total_fotos} fotos")
    with ficha:
        with st.container(border=True):
            st.subheader("Ficha de identidad")
            for campo, valor in identidad.items():
                st.markdown(f"**{campo}** · {valor}")

    st.divider()
    seleccion = filtrar_entradas(entradas)
    st.caption(f"Entradas visibles · {len(seleccion)} de {len(entradas)}")
    if not seleccion:
        st.info("No hay entradas con esta combinación de filtros.")
        return

    linea, galeria = st.tabs(["Línea del tiempo", "Galería"])
    with linea:
        mes_anterior = None
        for entrada in seleccion:
            mes = MESES[entrada["fecha"][5:7]]
            if mes != mes_anterior:
                st.header(mes)
                mes_anterior = mes
            mostrar_entrada(entrada)
    with galeria:
        fotos = [
            (nombre, f"{fecha_legible(entrada['fecha'])} · Foto {orden}")
            for entrada in seleccion
            for orden, nombre in enumerate(entrada["fotos"], 1)
        ]
        mostrar_fotos(fotos)


if __name__ == "__main__":
    principal()
