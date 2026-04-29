"""Gráfica 7 — Popularidad vs Satisfacción por IDE (scatter cuadrantes)."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, SURF2, ACCENT, ACCENT3,
    ROLE_COLORS,
)


def render(data):
    meta("Gráfica 07 — Entornos de Desarrollo")
    title("Popularidad vs. Satisfacción: el mapa de los IDEs")
    subtitle(
        "No todos los IDEs populares hacen felices a sus usuarios. Esta gráfica "
        "cruza <em>adopción</em> (% de devs que lo usan) con "
        "<em>satisfacción laboral media</em>, revelando qué herramientas se "
        "usan por elección vs. por obligación."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> Cada burbuja es un IDE. "
        "El eje X es popularidad, el eje Y es satisfacción media (1–10) y el "
        "tamaño refleja el número de encuestados. El color indica el rol "
        "que más lo usa.<br><br>"
        "<strong>Cuadrantes:</strong> <em>Herramienta estrella</em> "
        "(popular + satisfecho), <em>Nicho satisfecho</em>, "
        "<em>Popular pero insatisfecho</em>, <em>Marginal</em>."
    )

    df = pd.DataFrame(data["data"])
    x_mid = df["usage_pct"].max() * 0.35
    y_mid = df["mean_sat"].mean()
    x_range = [0, df["usage_pct"].max() * 1.12]
    y_range = [df["mean_sat"].min() - 0.3, df["mean_sat"].max() + 0.2]

    fig = go.Figure()

    # Cuadrante labels
    for qx, qy, qlabel, qcol, anchor in [
        (0,      y_range[0] + 0.05, "Marginal",               "#d29922", "left"),
        (x_mid,  y_range[0] + 0.05, "Popular, insatisfecho",  "#f85149", "left"),
        (0,      y_range[1] - 0.1,  "Nicho satisfecho",       ACCENT3,   "left"),
        (x_mid,  y_range[1] - 0.1,  "Herramienta estrella",   ACCENT,    "left"),
    ]:
        fig.add_annotation(
            x=qx, y=qy, text=qlabel, showarrow=False,
            font=dict(color=qcol, size=10.5), xanchor=anchor, opacity=0.7,
        )

    # Bubbles by role
    for role in df["dominant_role"].unique():
        sub = df[df["dominant_role"] == role]
        col = ROLE_COLORS.get(role, MUTED)
        sizes = (sub["n"] / 400).clip(lower=8, upper=40)
        labels = sub.apply(
            lambda r: r["tool"][:12] + "…" if len(r["tool"]) > 12 else r["tool"]
            if (r["usage_pct"] > df["usage_pct"].max() * 0.22 or r["mean_sat"] > y_mid + 0.6)
            else "", axis=1,
        )
        fig.add_trace(go.Scatter(
            x=sub["usage_pct"], y=sub["mean_sat"],
            mode="markers+text", name=role,
            marker=dict(size=sizes, color=col, opacity=0.8,
                        line=dict(color=col, width=2)),
            text=labels, textposition="top center",
            textfont=dict(color=TEXT, size=9.5),
            hovertemplate=(
                "<b>" + sub["tool"].values[0] + "</b><br>"
                "Popularidad: %{x:.1f}%<br>"
                "Satisfacción: %{y:.2f}/10<br>"
                f"Rol dominante: {role}<extra></extra>"
            ),
        ))

    # Threshold lines
    fig.add_vline(x=x_mid, line_dash="dash", line_color=BORDER, line_width=1)
    fig.add_hline(y=y_mid, line_dash="dash", line_color=BORDER, line_width=1)

    apply_layout(
        fig,
        height=520,
        xaxis=dict(
            ticksuffix="%", gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="% de desarrolladores que usan este entorno",
                       font=dict(color=MUTED)),
            range=x_range,
        ),
        yaxis=dict(
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="Satisfacción laboral media (1–10)",
                       font=dict(color=MUTED)),
            range=y_range,
        ),
        margin=dict(l=10, r=10, t=30, b=50),
        legend=dict(title=dict(text="Rol dominante", font=dict(color=MUTED, size=11)),
                    bgcolor=SURF2, bordercolor=BORDER),
    )
    st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> <strong>VS Code</strong> es la "
        "herramienta estrella indiscutible: altísima popularidad y satisfacción "
        "por encima de la media. Algunos IDEs corporativos ocupan el cuadrante "
        "«popular pero insatisfecho», sugiriendo adopción forzada."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: DevEnvsHaveWorkedWith, JobSat, DevType"
    )
