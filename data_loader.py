"""
data_loader.py — Lee survey_clean.csv y produce los 10 diccionarios de datos
que esperan los módulos de gráficas del dashboard.

Uso:
    from data_loader import build_all_data
    all_data = build_all_data()
"""

import os
import pandas as pd
import numpy as np
from collections import Counter

# ── Ruta al CSV ────────────────────────────────────────────────────────────────
CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "data", "survey_clean.csv")

# ── Constantes de orden ────────────────────────────────────────────────────────
EXP_ORDER = [
    "Junior (0-4 yrs)", "Mid (5-9 yrs)", "Senior (10-19 yrs)", "Expert (20+ yrs)"
]
AI_ORDER = [
    "No — won't use", "No — plan soon",
    "Monthly/rarely", "Weekly", "Daily",
]
TRUST_ORDER = [
    "Highly distrust", "Somewhat distrust",
    "Neither trust nor distrust", "Somewhat trust", "Highly trust",
]
SENT_ORDER = [
    "Very unfavorable", "Unfavorable", "Indifferent", "Favorable", "Very favorable"
]
ED_ORDER = [
    "Primary school", "Secondary school", "Some college",
    "Associate degree", "Bachelor's degree", "Master's degree", "Professional/PhD",
]
TOP_ROLES = [
    "Full-stack", "Back-end", "Front-end", "Mobile", "Data/ML",
    "DevOps", "Architect", "Data Engineer", "Student", "Desktop/Enterprise",
]
CLUSTER_ROLES = [
    "Full-stack", "Back-end", "Front-end", "Mobile", "Data/ML",
    "DevOps", "Architect", "Data Engineer", "Student",
]
REGION_ORDER = [
    "América del Norte", "Europa Occidental", "Asia Oriental y Pacífico",
    "Medio Oriente", "Europa del Este", "Asia del Sur",
    "América Latina", "África Subsahariana",
]
LATAM_REGIONS = {"América Latina"}

# Mapa de dev_type del CSV → TOP_ROLES / CLUSTER_ROLES
DEV_TYPE_MAP = {
    "Full-stack":                  "Full-stack",
    "Back-end":                    "Back-end",
    "Front-end":                   "Front-end",
    "Mobile":                      "Mobile",
    "Data/ML":                     "Data/ML",
    "Data scientist":              "Data/ML",
    "AI/ML engineer":              "Data/ML",
    "Applied scientist":           "Data/ML",
    "DevOps":                      "DevOps",
    "DevOps engineer or professiona": "DevOps",
    "Architect":                   "Architect",
    "Data Engineer":               "Data Engineer",
    "Data engineer":               "Data Engineer",
    "Student":                     "Student",
    "Desktop/Enterprise":          "Desktop/Enterprise",
}

