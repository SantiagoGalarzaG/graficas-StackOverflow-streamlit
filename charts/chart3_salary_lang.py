"""Gráfica 3 — Salario por lenguaje.
Replica el D3: caja coloreada por mediana (gradiente azul), bigotes custom,
etiqueta de mediana encima, top 18 lenguajes."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, ACCENT, BG,
)


def _salary_color(p50, p50_min, p50_max):
    """Gradiente lineal #30363d → #58a6ff según la mediana (igual que D3 colorScale)."""
    t = (p50 - p50_min) / max(p50_max - p50_min, 1)
    # interpolate entre #30363d y #58a6ff
    r = int(0x30 + t * (0x58 - 0x30))
    g = int(0x36 + t * (0xa6 - 0x36))
    b = int(0x3d + t * (0xff - 0x3d))
    return f"rgba({r},{g},{b},0.75)"


def render(data):
    meta("Gráfica 03 — Compensación")
    title("¿Qué lenguajes pagan mejor?")
    subtitle(
        "El salario de un desarrollador varía enormemente según el lenguaje "
        "que domina. Esta gráfica compara la <em>distribución completa de "
        "salarios</em>: mediana, rango intercuartílico y percentiles extremos."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> Los salarios anuales en USD "
        "de desarrolladores que usan principalmente cada lenguaje. Se muestra "
        "la mediana (línea blanca), el IQR P25–P75 (caja coloreada) y los "
        "bigotes P10–P90.<br><br>"
        "<strong>Por qué importa:</strong> Los lenguajes más lucrativos no "
        "siempre son los más populares. Rust, Go y Scala tienen medianas altas "
        "pero bases de usuarios más pequeñas."
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        n_langs = st.slider("Número de lenguajes", min_value=5, max_value=18, value=15, step=1, key="chart3_n")
    with col2:
        sort_order = st.radio("Ordenar por mediana", ["Mayor a menor", "Menor a mayor"], horizontal=True, key="chart3_sort")

    ascending = sort_order == "Menor a mayor"
    df = pd.DataFrame(data["data"]).sort_values("p50", ascending=ascending).head(n_langs)
    df = df.sort_values("p50", ascending=not ascending)

    p50_min = df["p50"].min()
    p50_max = df["p50"].max()
    fmtK    = lambda v: f"${v/1000:.0f}k"

    fig = go.Figure()

    for _, row in df.iterrows():
        col  = _salary_color(row["p50"], p50_min, p50_max)
        lang = row["language"]
        y_pos = lang

        # Bigote P10–P90
        fig.add_trace(go.Scatter(
            x=[row["p10"], row["p90"]], y=[y_pos, y_pos],
            mode="lines",
            line=dict(color=MUTED, width=1.5),
            showlegend=False,
            hoverinfo="skip",
        ))
        # Tapas del bigote
        for xv in [row["p10"], row["p90"]]:
            fig.add_trace(go.Scatter(
                x=[xv, xv], y=[y_pos, y_pos],
                mode="markers",
                marker=dict(symbol="line-ns", size=10, color=MUTED,
                            line=dict(color=MUTED, width=1.5)),
                showlegend=False, hoverinfo="skip",
            ))
        # Caja IQR coloreada
        fig.add_trace(go.Bar(
            x=[row["p75"] - row["p25"]],
            y=[y_pos],
            base=row["p25"],
            orientation="h",
            marker_color=col,
            marker_line_width=0,
            width=0.6,
            showlegend=False,
            hovertemplate=(
                f"<b>{lang}</b><br>"
                f"P10: {fmtK(row['p10'])}<br>"
                f"P25: {fmtK(row['p25'])}<br>"
                f"Mediana: {fmtK(row['p50'])}<br>"
                f"P75: {fmtK(row['p75'])}<br>"
                f"P90: {fmtK(row['p90'])}<br>"
                f"n: {row['n']:,}<extra></extra>"
            ),
        ))
        # Línea de mediana (blanca, igual que D3 box-median)
        fig.add_trace(go.Scatter(
            x=[row["p50"], row["p50"]],
            y=[y_pos, y_pos],
            mode="lines+markers",
            line=dict(color="#fff", width=2),
            marker=dict(symbol="line-ns", size=18, color="#fff",
                        line=dict(color="#fff", width=2)),
            showlegend=False, hoverinfo="skip",
        ))
        # Etiqueta de mediana encima de la caja
        fig.add_annotation(
            x=row["p50"], y=y_pos,
            text=fmtK(row["p50"]),
            showarrow=False,
            font=dict(color=TEXT, size=10, family="system-ui"),
            yshift=14,
            xanchor="center",
        )

    apply_layout(
        fig,
        height=max(400, len(df) * 44 + 80),
        showlegend=False,
        barmode="overlay",
        xaxis=dict(
            tickprefix="$", tickformat=",",
            range=[0, df["p90"].max() * 1.05],
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="Salario anual (USD)", font=dict(color=MUTED)),
        ),
        yaxis=dict(
            tickfont=dict(color=TEXT, size=10.5),
            gridcolor=BORDER,
            categoryorder="array",
            categoryarray=df["language"].tolist(),
        ),
        margin=dict(l=10, r=20, t=30, b=50),
    )
    st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> <strong>Rust, Go y Scala</strong> "
        "lideran en salarios medianos globales. <strong>PHP, VBA y Bash</strong> "
        "están en la parte baja. El color de cada caja refleja la mediana: "
        "azul intenso = salario alto."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: ConvertedCompYearly, LanguageHaveWorkedWith"
    )
