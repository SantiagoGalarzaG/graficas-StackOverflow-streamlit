"""Gráfica 8 — Educación y salario.
Replica el D3: box plots VERTICALES, colores por nivel educativo (tableau10),
línea de tendencia de medianas, etiquetas rotadas."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, ACCENT2, BG,
)

# d3.schemeTableau10 — mismos colores que D3
TABLEAU10 = [
    "#4e79a7","#f28e2b","#e15759","#76b7b2","#59a14f",
    "#edc948","#b07aa1","#ff9da7","#9c755f","#bab0ac",
]

ED_ES = {
    "Primary school":      "Escuela primaria",
    "Secondary school":    "Educación secundaria",
    "Some college":        "Universidad (sin título)",
    "Associate degree":    "Grado asociado",
    "Bachelor's degree":   "Licenciatura",
    "Master's degree":     "Maestría",
    "Professional degree": "Título profesional",
    "Doctoral degree":     "Doctorado",
}


def render(data):
    meta("Gráfica 08 — Educación")
    title("¿Vale la pena el título universitario para un dev?")
    subtitle(
        "El nivel educativo tiene un impacto significativo pero no lineal en "
        "el salario. Un máster no garantiza más dinero que un bachillerato "
        "con experiencia, y los <em>bootcamp/autodidactas</em> superan en "
        "mediana a muchos graduados universitarios."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> La distribución salarial "
        "anual (USD) para desarrolladores según su nivel educativo. "
        "Se muestra la mediana (línea blanca), el IQR P25–P75 (caja coloreada) "
        "y los bigotes P10–P90. La línea punteada conecta las medianas.<br><br>"
        "<strong>Por qué importa:</strong> En un sector donde la habilidad "
        "práctica pesa más que las credenciales, comparar niveles educativos "
        "ayuda a entender el ROI real de diferentes trayectorias."
    )

    df = pd.DataFrame(data["data"])
    df["edu_es"] = df["education"].map(ED_ES).fillna(df["education"])
    # Conservar orden del dataset (ya viene ordenado por nivel)
    order_es = [ED_ES.get(e, e) for e in data["order"] if e in df["education"].values]
    df = df.dropna(subset=["p50"])
    df["_order"] = df["education"].map({e: i for i, e in enumerate(data["order"])})
    df = df.sort_values("_order")

    fmtK = lambda v: f"${v/1000:.0f}k"

    fig = go.Figure()

    for i, (_, row) in enumerate(df.iterrows()):
        col  = TABLEAU10[i % len(TABLEAU10)]
        edu  = row["edu_es"]
        x_pos = edu

        # Bigote P10–P90
        fig.add_trace(go.Scatter(
            x=[x_pos, x_pos], y=[row["p10"], row["p90"]],
            mode="lines",
            line=dict(color=MUTED, width=1.5),
            showlegend=False, hoverinfo="skip",
        ))
        # Tapas del bigote
        for yv in [row["p10"], row["p90"]]:
            fig.add_trace(go.Scatter(
                x=[x_pos], y=[yv],
                mode="markers",
                marker=dict(symbol="line-ew", size=12, color=MUTED,
                            line=dict(color=MUTED, width=1.5)),
                showlegend=False, hoverinfo="skip",
            ))
        # Caja IQR
        fig.add_trace(go.Bar(
            x=[x_pos], y=[row["p75"] - row["p25"]],
            base=row["p25"],
            marker_color=col,
            marker_opacity=0.75,
            marker_line_width=0,
            width=0.55,
            showlegend=False,
            hovertemplate=(
                f"<b>{edu}</b><br>"
                f"P10: {fmtK(row['p10'])}<br>"
                f"P25: {fmtK(row['p25'])}<br>"
                f"Mediana: {fmtK(row['p50'])}<br>"
                f"P75: {fmtK(row['p75'])}<br>"
                f"P90: {fmtK(row['p90'])}<br>"
                f"n: {row['n']:,}<extra></extra>"
            ),
        ))
        # Línea de mediana
        fig.add_trace(go.Scatter(
            x=[x_pos], y=[row["p50"]],
            mode="markers",
            marker=dict(symbol="line-ew", size=22, color="#fff",
                        line=dict(color="#fff", width=2.5)),
            showlegend=False, hoverinfo="skip",
        ))
        # Etiqueta mediana encima de la caja
        fig.add_annotation(
            x=x_pos, y=row["p75"],
            text=fmtK(row["p50"]),
            showarrow=False,
            font=dict(color=TEXT, size=10, family="system-ui"),
            yshift=14, xanchor="center",
        )

    # Línea de tendencia de medianas (igual que D3: stroke-dasharray)
    fig.add_trace(go.Scatter(
        x=df["edu_es"].tolist(),
        y=df["p50"].tolist(),
        mode="lines",
        line=dict(color=ACCENT2, width=1.5, dash="dot"),
        opacity=0.6,
        showlegend=False, hoverinfo="skip",
        name="Tendencia mediana",
    ))

    apply_layout(
        fig,
        height=500,
        showlegend=False,
        barmode="overlay",
        xaxis=dict(
            tickfont=dict(color=TEXT, size=10),
            gridcolor=BORDER,
            tickangle=-30,
            categoryorder="array",
            categoryarray=df["edu_es"].tolist(),
        ),
        yaxis=dict(
            tickprefix="$", tickformat=",",
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="Salario anual (USD)", font=dict(color=MUTED)),
        ),
        margin=dict(l=10, r=20, t=30, b=100),
    )
    st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> El <strong>doctorado</strong> tiene "
        "la mediana más alta, pero su IQR es amplio. Los "
        "<strong>autodidactas/bootcamp</strong> superan en mediana a quienes "
        "estudiaron «algo de universidad» sin concluir. La línea punteada "
        "naranja muestra la tendencia general de medianas."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: ConvertedCompYearly, EdLevel"
    )