REGION_MAP = {
    "United States of America": "América del Norte",
    "Canada": "América del Norte",
    "Brazil": "América Latina", "Mexico": "América Latina",
    "Argentina": "América Latina", "Colombia": "América Latina",
    "Chile": "América Latina", "Peru": "América Latina",
    "Venezuela, Bolivarian Republic of...": "América Latina",
    "Ecuador": "América Latina", "Uruguay": "América Latina",
    "Costa Rica": "América Latina", "Guatemala": "América Latina",
    "Dominican Republic": "América Latina", "Panama": "América Latina",
    "Bolivia": "América Latina", "Paraguay": "América Latina",
    "El Salvador": "América Latina", "Honduras": "América Latina",
    "Nicaragua": "América Latina", "Cuba": "América Latina",
    "Germany": "Europa Occidental", "France": "Europa Occidental",
    "United Kingdom of Great Britain and Northern Ireland": "Europa Occidental",
    "Netherlands": "Europa Occidental", "Sweden": "Europa Occidental",
    "Switzerland": "Europa Occidental", "Norway": "Europa Occidental",
    "Denmark": "Europa Occidental", "Belgium": "Europa Occidental",
    "Austria": "Europa Occidental", "Ireland": "Europa Occidental",
    "Finland": "Europa Occidental", "Spain": "Europa Occidental",
    "Italy": "Europa Occidental", "Portugal": "Europa Occidental",
    "Greece": "Europa Occidental", "Luxembourg": "Europa Occidental",
    "Ukraine": "Europa del Este", "Poland": "Europa del Este",
    "Czech Republic": "Europa del Este", "Hungary": "Europa del Este",
    "Romania": "Europa del Este", "Serbia": "Europa del Este",
    "Bulgaria": "Europa del Este", "Slovakia": "Europa del Este",
    "Croatia": "Europa del Este", "Lithuania": "Europa del Este",
    "Latvia": "Europa del Este", "Estonia": "Europa del Este",
    "Russian Federation": "Europa del Este", "Belarus": "Europa del Este",
    "Slovenia": "Europa del Este", "North Macedonia": "Europa del Este",
    "Albania": "Europa del Este", "Bosnia and Herzegovina": "Europa del Este",
    "Montenegro": "Europa del Este", "Kosovo": "Europa del Este",
    "Moldova, Republic of": "Europa del Este",
    "Israel": "Medio Oriente", "Turkey": "Medio Oriente",
    "United Arab Emirates": "Medio Oriente", "Saudi Arabia": "Medio Oriente",
    "Iran, Islamic Republic of...": "Medio Oriente", "Jordan": "Medio Oriente",
    "Lebanon": "Medio Oriente", "Iraq": "Medio Oriente",
    "Kuwait": "Medio Oriente", "Qatar": "Medio Oriente",
    "Bahrain": "Medio Oriente", "Oman": "Medio Oriente",
    "Palestinian Territories": "Medio Oriente", "Yemen": "Medio Oriente",
    "Syrian Arab Republic": "Medio Oriente", "Egypt": "Medio Oriente",
    "Morocco": "Medio Oriente", "Tunisia": "Medio Oriente",
    "Algeria": "Medio Oriente", "Libya": "Medio Oriente",
    "Sudan": "Medio Oriente",
    "India": "Asia del Sur", "Pakistan": "Asia del Sur",
    "Bangladesh": "Asia del Sur", "Sri Lanka": "Asia del Sur",
    "Nepal": "Asia del Sur", "Afghanistan": "Asia del Sur",
    "China": "Asia Oriental y Pacífico", "Japan": "Asia Oriental y Pacífico",
    "South Korea": "Asia Oriental y Pacífico", "Australia": "Asia Oriental y Pacífico",
    "New Zealand": "Asia Oriental y Pacífico", "Singapore": "Asia Oriental y Pacífico",
    "Indonesia": "Asia Oriental y Pacífico", "Viet Nam": "Asia Oriental y Pacífico",
    "Thailand": "Asia Oriental y Pacífico", "Philippines": "Asia Oriental y Pacífico",
    "Malaysia": "Asia Oriental y Pacífico", "Taiwan": "Asia Oriental y Pacífico",
    "Hong Kong (S.A.R.)": "Asia Oriental y Pacífico", "Myanmar": "Asia Oriental y Pacífico",
    "Cambodia": "Asia Oriental y Pacífico", "Mongolia": "Asia Oriental y Pacífico",
    "Kazakhstan": "Asia Oriental y Pacífico", "Uzbekistan": "Asia Oriental y Pacífico",
    "Nigeria": "África Subsahariana", "South Africa": "África Subsahariana",
    "Kenya": "África Subsahariana", "Ghana": "África Subsahariana",
    "Ethiopia": "África Subsahariana",
    "Tanzania, United Republic of": "África Subsahariana",
    "Uganda": "África Subsahariana", "Zimbabwe": "África Subsahariana",
    "Cameroon": "África Subsahariana", "Senegal": "África Subsahariana",
    "Rwanda": "África Subsahariana", "Côte d'Ivoire": "África Subsahariana",
    "Angola": "África Subsahariana", "Mozambique": "África Subsahariana",
    "Zambia": "África Subsahariana", "Namibia": "África Subsahariana",
}


# ── Helpers ────────────────────────────────────────────────────────────────────

def _pctiles(vals, qs=(10, 25, 50, 75, 90)):
    """Percentiles con interpolación lineal sobre un array numpy."""
    if len(vals) == 0:
        return {f"p{q}": 0 for q in qs}
    a = np.sort(np.asarray(vals, dtype=float))
    n = len(a)
    out = {}
    for q in qs:
        idx = q / 100 * (n - 1)
        lo, hi = int(idx), min(int(idx) + 1, n - 1)
        out[f"p{q}"] = float(a[lo] + (idx - lo) * (a[hi] - a[lo]))
    return out


