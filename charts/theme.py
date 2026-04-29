"""Constantes de tema y helper de layout Plotly compartidos por todos los módulos."""

import streamlit as st

# ── Colores ────────────────────────────────────────────────────────────────────
BG      = "#0d1117"
SURFACE = "#161b22"
SURF2   = "#1c2128"
BORDER  = "#30363d"
ACCENT  = "#58a6ff"
ACCENT2 = "#f78166"
ACCENT3 = "#3fb950"
ACCENT4 = "#d2a8ff"
TEXT    = "#e6edf3"
MUTED   = "#8b949e"

ROLE_COLORS = {
    "Full-stack":         ACCENT,
    "Back-end":           ACCENT3,
    "Front-end":          ACCENT2,
    "Mobile":             ACCENT4,
    "Data/ML":            "#ffa657",
    "DevOps":             "#79c0ff",
    "Architect":          "#56d364",
    "Data Engineer":      "#ffb3c1",
    "Student":            MUTED,
    "Desktop/Enterprise": "#e3b341",
}

REGION_COLORS = {
    "América del Norte":        ACCENT,
    "Europa Occidental":        ACCENT3,
    "Asia Oriental y Pacífico": ACCENT4,
    "Medio Oriente":            "#ffa657",
    "Europa del Este":          "#79c0ff",
    "Asia del Sur":             "#56d364",
    "América Latina":           ACCENT2,
    "África Subsahariana":      "#ff7b72",
}

TRUST_COLORS = {
    "Highly trust":      "#3fb950",
    "Somewhat trust":    "#79c0ff",
    "Neither":           "#8b949e",
    "Somewhat distrust": "#ffa657",
    "Highly distrust":   "#f85149",
}

SENT_COLORS = {
    "Very favorable":   "#3fb950",
    "Favorable":        "#79c0ff",
    "Indifferent":      "#8b949e",
    "Unfavorable":      "#ffa657",
    "Very unfavorable": "#f85149",
}

EXP_ES = {
    "Junior (0-4 yrs)":   "Junior  (0–4 años)",
    "Mid (5-9 yrs)":      "Mid  (5–9 años)",
    "Senior (10-19 yrs)": "Senior  (10–19 años)",
    "Expert (20+ yrs)":   "Expert  (20+ años)",
}

AI_ES = {
    "No – won't use":     "No – no usará",
    "No – haven't tried": "No – no ha probado",
    "Yes – rarely":       "Sí – raramente",
    "Yes – sometimes":    "Sí – a veces",
    "Yes – often":        "Sí – frecuentemente",
}

ED_ES = {
    "Primary school":     "Escuela primaria",
    "Secondary school":   "Educación secundaria",
    "Some college":       "Universidad (sin título)",
    "Associate degree":   "Grado asociado",
    "Bachelor's degree":  "Licenciatura",
    "Master's degree":    "Maestría",
    "Professional degree":"Título profesional",
    "Doctoral degree":    "Doctorado",
}

# ── Base layout Plotly ─────────────────────────────────────────────────────────
BASE_LAYOUT = dict(
    paper_bgcolor = SURFACE,
    plot_bgcolor  = BG,
    font          = dict(family="system-ui, -apple-system, sans-serif", color=TEXT, size=12),
    margin        = dict(l=20, r=20, t=50, b=20),
    colorway      = [ACCENT, ACCENT2, ACCENT3, ACCENT4, "#ffa657", "#79c0ff", "#56d364"],
    legend        = dict(bgcolor=SURF2, bordercolor=BORDER, borderwidth=1,
                         font=dict(color=MUTED, size=11)),
    xaxis         = dict(gridcolor=BORDER, linecolor=BORDER,
                         tickfont=dict(color=MUTED),
                         title_font=dict(color=MUTED)),
    yaxis         = dict(gridcolor=BORDER, linecolor=BORDER,
                         tickfont=dict(color=MUTED),
                         title_font=dict(color=MUTED)),
)


def apply_layout(fig, **kwargs):
    layout = {**BASE_LAYOUT, **kwargs}
    fig.update_layout(**layout)
    return fig


# ── Helpers HTML ───────────────────────────────────────────────────────────────
def meta(text):
    st.markdown(f'<div class="dash-meta">{text}</div>', unsafe_allow_html=True)

def title(text):
    st.markdown(f'<div class="dash-title">{text}</div>', unsafe_allow_html=True)

def subtitle(html):
    st.markdown(f'<div class="dash-sub">{html}</div>', unsafe_allow_html=True)

def context(html):
    st.markdown(f'<div class="ctx-block">{html}</div>', unsafe_allow_html=True)

def insight(html):
    st.markdown(f'<div class="insight">{html}</div>', unsafe_allow_html=True)

def source(text):
    st.markdown(f'<div class="src">{text}</div>', unsafe_allow_html=True)
