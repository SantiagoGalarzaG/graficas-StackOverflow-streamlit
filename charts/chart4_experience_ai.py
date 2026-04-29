"""Gráfica 4 — Experiencia vs adopción de IA.
Replica el D3: barras VERTICALES apiladas, X=experiencia, Y=%, leyenda derecha."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, SURF2, ACCENT4,
)

# Colores y etiquetas en español — igual que D3
AI_COLORS = {
    "No — won't use":  "#f85149",
    "No — plan soon":  "#d29922",
    "Monthly/rarely":  "#8b949e",
    "Weekly":          "#3fb950",
    "Daily":           "#58a6ff",
}
# Fallback para las etiquetas del JSON real (pueden diferir del D3 original)
AI_COLORS_FALLBACK = {
    "No – won't use":     "#f85149",
    "No – haven't tried": "#d29922",
    "Yes – rarely":       "#8b949e",
    "Yes – sometimes":    "#3fb950",
    "Yes – often":        "#58a6ff",
}
EXP_ES = {
    "Junior (0-4 yrs)":   "Junior\n(0–4 años)",
    "Mid (5-9 yrs)":      "Mid\n(5–9 años)",
    "Senior (10-19 yrs)": "Senior\n(10–19 años)",
    "Expert (20+ yrs)":   "Expert\n(20+ años)",
}


def _color(cat):
    return AI_COLORS.get(cat) or AI_COLORS_FALLBACK.get(cat, MUTED)


def render(data):
    meta("Gráfica 04 — Adopción de IA")
    title("¿Cómo varía el uso de IA según la experiencia?")
    subtitle(
        "¿Los desarrolladores más experimentados adoptan más la IA o la "
        "rechazan? Esta gráfica muestra la <em>frecuencia de uso de "
        "herramientas IA</em> cruzada con el nivel de experiencia."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> El porcentaje de "
        "desarrolladores en cada nivel de experiencia que usa herramientas "
        "de IA con distintas frecuencias: diariamente, semanalmente, "
        "mensualmente, rara vez o nunca.<br><br>"
        "<strong>Por qué importa:</strong> Si los senior rechazan la IA y "
        "los junior la abrazan, esto tiene implicaciones directas para la "
        "formación de equipos y la transferencia de conocimiento."
    )

    df       = pd.DataFrame(data["data"])
    exp_ord  = data["exp_order"]
    ai_ord   = data["ai_order"]

    # Normalizar a 100 % por grupo de experiencia
    totals = df.groupby("experience")["pct"].transform("sum")
    df["pct_norm"] = df["pct"] / totals * 100

    # Etiquetas del eje X en español
    exp_labels = [EXP_ES.get(e, e).replace("\n", " ") for e in exp_ord]

    fig = go.Figure()
    for cat in ai_ord:
        sub = df[df["ai_usage"] == cat]
        col = _color(cat)

        # Reordenar según exp_ord
        sub = sub.set_index("experience").reindex(exp_ord).reset_index()

        fig.add_trace(go.Bar(
            name=cat,
            x=exp_labels,
            y=sub["pct_norm"].values,
            marker_color=col,
            marker_opacity=0.88,
            text=[f"{v:.0f}%" if v >= 8 else "" for v in sub["pct_norm"].fillna(0).values],
            textposition="inside",
            textfont=dict(color="rgba(255,255,255,0.9)", size=11, family="system-ui"),
            hovertemplate="<b>%{x}</b><br>" + cat + ": %{y:.1f}%<extra></extra>",
        ))

    apply_layout(
        fig,
        barmode="stack",
        height=420,
        xaxis=dict(
            tickfont=dict(color=TEXT, size=11.5),
            gridcolor=BORDER, tickangle=0,
        ),
        yaxis=dict(
            ticksuffix="%", range=[0, 100],
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="% dentro del grupo de experiencia",
                       font=dict(color=MUTED)),
        ),
        legend=dict(
            bgcolor=SURF2, bordercolor=BORDER, borderwidth=1,
            font=dict(color=MUTED, size=11),
            traceorder="normal",
        ),
        margin=dict(l=10, r=20, t=30, b=20),
    )
    st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> Los <strong>Junior</strong> son el "
        "grupo con mayor adopción de IA frecuente. Los <strong>Expert</strong> "
        "tienen las tasas más altas de rechazo activo («no usará»), lo que "
        "sugiere que la experiencia genera mayor escepticismo."
    )
    source("Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · Columnas: AISelect, YearsCode")