def _split_col(series):
    """
    Explota una Series con valores separados por punto y coma.
    Devuelve una Series con los items individuales (sin NaN ni vacíos).
    """
    return (
        series.dropna()
        .str.split(";")
        .explode()
        .str.strip()
        .replace("", pd.NA)
        .dropna()
    )


# ── Función principal ──────────────────────────────────────────────────────────

def build_all_data(csv_path=CSV_PATH):
    """Lee survey_clean.csv y retorna un dict con los 10 datasets de gráficas."""

    df = pd.read_csv(csv_path, encoding="utf-8", na_values=["", "NA"])

    # Normalizar columnas de texto
    str_cols = [
        "education", "employment", "experience_level", "dev_type",
        "org_size", "remote_work", "country", "langs_used", "langs_wanted",
        "langs_admired", "frameworks_used", "frameworks_wanted",
        "dev_envs", "ai_models", "ai_usage", "ai_usage_raw",
        "ai_sentiment", "ai_trust", "ai_threat",
    ]
    for c in str_cols:
        if c in df.columns:
            df[c] = df[c].fillna("")

    # Columnas numéricas
    df["salary_yearly"]    = pd.to_numeric(df["salary_yearly"],    errors="coerce")
    df["job_satisfaction"] = pd.to_numeric(df["job_satisfaction"], errors="coerce")
    df["years_coding"]     = pd.to_numeric(df["years_coding"],     errors="coerce")

    # Mapear dev_type a los roles canónicos
    df["role"] = df["dev_type"].map(DEV_TYPE_MAP)

    total_respondents = len(df)

    return {
        "chart1_ai_trust":       _build_chart1(df),
        "chart2_language_gap":   _build_chart2(df, total_respondents),
        "chart3_salary_lang":    _build_chart3(df),
        "chart4_experience_ai":  _build_chart4(df),
        "chart5_roles_heatmap":  _build_chart5(df),
        "chart6_regions":        _build_chart6(df),
        "chart7_satisfaction":   _build_chart7(df, total_respondents),
        "chart8_education_salary": _build_chart8(df),
        "chart9_loved_wanted":   _build_chart9(df, total_respondents),
        "chart10_clustering":    _build_chart10(df),
    }


# ── Chart 1: AI Trust × Experiencia ───────────────────────────────────────────

