"""Gráfica 5 — Heatmap de frameworks e IDEs por rol."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, SURFACE, ACCENT, BG,
)


def render(data):
    meta("Gráfica 05 — Ecosistema de Herramientas")
    title("¿Qué frameworks e IDEs usa cada rol?")
    subtitle(
        "Cada rol de desarrollador tiene su propio ecosistema de herramientas. "
        "Esta gráfica muestra la <em>penetración de frameworks e IDEs</em> "
        "dentro de cada tipo de rol, revelando el stack tecnológico dominante."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> El porcentaje de uso de cada "
        "herramienta dentro de cada rol. A más intenso el color, mayor adopción. "
        "Roles con muchas herramientas populares tienen un ecosistema más "
        "diverso.<br><br>"
        "<strong>Por qué importa:</strong> Entender qué herramientas "
        "caracterizan cada especialidad ayuda en decisiones de contratación, "
        "formación y arquitectura."
    )

    tab1, tab2 = st.tabs(["Frameworks", "IDEs"])

    for tab, key, top_key in [
        (tab1, "frameworks", "top_frameworks"),
        (tab2, "ides",       "top_ides"),
    ]:
        with tab:
            df_raw   = pd.DataFrame(data[key])
            top_tools = data[top_key][:15]
            roles     = data["roles"]

            df_filt = df_raw[df_raw["tool"].isin(top_tools)]
            pivot = (
                df_filt.pivot_table(
                    index="role", columns="tool", values="pct", fill_value=0
                )
                .reindex(index=roles, fill_value=0)
                .reindex(columns=top_tools, fill_value=0)
            )

            fig = go.Figure(go.Heatmap(
                z=pivot.values,
                x=top_tools,
                y=roles,
                colorscale=[
                    [0,   BG],
                    [0.3, "#1c3a5e"],
                    [0.6, "#1d5fa8"],
                    [1.0, ACCENT],
                ],
                hoverongaps=False,
                hovertemplate="<b>%{y}</b><br>%{x}: %{z:.1f}%<extra></extra>",
                colorbar=dict(
                    ticksuffix="%",
                    outlinecolor=BORDER,
                    tickfont=dict(color=MUTED, size=10),
                    bgcolor=SURFACE,
                ),
            ))
            apply_layout(
                fig,
                height=380,
                xaxis=dict(tickangle=-35, tickfont=dict(color=MUTED, size=10),
                           gridcolor=BORDER),
                yaxis=dict(tickfont=dict(color=TEXT, size=10.5), gridcolor=BORDER),
                margin=dict(l=10, r=10, t=20, b=80),
            )
            st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> <strong>VS Code</strong> domina como "
        "IDE transversal a casi todos los roles. En frameworks, React lidera en "
        "Front-end, Node.js en Full-stack y .NET en Desktop/Enterprise."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: WebframeHaveWorkedWith, DevEnvsHaveWorkedWith, DevType"
    )
