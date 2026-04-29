"""Gráfica 10 — Segmentación de desarrolladores (bubble chart).
Replica D3: X=años_promedio_programando, Y=salario_mediano, tamaño=count,
color=rol, anillo exterior = % uso diario de IA, etiqueta dentro de burbujas grandes."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, SURF2,
    ROLE_COLORS, EXP_ES,
)


def _sqrt_scale(val, val_max, r_min=6, r_max=32):
    """Escala raíz cuadrada equivalente a d3.scaleSqrt."""
    t = val / max(val_max, 1)
    return r_min + np.sqrt(t) * (r_max - r_min)


def render(data):
    meta("Gráfica 10 — Perfiles de Desarrollador")
    title("Segmentación de desarrolladores: experiencia, salario y IA")
    subtitle(
        "¿Qué perfil de desarrollador maximiza el salario? ¿Qué rol usa más "
        "IA diariamente? Esta gráfica posiciona cada segmento en el espacio "
        "<em>años de experiencia × salario mediano</em>."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> Cada burbuja es una "
        "combinación rol × nivel de experiencia. "
        "El eje X son los <em>años promedio programando</em>, el eje Y el "
        "<em>salario mediano anual</em>, el tamaño refleja el número de "
        "encuestados y el color el rol. El anillo exterior indica el "
        "<em>% que usa IA diariamente</em>: más visible = más uso.<br><br>"
        "<strong>Por qué importa:</strong> Permite ver qué combinación de "
        "rol y experiencia lleva a salarios más altos y mayor adopción de IA."
    )

    df = pd.DataFrame(data["data"])
    df = df[(df["median_salary"] > 0) & (df["mean_years"] > 0)]
    df["exp_es"] = df["experience"].map(EXP_ES).fillna(df["experience"])

    count_max = df["count"].max()
    fmtK = lambda v: f"${v/1000:.0f}k"

    fig = go.Figure()

    for role in data["roles"]:
        sub = df[df["role"] == role]
        if sub.empty:
            continue
        col = ROLE_COLORS.get(role, MUTED)

        for _, row in sub.iterrows():
            rad       = _sqrt_scale(row["count"], count_max)
            ai_opacity = row.get("ai_daily_pct", 0) / 100 * 0.6

            # Anillo IA
            fig.add_trace(go.Scatter(
                x=[row["mean_years"]], y=[row["median_salary"]],
                mode="markers",
                marker=dict(
                    size=(rad + 5) * 2,
                    color="rgba(0,0,0,0)",
                    line=dict(color=col, width=4),
                    opacity=ai_opacity,
                ),
                showlegend=False, hoverinfo="skip",
            ))
            # Burbuja principal
            label = role.split("/")[0][:8] if rad >= 14 else ""
            fig.add_trace(go.Scatter(
                x=[row["mean_years"]],
                y=[row["median_salary"]],
                mode="markers" + ("+text" if label else ""),
                name=role,
                showlegend=False,
                marker=dict(
                    size=rad * 2,
                    color=col,
                    opacity=0.75,
                    line=dict(color="#0d1117", width=1.5),
                ),
                text=[label] if label else None,
                textposition="middle center",
                textfont=dict(color="#fff", size=9, family="system-ui"),
                hovertemplate=(
                    f"<b>{role} · {row['exp_es']}</b><br>"
                    f"Salario mediano: {fmtK(row['median_salary'])}<br>"
                    f"Años promedio programando: {row['mean_years']}<br>"
                    f"Satisfacción media: {row['mean_sat']:.1f}/10<br>"
                    f"Usan IA diariamente: {row.get('ai_daily_pct', 0):.0f}%<br>"
                    f"Tamaño del grupo: {row['count']:,}"
                    "<extra></extra>"
                ),
            ))

    # Leyenda de roles (manual)
    for role in data["roles"]:
        col = ROLE_COLORS.get(role, MUTED)
        fig.add_trace(go.Scatter(
            x=[None], y=[None], mode="markers",
            name=role,
            marker=dict(size=10, color=col, opacity=0.75),
            showlegend=True,
        ))

    apply_layout(
        fig,
        height=500,
        xaxis=dict(
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="Años promedio programando", font=dict(color=MUTED)),
            ticksuffix=" yrs",
        ),
        yaxis=dict(
            tickprefix="$", tickformat=",",
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="Salario anual mediano (USD)", font=dict(color=MUTED)),
        ),
        legend=dict(
            title=dict(text="Rol", font=dict(color=MUTED, size=11)),
            bgcolor=SURF2, bordercolor=BORDER,
            font=dict(color=MUTED, size=10.5),
        ),
        margin=dict(l=10, r=10, t=30, b=50),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(
        f'<div style="font-size:11px;color:{MUTED};margin-top:-6px">'
        "Anillo exterior = % uso diario de IA (más visible = mayor adopción)</div>",
        unsafe_allow_html=True,
    )

    insight(
        "<strong>Hallazgo clave:</strong> Los <strong>Arquitectos</strong> y "
        "<strong>Data Engineers Expert</strong> ocupan la esquina superior "
        "derecha (más años + mayor salario). Los roles con anillos más "
        "visibles (mayor uso diario de IA) son Data/ML y Full-stack, "
        "mientras que Desktop/Enterprise muestra menor adopción."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: DevType, YearsCode, ConvertedCompYearly, AISelect, JobSat"
    )