def _build_chart1(df):
    # ── trust_matrix: ai_usage × ai_trust ─────────────────────────────────────
    mask_t = (df["ai_usage"] != "") & (df["ai_trust"] != "")
    ct_t = (
        df[mask_t]
        .groupby(["ai_usage", "ai_trust"])
        .size()
        .reset_index(name="count")
    )
    group_totals_t = df[mask_t].groupby("ai_usage").size()
    ct_t["pct"] = (
        ct_t.apply(
            lambda r: round(r["count"] / group_totals_t.get(r["ai_usage"], 1) * 100, 1),
            axis=1,
        )
    )
    # Completar con todas las combinaciones (incluyendo count=0)
    trust_matrix = []
    for u in AI_ORDER:
        tot = int(group_totals_t.get(u, 0))
        for t in TRUST_ORDER:
            sub = ct_t[(ct_t["ai_usage"] == u) & (ct_t["ai_trust"] == t)]
            n = int(sub["count"].values[0]) if len(sub) else 0
            trust_matrix.append({
                "ai_usage": u, "ai_trust": t, "count": n,
                "pct": round(n / tot * 100, 1) if tot > 0 else 0.0,
            })

    # ── sent_matrix: ai_usage × ai_sentiment ──────────────────────────────────
    mask_s = (df["ai_usage"] != "") & (df["ai_sentiment"] != "")
    ct_s = (
        df[mask_s]
        .groupby(["ai_usage", "ai_sentiment"])
        .size()
        .reset_index(name="count")
    )
    group_totals_s = df[mask_s].groupby("ai_usage").size()
    sent_matrix = []
    for u in AI_ORDER:
        tot = int(group_totals_s.get(u, 0))
        for s in SENT_ORDER:
            sub = ct_s[(ct_s["ai_usage"] == u) & (ct_s["ai_sentiment"] == s)]
            n = int(sub["count"].values[0]) if len(sub) else 0
            sent_matrix.append({
                "ai_usage": u, "sentiment": s, "count": n,
                "pct": round(n / tot * 100, 1) if tot > 0 else 0.0,
            })

    # ── exp_trust_matrix: experience × ai_trust ───────────────────────────────
    mask_et = (df["experience_level"] != "") & (df["ai_trust"] != "")
    ct_et = (
        df[mask_et]
        .groupby(["experience_level", "ai_trust"])
        .size()
        .reset_index(name="count")
    )
    grp_totals_et = df[mask_et].groupby("experience_level").size()
    exp_trust_matrix = []
    for exp in EXP_ORDER:
        tot = int(grp_totals_et.get(exp, 0))
        for t in TRUST_ORDER:
            sub = ct_et[
                (ct_et["experience_level"] == exp) & (ct_et["ai_trust"] == t)
            ]
            n = int(sub["count"].values[0]) if len(sub) else 0
            exp_trust_matrix.append({
                "experience": exp, "ai_trust": t, "count": n,
                "pct": round(n / tot * 100, 1) if tot > 0 else 0.0,
            })

    # ── exp_sent_matrix: experience × ai_sentiment ────────────────────────────
    mask_es = (df["experience_level"] != "") & (df["ai_sentiment"] != "")
    ct_es = (
        df[mask_es]
        .groupby(["experience_level", "ai_sentiment"])
        .size()
        .reset_index(name="count")
    )
    grp_totals_es = df[mask_es].groupby("experience_level").size()
    exp_sent_matrix = []
    for exp in EXP_ORDER:
        tot = int(grp_totals_es.get(exp, 0))
        for s in SENT_ORDER:
            sub = ct_es[
                (ct_es["experience_level"] == exp) & (ct_es["ai_sentiment"] == s)
            ]
            n = int(sub["count"].values[0]) if len(sub) else 0
            exp_sent_matrix.append({
                "experience": exp, "sentiment": s, "count": n,
                "pct": round(n / tot * 100, 1) if tot > 0 else 0.0,
            })

    return {
        "trust_matrix":     trust_matrix,
        "sent_matrix":      sent_matrix,
        "ai_usage_order":   AI_ORDER,
        "trust_order":      TRUST_ORDER,
        "sent_order":       SENT_ORDER,
        "exp_trust_matrix": exp_trust_matrix,
        "exp_sent_matrix":  exp_sent_matrix,
        "exp_order":        EXP_ORDER,
    }


# ── Chart 2: Language gap ──────────────────────────────────────────────────────

def _build_chart2(df, total_respondents):
    n_with_lang = int((df["langs_used"] != "").sum())

    have_series = _split_col(df["langs_used"].replace("", pd.NA))
    want_series = _split_col(df["langs_wanted"].replace("", pd.NA))

    have_cnt = Counter(have_series)
    want_cnt = Counter(want_series)

    all_langs = set(have_cnt) | set(want_cnt)
    top25 = sorted(
        all_langs,
        key=lambda l: have_cnt.get(l, 0) + want_cnt.get(l, 0),
        reverse=True,
    )[:25]

    lang_data = []
    for l in top25:
        h = have_cnt.get(l, 0)
        w = want_cnt.get(l, 0)
        lang_data.append({
            "language":    l,
            "have_count":  h,
            "want_count":  w,
            "have_pct":    round(h / n_with_lang * 100, 1),
            "want_pct":    round(w / n_with_lang * 100, 1),
            "gap":         w - h,
        })
    lang_data.sort(key=lambda x: x["have_count"], reverse=True)

    return {"languages": lang_data, "total": n_with_lang}


# ── Chart 3: Salary by language ────────────────────────────────────────────────

