"""Gráfica 2 — Brecha lenguajes usados vs deseados (gráfico mariposa)."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, ACCENT, ACCENT2,
)


def render(data):
    meta("Gráfica 02 — Lenguajes de Programación")
    title("¿Qué lenguajes usan los devs y cuáles quieren usar?")
    subtitle(
        "Hay lenguajes que se usan por necesidad y otros que se desean usar por "
        "elección. La <em>brecha entre uso actual y deseo</em> revela cuáles "
        "tecnologías están creciendo, cuáles estancándose y cuáles los devs "
        "prefieren evitar."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> El porcentaje de "
        "desarrolladores que <em>actualmente usan</em> cada lenguaje (izquierda, "
        "azul) vs. el porcentaje que <em>desea usarlo</em> el próximo año "
        "(derecha, naranja). La diferencia (brecha) es verde si el lenguaje "
        "está ganando demanda y roja si está cayendo.<br><br>"
        "<strong>Por qué importa:</strong> Esta visualización captura el "
        "<em>momentum tecnológico</em> del sector."
    )

    n_langs = st.slider("Número de lenguajes a mostrar", min_value=5, max_value=25, value=20, step=5, key="chart2_n")
    langs = sorted(data["languages"], key=lambda x: x["have_count"], reverse=True)[:n_langs]
    df = pd.DataFrame(langs)
    max_pct = df[["have_pct", "want_pct"]].values.max() * 1.25

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Uso actual",
        x=[-v for v in df["have_pct"]],
        y=df["language"],
        orientation="h",
        marker_color=ACCENT,
        opacity=0.85,
        customdata=df["have_pct"],
        text=[f"{v:.0f}%" for v in df["have_pct"]],
        textposition="outside",
        textfont=dict(color=ACCENT, size=10),
        hovertemplate="<b>%{y}</b><br>Uso actual: %{customdata:.1f}%<extra></extra>",
    ))
    fig.add_trace(go.Bar(
        name="Desea usar",
        x=df["want_pct"],
        y=df["language"],
        orientation="h",
        marker_color=ACCENT2,
        opacity=0.85,
        text=[f"{v:.0f}%" for v in df["want_pct"]],
        textposition="outside",
        textfont=dict(color=ACCENT2, size=10),
        hovertemplate="<b>%{y}</b><br>Desea usar: %{x:.1f}%<extra></extra>",
    ))

    tick_vals = [-40, -30, -20, -10, 0, 10, 20, 30, 40, 50, 60, 70]
    tick_text = ["40%","30%","20%","10%","0","10%","20%","30%","40%","50%","60%","70%"]

    apply_layout(
        fig,
        barmode="overlay",
        height=620,
        xaxis=dict(
            range=[-max_pct, max_pct],
            tickvals=tick_vals, ticktext=tick_text,
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="← Uso actual  |  Desea usar →", font=dict(color=MUTED)),
        ),
        yaxis=dict(
            categoryorder="array",
            categoryarray=df["language"].tolist(),
            tickfont=dict(color=TEXT, size=11), gridcolor=BORDER,
        ),
        margin=dict(l=10, r=60, t=30, b=40),
    )
    st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> <strong>Python</strong> y "
        "<strong>TypeScript</strong> son los lenguajes con mayor deseo activo. "
        "<strong>PHP</strong> y <strong>Java</strong> muestran brechas negativas: "
        "más devs los usan de los que querrían seguir usándolos."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: LanguageHaveWorkedWith, LanguageWantToWorkWith"
    )
