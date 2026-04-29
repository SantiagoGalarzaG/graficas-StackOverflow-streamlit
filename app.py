"""
Dashboard Stack Overflow Developer Survey 2025
app.py — punto de entrada: carga datos y enruta a módulos de gráficas.
"""

import os
import streamlit as st
from data_loader import build_all_data

from charts import (
    chart1_ai_trust,
    chart2_language_gap,
    chart3_salary_lang,
    chart4_experience_ai,
    chart5_roles_heatmap,
    chart6_geo_salary,
    chart7_satisfaction,
    chart8_education_salary,
    chart9_loved_wanted,
    chart10_clustering,
)
from charts.theme import (
    BG, SURFACE, SURF2, BORDER, ACCENT, ACCENT2, TEXT, MUTED,
)

# ── Configuración ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Stack Overflow Dev Survey 2025",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS global ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
  .stApp {{ background:{BG}; }}
  section[data-testid="stSidebar"] > div {{
    background:{SURFACE}; border-right:1px solid {BORDER};
  }}
  .block-container {{ padding-top:2rem; max-width:1100px; }}
  .dash-meta   {{ font-size:11px; text-transform:uppercase; letter-spacing:.08em;
                  color:{ACCENT}; font-weight:700; margin-bottom:4px; }}
  .dash-title  {{ font-size:24px; font-weight:700; color:{TEXT}; line-height:1.25;
                  margin-bottom:8px; }}
  .dash-sub    {{ font-size:14px; color:{MUTED}; max-width:780px; line-height:1.7;
                  margin-bottom:18px; }}
  .dash-sub em {{ color:{ACCENT2}; font-style:normal; font-weight:600; }}
  .ctx-block   {{ background:{SURF2}; border:1px solid {BORDER}; border-radius:8px;
                  padding:14px 18px; margin-bottom:16px; font-size:13px;
                  color:{MUTED}; line-height:1.75; }}
  .ctx-block strong {{ color:{TEXT}; }}
  .ctx-block em {{ color:{ACCENT2}; font-style:normal; font-weight:600; }}
  .insight     {{ margin-top:10px; padding:12px 16px; background:{SURF2};
                  border:1px solid {BORDER}; border-left:3px solid {ACCENT};
                  border-radius:8px; font-size:13px; color:{MUTED}; line-height:1.65; }}
  .insight strong {{ color:{TEXT}; }}
  .src         {{ font-size:11px; color:{MUTED}; opacity:.7; margin-top:6px; }}
  hr           {{ border-color:{BORDER} !important; }}
</style>
""", unsafe_allow_html=True)

# ── Carga de datos (una sola vez, en caché) ────────────────────────────────────
@st.cache_data
def load_all():
    return build_all_data()


all_data = load_all()

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style="padding:4px 0 16px">
      <div style="width:36px;height:36px;background:{ACCENT2};border-radius:6px;
           display:flex;align-items:center;justify-content:center;
           font-weight:800;font-size:13px;color:#fff;margin-bottom:10px">SO</div>
      <div style="font-size:13px;font-weight:700;color:{TEXT}">Stack Overflow</div>
      <div style="font-size:11px;color:{MUTED}">Developer Survey 2025</div>
    </div>
    """, unsafe_allow_html=True)

    nav = st.radio(
        "Ir a sección",
        options=[
            "01 — Confianza en IA por experiencia",
            "02 — Brecha: lenguajes usados vs deseados",
            "03 — Salario por lenguaje",
            "04 — Experiencia y adopción de IA",
            "05 — Frameworks e IDEs por rol",
            "06 — Salario por región: brecha LATAM",
            "07 — Popularidad vs Satisfacción por IDE",
            "08 — Educación y salario",
            "09 — Tecnologías más amadas y deseadas",
            "10 — Roles, experiencia y condiciones",
        ],
        label_visibility="collapsed",
    )

    st.markdown(f"""
    <div style="margin-top:auto;padding-top:16px;font-size:11px;color:{MUTED};
         border-top:1px solid {BORDER}">
      Fuente: Stack Overflow Developer Survey 2025<br>
      n = 47,267 desarrolladores profesionales
    </div>
    """, unsafe_allow_html=True)

# ── Cabecera ───────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="padding:24px 0 6px">
  <div class="dash-meta">Stack Overflow Developer Survey 2025</div>
  <h1 style="font-size:28px;font-weight:800;color:{TEXT};margin:0;line-height:1.2">
    El estado del desarrollo de software
  </h1>
  <p style="font-size:14px;color:{MUTED};margin-top:6px;line-height:1.6">
    Análisis de <strong style="color:{TEXT}">47,267 desarrolladores profesionales</strong>
    en todo el mundo · Salarios, herramientas, IA y tendencias del sector en 2025.
  </p>
</div>
""", unsafe_allow_html=True)
st.markdown(f'<hr style="border-color:{BORDER};margin:0 0 20px">', unsafe_allow_html=True)

# ── Enrutador: delega en cada módulo de gráfica ────────────────────────────────
ROUTES = {
    "01 — Confianza en IA por experiencia":      (chart1_ai_trust,       "chart1_ai_trust"),
    "02 — Brecha: lenguajes usados vs deseados": (chart2_language_gap,    "chart2_language_gap"),
    "03 — Salario por lenguaje":                 (chart3_salary_lang,     "chart3_salary_lang"),
    "04 — Experiencia y adopción de IA":         (chart4_experience_ai,   "chart4_experience_ai"),
    "05 — Frameworks e IDEs por rol":            (chart5_roles_heatmap,   "chart5_roles_heatmap"),
    "06 — Salario por región: brecha LATAM":     (chart6_geo_salary,      "chart6_regions"),
    "07 — Popularidad vs Satisfacción por IDE":  (chart7_satisfaction,    "chart7_satisfaction"),
    "08 — Educación y salario":                  (chart8_education_salary,"chart8_education_salary"),
    "09 — Tecnologías más amadas y deseadas":    (chart9_loved_wanted,    "chart9_loved_wanted"),
    "10 — Roles, experiencia y condiciones":     (chart10_clustering,     "chart10_clustering"),
}

module, data_key = ROUTES[nav]
module.render(all_data[data_key])