def _build_chart3(df):
    sal_df = df[df["salary_yearly"].notna()].copy()
    sal_df = sal_df[(sal_df["salary_yearly"] > 0) & (sal_df["salary_yearly"] < 5_000_000)]

    exploded = (
        sal_df[["salary_yearly", "langs_used"]]
        .assign(langs_used=sal_df["langs_used"].replace("", pd.NA))
        .dropna(subset=["langs_used"])
        .assign(language=lambda x: x["langs_used"].str.split(";"))
        .explode("language")
    )
    exploded["language"] = exploded["language"].str.strip()
    exploded = exploded[exploded["language"] != ""]

    lang_counts = exploded.groupby("language").size()
    top18_langs = lang_counts.sort_values(ascending=False).head(18).index.tolist()

    sal_data = []
    for l in top18_langs:
        sub = exploded[exploded["language"] == l]["salary_yearly"].values
        n = len(sub)
        if n < 30:
            continue
        p = _pctiles(sub, (10, 25, 50, 75, 90))
        sal_data.append({
            "language": l,
            "n":   n,
            "p10": round(p["p10"]),
            "p25": round(p["p25"]),
            "p50": round(p["p50"]),
            "p75": round(p["p75"]),
            "p90": round(p["p90"]),
            "mean": round(float(np.mean(sub))),
        })
    sal_data.sort(key=lambda x: x["p50"], reverse=True)

    return {"data": sal_data}


# ── Chart 4: Experience × AI usage ────────────────────────────────────────────

def _build_chart4(df):
    mask = (df["experience_level"] != "") & (df["ai_usage"] != "")
    sub = df[mask]

    ct = (
        sub.groupby(["experience_level", "ai_usage"])
        .size()
        .reset_index(name="count")
    )
    group_totals = sub.groupby("experience_level").size()

    # Todas las combinaciones, incluyendo count=0
    data = []
    for exp in EXP_ORDER:
        tot = int(group_totals.get(exp, 0))
        for ai in AI_ORDER:
            row = ct[(ct["experience_level"] == exp) & (ct["ai_usage"] == ai)]
            n = int(row["count"].values[0]) if len(row) else 0
            data.append({
                "experience": exp,
                "ai_usage":   ai,
                "count":      n,
                "pct":        round(n / tot * 100, 1) if tot > 0 else 0.0,
            })

    return {
        "data":      data,
        "exp_order": EXP_ORDER,
        "ai_order":  AI_ORDER,
    }


# ── Chart 5: Roles heatmap ─────────────────────────────────────────────────────

def _build_chart5(df):
    role_df = df[df["role"].isin(TOP_ROLES)].copy()

    # Contar frameworks y IDEs globalmente para definir top N
    fw_counts = Counter(_split_col(role_df["frameworks_used"].replace("", pd.NA)))
    ide_counts = Counter(_split_col(role_df["dev_envs"].replace("", pd.NA)))

    TOP_FRAMEWORKS = [x for x, _ in fw_counts.most_common(12)]
    TOP_IDES       = [x for x, _ in ide_counts.most_common(10)]

    # Totales por rol
    role_totals = role_df.groupby("role").size().to_dict()

    # Frameworks
    fw_exploded = (
        role_df[["role", "frameworks_used"]]
        .assign(frameworks_used=role_df["frameworks_used"].replace("", pd.NA))
        .dropna(subset=["frameworks_used"])
        .assign(tool=lambda x: x["frameworks_used"].str.split(";"))
        .explode("tool")
    )
    fw_exploded["tool"] = fw_exploded["tool"].str.strip()
    fw_exploded = fw_exploded[fw_exploded["tool"].isin(TOP_FRAMEWORKS)]

    fw_ct = fw_exploded.groupby(["role", "tool"]).size().reset_index(name="count")
    fw_cells = []
    for role in TOP_ROLES:
        tot = role_totals.get(role, 0)
        if tot == 0:
            continue
        for fw in TOP_FRAMEWORKS:
            row = fw_ct[(fw_ct["role"] == role) & (fw_ct["tool"] == fw)]
            n = int(row["count"].values[0]) if len(row) else 0
            fw_cells.append({
                "role": role, "tool": fw, "count": n,
                "pct": round(n / tot * 100, 1),
            })

    # IDEs
    ide_exploded = (
        role_df[["role", "dev_envs"]]
        .assign(dev_envs=role_df["dev_envs"].replace("", pd.NA))
        .dropna(subset=["dev_envs"])
        .assign(tool=lambda x: x["dev_envs"].str.split(";"))
        .explode("tool")
    )
    ide_exploded["tool"] = ide_exploded["tool"].str.strip()
    ide_exploded = ide_exploded[ide_exploded["tool"].isin(TOP_IDES)]

    ide_ct = ide_exploded.groupby(["role", "tool"]).size().reset_index(name="count")
    ide_cells = []
    for role in TOP_ROLES:
        tot = role_totals.get(role, 0)
        if tot == 0:
            continue
        for ide in TOP_IDES:
            row = ide_ct[(ide_ct["role"] == role) & (ide_ct["tool"] == ide)]
            n = int(row["count"].values[0]) if len(row) else 0
            ide_cells.append({
                "role": role, "tool": ide, "count": n,
                "pct": round(n / tot * 100, 1),
            })

    return {
        "frameworks":     fw_cells,
        "ides":           ide_cells,
        "roles":          TOP_ROLES,
        "top_frameworks": TOP_FRAMEWORKS,
        "top_ides":       TOP_IDES,
    }


