"""Gráfica 6 — Salario por región con brecha LATAM destacada."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from .theme import (
    apply_layout, meta, title, subtitle, context, insight, source,
    BORDER, MUTED, TEXT, ACCENT2,
    REGION_COLORS,
)


def render(data):
    latam_pct = round((1 - data["latam_median"] / data["eu_median"]) * 100)
    us_pct    = round((1 - data["latam_median"] / data["nafta_median"]) * 100)

    meta("Gráfica 06 — Brecha Salarial Global")
    title("Salario por región: la brecha con América Latina")
    subtitle(
        "Las diferencias salariales entre regiones son abismales. Un "
        "desarrollador en <em>América Latina</em> gana en mediana "
        f"<em>{us_pct}% menos</em> que uno en EE.UU. y <em>{latam_pct}% "
        "menos</em> que uno en Europa Occidental, con las mismas habilidades."
    )
    context(
        "<strong>¿Qué mide esta gráfica?</strong> La distribución salarial "
        "anual (USD) agrupada por región. La barra central es la "
        "<em>mediana</em>, la banda oscura el <em>IQR (P25–P75)</em> y la "
        "banda tenue el <em>rango P10–P90</em>. Los puntos son medianas de "
        "países individuales dentro de cada región.<br><br>"
        "<strong>Por qué importa:</strong> Esta brecha no refleja diferencias "
        "de talento, sino de <em>poder adquisitivo local, tipo de cambio y "
        "demanda de mercado</em>."
    )

    fmtK = lambda v: f"${v/1000:.0f}k"
    all_region_names = [r["region"] for r in data["regions"]]
    selected_regions = st.multiselect(
        "Regiones a mostrar",
        options=all_region_names,
        default=all_region_names,
        key="chart6_regions",
    )
    if not selected_regions:
        selected_regions = all_region_names

    regions = sorted(
        [r for r in data["regions"] if r["region"] in selected_regions],
        key=lambda x: x["p50"],
    )
    df = pd.DataFrame([
        {k: r[k] for k in ("region","n","p10","p25","p50","p75","p90","is_latam")}
        for r in regions
    ])

    fig = go.Figure()
    for _, row in df.iterrows():
        col      = REGION_COLORS.get(row["region"], MUTED)
        is_latam = bool(row.get("is_latam", False))
        opacity  = 1.0 if is_latam else 0.75

        # P10–P90 band
        fig.add_trace(go.Bar(
            x=[row["p90"] - row["p10"]], y=[row["region"]], base=[row["p10"]],
            orientation="h", marker_color=col, marker_opacity=0.15,
            showlegend=False, hoverinfo="skip",
        ))
        # IQR P25–P75
        fig.add_trace(go.Bar(
            x=[row["p75"] - row["p25"]], y=[row["region"]], base=[row["p25"]],
            orientation="h", marker_color=col,
            marker_opacity=0.5 if is_latam else 0.35,
            showlegend=False, hoverinfo="skip",
        ))
        # Median bar
        fig.add_trace(go.Bar(
            x=[row["p50"]], y=[row["region"]], base=[0],
            orientation="h", marker_color=col, marker_opacity=opacity,
            name=row["region"], showlegend=False,
            hovertemplate=(
                f"<b>{row['region']}</b><br>"
                f"Mediana: {fmtK(row['p50'])}<br>"
                f"P25–P75: {fmtK(row['p25'])} – {fmtK(row['p75'])}<br>"
                f"P10–P90: {fmtK(row['p10'])} – {fmtK(row['p90'])}<br>"
                f"n: {row['n']:,}<extra></extra>"
            ),
        ))

    fig.add_vline(
        x=data["global_median"],
        line_dash="dash", line_color=MUTED, line_width=1,
        annotation_text=f"Global: {fmtK(data['global_median'])}",
        annotation_font=dict(color=MUTED, size=10),
        annotation_position="top right",
    )

    apply_layout(
        fig,
        barmode="overlay",
        height=480,
        xaxis=dict(
            tickprefix="$", tickformat=",",
            gridcolor=BORDER, tickfont=dict(color=MUTED),
            title=dict(
                text="Salario anual (USD) — barra = mediana, bandas = IQR y P10–P90",
                font=dict(color=MUTED),
            ),
        ),
        yaxis=dict(
            categoryorder="array",
            categoryarray=df["region"].tolist(),
            tickfont=dict(color=TEXT, size=11), gridcolor=BORDER,
        ),
        margin=dict(l=10, r=20, t=50, b=40),
        showlegend=False,
    )

    st.markdown(
        f'<p style="color:{ACCENT2};font-size:12px;font-weight:700;margin:0 0 4px">'
        f'Brecha LATAM vs Europa Occ.: {latam_pct}% menos | '
        f'vs EE.UU.: {us_pct}% menos</p>',
        unsafe_allow_html=True,
    )
    st.plotly_chart(fig, use_container_width=True)

    insight(
        "<strong>Hallazgo clave:</strong> América Latina tiene una mediana de "
        f"<strong>${data['latam_median']:,}/año</strong> frente a "
        f"<strong>${data['nafta_median']:,}/año</strong> de América del Norte: "
        f"una brecha de <strong>~{data['nafta_median']//data['latam_median']}×</strong>. "
        "El trabajo remoto está cerrando parcialmente esta brecha para devs "
        "con inglés y habilidades cloud."
    )
    source(
        "Fuente: Stack Overflow Developer Survey 2025 · n=47,267 · "
        "Columnas: ConvertedCompYearly, Country"
    )
