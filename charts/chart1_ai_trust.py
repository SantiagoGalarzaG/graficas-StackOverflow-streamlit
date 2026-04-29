"""Gráfica 1 — Confianza en IA por nivel de experiencia (barras apiladas 100 %).
Replica exacta del D3: etiquetas en español, colores idénticos, leyenda derecha."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, SURF2, EXP_ES,
)

# Colores y etiquetas en español — igual que D3
TRUST_COLORS = {
    "Highly distrust":            "#f85149",
    "Somewhat distrust":          "#d29922",
    "Neither trust nor distrust": "#8b949e",
    "Somewhat trust":             "#3fb950",
    "Highly trust":               "#58a6ff",
}
TRUST_ES = {
    "Highly distrust":            "Desconfío completamente",
    "Somewhat distrust":          "Desconfío algo",
    "Neither trust nor distrust": "Neutral",
    "Somewhat trust":             "Confío algo",
    "Highly trust":               "Confío completamente",
}
SENT_COLORS = {
    "Very unfavorable": "#f85149",
    "Unfavorable":      "#d29922",
    "Indifferent":      "#8b949e",
    "Favorable":        "#3fb950",
    "Very favorable":   "#58a6ff",
}
SENT_ES = {
    "Very unfavorable": "Muy desfavorable",
    "Unfavorable":      "Desfavorable",
    "Indifferent":      "Indiferente",
    "Favorable":        "Favorable",
    "Very favorable":   "Muy favorable",
}


def render(data):
    meta("Gráfica 01 — Inteligencia Artificial")
    title("¿Cuánto confían los desarrolladores en la IA según su experiencia?")
    subtitle(
        "La confianza en las herramientas de IA varía según los "
        "<em>años de experiencia del desarrollador</em>. Quienes llevan más "
        "tiempo en la industria tienden a tener opiniones más definidas, "
        "mientras que los juniors muestran mayor apertura."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> El nivel de <em>confianza "
        "declarada</em> en herramientas de IA cruzado con el <em>nivel de "
        "experiencia</em>: Junior (0–4 años), Mid (5–9), Senior (10–19) y "
        "Expert (20+). Cada barra suma 100 % y muestra la proporción de cada "
        "nivel de confianza dentro del grupo.<br><br>"
        "<strong>Por qué importa:</strong> Si la adopción de IA es alta pero "
        "la confianza es baja, el sector enfrenta un <em>problema de "
        "credibilidad tecnológica</em>."
    )

    toggle = st.radio(
        "Mostrar:",
        ["Niveles de confianza", "Sentimiento general"],
        horizontal=True,
        key="c1_toggle",
    )

    use_trust = (toggle == "Niveles de confianza")

    if use_trust:
        matrix  = data["exp_trust_matrix"]
        order   = data["trust_order"]
        colors  = TRUST_COLORS
        cat_es  = TRUST_ES
        col_key = "ai_trust"
        leg_lbl = "Nivel de confianza"
    else:
        matrix  = data["exp_sent_matrix"]
        order   = data["sent_order"]
        colors  = SENT_COLORS
        cat_es  = SENT_ES
        col_key = "sentiment"
        leg_lbl = "Sentimiento hacia la IA"

    df = pd.DataFrame(matrix)
    df["exp_es"] = df["experience"].map(EXP_ES).fillna(df["experience"])
    exp_order_es = [EXP_ES.get(e, e) for e in data["exp_order"]]

    # Normalizar a 100 % por grupo (igual que D3)
    totals = df.groupby("exp_es")["pct"].transform("sum")
    df["pct_norm"] = df["pct"] / totals * 100

    fig = go.Figure()
    for cat in order:
        sub = df[df[col_key] == cat].copy()
        col = colors.get(cat, MUTED)
        label_es = cat_es.get(cat, cat)
        fig.add_trace(go.Bar(
            name=label_es,
            x=sub["pct_norm"].values,
            y=sub["exp_es"].values,
            orientation="h",
            marker_color=col,
            marker_opacity=0.9,
            text=[f"{v:.0f}%" if v >= 7 else "" for v in sub["pct_norm"].values],
            textposition="inside",
            textfont=dict(color="rgba(255,255,255,0.92)", size=10.5, family="system-ui"),
            hovertemplate=(
                "<b>%{y}</b><br>"
                + label_es
                + ": %{x:.1f}%<extra></extra>"
            ),
        ))

    apply_layout(
        fig,
        barmode="stack",
        height=groups_height(len(data["exp_order"])),
        xaxis=dict(
            ticksuffix="%", range=[0, 100],
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(text="% de desarrolladores en ese nivel de experiencia",
                       font=dict(color=MUTED)),
        ),
        yaxis=dict(
            categoryorder="array",
            categoryarray=[EXP_ES.get(e, e) for e in reversed(data["exp_order"])],
            tickfont=dict(color=TEXT, size=11.5), gridcolor=BORDER,
        ),
        legend=dict(
            title=dict(text=leg_lbl, font=dict(color=MUTED, size=11)),
            bgcolor=SURF2, bordercolor=BORDER, borderwidth=1,
            font=dict(color=MUTED, size=11),
            traceorder="normal",
        ),
        margin=dict(l=10, r=10, t=30, b=30),
    )
    st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> Los desarrolladores "
        "<strong>Senior y Expert</strong> muestran los niveles más altos de "
        "<em>desconfianza activa</em> en la IA. Los <strong>Junior</strong> "
        "son el grupo con mayor proporción de confianza positiva."
    )
    source("Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · Columnas: AIAcc, YearsCode")


def groups_height(n):
    return n * 64 + 85