# ── Chart 6: Salary by region ──────────────────────────────────────────────────

def _build_chart6(df):
    sal_df = df[df["salary_yearly"].notna()].copy()
    sal_df = sal_df[(sal_df["salary_yearly"] > 5000) & (sal_df["salary_yearly"] < 800000)]
    sal_df = sal_df[sal_df["country"] != ""]
    sal_df["region"] = sal_df["country"].map(REGION_MAP)
    sal_df = sal_df[sal_df["region"].notna()]

    # Nivel de región
    regions_data = []
    for reg in REGION_ORDER:
        reg_df = sal_df[sal_df["region"] == reg]
        vals = reg_df["salary_yearly"].values
        if len(vals) < 20:
            continue
        p = _pctiles(vals, (10, 25, 50, 75, 90))

        # Países dentro de la región con ≥15 obs
        ctry_data = []
        ctry_grp = reg_df.groupby("country")["salary_yearly"]
        for country, cvals in ctry_grp:
            if len(cvals) < 15:
                continue
            cp = _pctiles(cvals.values, (25, 50, 75))
            ctry_data.append({
                "country": country,
                "n":       int(len(cvals)),
                "median":  round(cp["p50"]),
                "p25":     round(cp["p25"]),
                "p75":     round(cp["p75"]),
            })
        ctry_data.sort(key=lambda x: x["median"], reverse=True)

        regions_data.append({
            "region":   reg,
            "n":        int(len(vals)),
            "p10":      round(p["p10"]),
            "p25":      round(p["p25"]),
            "p50":      round(p["p50"]),
            "p75":      round(p["p75"]),
            "p90":      round(p["p90"]),
            "mean":     round(float(np.mean(vals))),
            "is_latam": reg in LATAM_REGIONS,
            "countries": ctry_data,
        })

    all_vals = sal_df["salary_yearly"].values
    global_median = round(float(np.median(all_vals))) if len(all_vals) else 0
    latam_med = next((r["p50"] for r in regions_data if r["region"] == "América Latina"), 0)
    nafta_med = next((r["p50"] for r in regions_data if r["region"] == "América del Norte"), 0)
    eu_med    = next((r["p50"] for r in regions_data if r["region"] == "Europa Occidental"), 0)

    return {
        "regions":       regions_data,
        "global_median": global_median,
        "latam_median":  latam_med,
        "nafta_median":  nafta_med,
        "eu_median":     eu_med,
        "region_order":  REGION_ORDER,
    }


# ── Chart 7: IDE popularity × satisfaction ────────────────────────────────────

def _build_chart7(df, total_respondents):
    sat_df = df[df["job_satisfaction"].notna()].copy()

    # Explode dev_envs
    ide_exploded = (
        sat_df[["job_satisfaction", "dev_envs", "role"]]
        .assign(dev_envs=sat_df["dev_envs"].replace("", pd.NA))
        .dropna(subset=["dev_envs"])
        .assign(tool=lambda x: x["dev_envs"].str.split(";"))
        .explode("tool")
    )
    ide_exploded["tool"] = ide_exploded["tool"].str.strip()
    ide_exploded = ide_exploded[ide_exploded["tool"] != ""]

    ide_data = []
    for ide, grp in ide_exploded.groupby("tool"):
        n = len(grp)
        if n < 100:
            continue
        sats = grp["job_satisfaction"].values

        # Roles
        role_grp = grp[grp["role"].isin(TOP_ROLES)].groupby("role").size()
        role_total = int(role_grp.sum())
        top_roles = [
            {"role": r, "pct": round(cnt / role_total * 100, 1)}
            for r, cnt in role_grp.sort_values(ascending=False).head(4).items()
        ] if role_total > 0 else []
        dominant = role_grp.idxmax() if role_total > 0 else "Other"

        p = _pctiles(sats, (25, 75))
        ide_data.append({
            "tool":          ide,
            "n":             n,
            "usage_pct":     round(n / total_respondents * 100, 1),
            "mean_sat":      round(float(np.mean(sats)), 2),
            "median_sat":    round(float(np.median(sats)), 1),
            "p25":           round(p["p25"], 1),
            "p75":           round(p["p75"], 1),
            "top_roles":     top_roles,
            "dominant_role": dominant,
        })

    ide_data.sort(key=lambda x: x["mean_sat"], reverse=True)
    return {"data": ide_data}


