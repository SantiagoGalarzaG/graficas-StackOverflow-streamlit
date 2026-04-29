"""Gráfica 9 — Tecnologías más amadas vs deseadas.
Replica D3: X=admired_pct, Y=wanted_pct, color=momentum (RdYlGn divergente),
tamaño proporcional a (admired+wanted), cuadrantes, línea diagonal, leyenda gradiente."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, ACCENT3, ACCENT2,
)

# Tecnologías notables con etiqueta (igual que D3)
NOTABLE = {
    "Python","JavaScript","TypeScript","Rust","Go","Kotlin",
    "SQL","React","Swift","Dart","C++","Java",
}

def _rdylgn(t: float) -> str:
    """Interpolación RdYlGn entre t=0 (rojo) y t=1 (verde), con amarillo en 0.5."""
    t = max(0.0, min(1.0, t))
    if t <= 0.5:
        u = t * 2
        r = int(0xf8 + u * (0xd2 - 0xf8))
        g = int(0x51 + u * (0x99 - 0x51))
        b = int(0x49 + u * (0x22 - 0x49))
    else:
        u = (t - 0.5) * 2
        r = int(0xd2 + u * (0x3f - 0xd2))
        g = int(0x99 + u * (0xb9 - 0x99))
        b = int(0x22 + u * (0x50 - 0x22))
    return f"rgb({r},{g},{b})"


def render(data):
    meta("Gráfica 09 — Tendencias Tecnológicas")
    title("Las tecnologías más amadas y más codiciadas del sector")
    subtitle(
        "Más allá del uso actual, los devs votan con sus preferencias. "
        "Esta gráfica muestra qué tecnologías son las más <em>admiradas</em> "
        "(valoradas por quienes las usan) y las más <em>deseadas</em> "
        "(quieren aprenderlas el próximo año)."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> "
        "Eje X = % de encuestados que admiran la tecnología. "
        "Eje Y = % que desean usarla el próximo año. "
        "El color refleja el <em>momentum</em> (verde = ganando impulso, "
        "rojo = perdiéndolo). El tamaño del círculo es proporcional al total "
        "de menciones.<br><br>"
        "<strong>Cuadrantes:</strong> Esquina superior derecha = "
        "<em>Establecidas y amadas</em>. Superior izquierda = "
        "<em>Estrellas en ascenso</em>. Inferior derecha = Nicho/Estable. "
        "Inferior izquierda = En declive."
    )

    items = [d for d in data["data"] if d.get("admired_pct", 0) > 0.5 or d.get("wanted_pct", 0) > 0.5]
    df = pd.DataFrame(items)

    x_max = df["admired_pct"].max() * 1.1
    y_max = df["wanted_pct"].max() * 1.1
    x_mid = x_max / 2
    y_mid = y_max / 2

    # Escala de tamaño sqrt (igual que D3 scaleSqrt range [4,20])
    total_max = (df["admired_pct"] + df["wanted_pct"]).max()
    def r_scale(total):
        t = total / max(total_max, 1)
        return 4 + np.sqrt(t) * 16

    # Normalizar momentum para la escala de color
    mom_min = df["momentum"].min() if "momentum" in df.columns else -1
    mom_max = df["momentum"].max() if "momentum" in df.columns else 1
    mom_range = max(mom_max - mom_min, 1e-6)

    fig = go.Figure()

    # Fondo de cuadrantes
    quad_fills = [
        (0,      0,      x_mid,       y_mid,       "#3fb950", "Estrellas en ascenso",     "left",  "top"),
        (x_mid,  0,      x_max-x_mid, y_mid,       "#58a6ff", "Establecidas y amadas",    "right", "top"),
        (0,      y_mid,  x_mid,       y_max-y_mid, "#f85149", "En declive",               "left",  "bottom"),
        (x_mid,  y_mid,  x_max-x_mid, y_max-y_mid, "#d29922", "Nicho / Estable",          "right", "bottom"),
    ]
    for qx0, qy0, qw, qh, qcol, qlabel, halign, valign in quad_fills:
        fig.add_shape(type="rect",
            x0=qx0, y0=qy0, x1=qx0+qw, y1=qy0+qh,
            fillcolor=qcol, opacity=0.04,
            line=dict(width=0),
        )
        ax = qx0 + 1 if halign == "left" else qx0 + qw - 1
        ay = qy0 + 1.5 if valign == "top" else qy0 + qh - 1.5
        fig.add_annotation(
            x=ax, y=ay, text=qlabel, showarrow=False,
            font=dict(color=qcol, size=11), opacity=0.6,
            xanchor=halign, yanchor="middle",
        )

    # Línea diagonal (admired = wanted)
    diag_end = min(x_max, y_max)
    fig.add_shape(type="line",
        x0=0, y0=0, x1=diag_end, y1=diag_end,
        line=dict(color=BORDER, dash="dot", width=1),
    )

    # Puntos
    for _, row in df.iterrows():
        mom   = row.get("momentum", 0)
        t     = (mom - mom_min) / mom_range
        col   = _rdylgn(t)
        total = row["admired_pct"] + row["wanted_pct"]
        size  = r_scale(total) * 2  # Plotly usa diámetro aprox

        is_notable = row["technology"] in NOTABLE
        fig.add_trace(go.Scatter(
            x=[row["admired_pct"]],
            y=[row["wanted_pct"]],
            mode="markers" + ("+text" if is_notable else ""),
            name=row["technology"],
            showlegend=False,
            marker=dict(
                size=size,
                color=col,
                opacity=0.85,
                line=dict(color="#0d1117", width=1.2),
            ),
            text=[row["technology"]] if is_notable else None,
            textposition="middle right",
            textfont=dict(color=TEXT, size=10),
            hovertemplate=(
                f"<b>{row['technology']}</b><br>"
                f"Admirada por: {row['admired_pct']:.1f}%<br>"
                f"Deseada por: {row['wanted_pct']:.1f}%<br>"
                f"Impulso: {mom:+.0f}"
                "<extra></extra>"
            ),
        ))

    apply_layout(
        fig,
        height=520,
        xaxis=dict(
            ticksuffix="%", gridcolor=BORDER, tickfont=dict(color=MUTED),
            range=[0, x_max],
            title=dict(text="% de encuestados que admiran esta tecnología",
                       font=dict(color=MUTED)),
        ),
        yaxis=dict(
            ticksuffix="%", gridcolor=BORDER, tickfont=dict(color=MUTED),
            range=[0, y_max],
            title=dict(text="% que desean usarla el próximo año",
                       font=dict(color=MUTED)),
        ),
        margin=dict(l=10, r=20, t=50, b=60),
    )

    # Leyenda de gradiente de color
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(
        '<div style="display:flex;align-items:center;gap:8px;margin-top:-8px;font-size:11px">'
        f'<span style="color:{MUTED}">Perdiendo impulso</span>'
        '<div style="flex:1;max-width:140px;height:8px;border-radius:3px;'
        'background:linear-gradient(to right,#f85149,#d29922,#3fb950)"></div>'
        f'<span style="color:{MUTED}">Ganando impulso</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    insight(
        "<strong>Hallazgo clave:</strong> <strong>Rust</strong> lidera en "
        "admiración por quinto año consecutivo. <strong>Python</strong> "
        "domina en deseo absoluto. <strong>TypeScript</strong> tiene momentum "
        "sostenido: alta admiración entre usuarios y alta demanda de quienes "
        "aún no lo usan."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: LanguageAdmired, LanguageWantToWorkWith"
    )