# ── Chart 8: Education × salary ───────────────────────────────────────────────

def _build_chart8(df):
    sal_df = df[df["salary_yearly"].notna()].copy()
    sal_df = sal_df[(sal_df["salary_yearly"] > 5000) & (sal_df["salary_yearly"] < 1_000_000)]
    sal_df = sal_df[sal_df["education"].isin(ED_ORDER)]

    ed_data = []
    for ed in ED_ORDER:
        sub = sal_df[sal_df["education"] == ed]["salary_yearly"].values
        if len(sub) < 10:
            continue
        p = _pctiles(sub, (10, 25, 50, 75, 90))
        ed_data.append({
            "education": ed,
            "n":   int(len(sub)),
            "p10": round(p["p10"]),
            "p25": round(p["p25"]),
            "p50": round(p["p50"]),
            "p75": round(p["p75"]),
            "p90": round(p["p90"]),
            "mean": round(float(np.mean(sub))),
        })

    return {"data": ed_data, "order": ED_ORDER}


# ── Chart 9: Admired vs Wanted ────────────────────────────────────────────────

def _build_chart9(df, total_respondents):
    admired_cnt = Counter(_split_col(df["langs_admired"].replace("", pd.NA)))
    wanted_cnt  = Counter(_split_col(df["langs_wanted"].replace("", pd.NA)))

    all_techs = set(admired_cnt) | set(wanted_cnt)

    loved_data = []
    for tech in all_techs:
        a = admired_cnt.get(tech, 0)
        w = wanted_cnt.get(tech, 0)
        if a + w < 100:
            continue
        loved_data.append({
            "technology":   tech,
            "admired":      a,
            "wanted":       w,
            "admired_pct":  round(a / total_respondents * 100, 1),
            "wanted_pct":   round(w / total_respondents * 100, 1),
            "momentum":     w - a,
        })

    loved_data.sort(key=lambda x: x["admired"], reverse=True)

    return {"data": loved_data[:30], "total": total_respondents}


# ── Chart 10: Developer clustering ────────────────────────────────────────────

def _build_chart10(df):
    cluster_df = df[df["role"].isin(CLUSTER_ROLES)].copy()
    cluster_df = cluster_df[cluster_df["experience_level"] != ""]

    out = []
    for (role, exp), grp in cluster_df.groupby(["role", "experience_level"]):
        n = len(grp)
        if n < 20:
            continue
        # Filter salary within this group
        sal_sub = grp["salary_yearly"].dropna()
        sal_sub = sal_sub[(sal_sub > 0) & (sal_sub < 600_000)].values

        yrs_vals = grp["years_coding"].dropna().values
        sat_vals = grp["job_satisfaction"].dropna().values
        ai_daily = int((grp["ai_usage"] == "Daily").sum())

        out.append({
            "role":          role,
            "experience":    exp,
            "count":         n,
            "median_salary": round(float(np.median(sal_sub))) if len(sal_sub) > 0 else 0,
            "mean_years":    round(float(np.mean(yrs_vals)), 1) if len(yrs_vals) > 0 else 0.0,
            "mean_sat":      round(float(np.mean(sat_vals)), 2) if len(sat_vals) > 0 else 0.0,
            "ai_daily_pct":  round(ai_daily / n * 100, 1),
        })

    out.sort(key=lambda x: x["median_salary"], reverse=True)

    return {
        "data":      out,
        "roles":     CLUSTER_ROLES,
        "exp_order": EXP_ORDER,
    }
