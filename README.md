# Stack Overflow Developer Survey 2025 — Dashboard Python / Streamlit

Dashboard web interactivo construido con **Streamlit + Plotly** que analiza la Encuesta de Desarrolladores de Stack Overflow 2025 con 10 visualizaciones interactivas.

---

## Descripción

Aplicación web que presenta 10 gráficas sobre el estado del desarrollo de software en 2025: salarios, lenguajes, herramientas, adopción de IA y brechas regionales. Cada sección incluye controles de filtrado (sliders, multiselect), tooltips interactivos y bloques de contexto que comunican el hallazgo principal.

---

## Dataset

- **Fuente**: Stack Overflow Developer Survey 2025
- **URL**: https://survey.stackoverflow.co/2025/
- **Descripción**: Encuesta anual a 47.267 desarrolladores profesionales en todo el mundo. Recoge datos sobre lenguajes, herramientas, salarios, experiencia, educación, satisfacción laboral y uso de IA. Variables numéricas (salario, años de experiencia), categóricas (rol, país, educación) y ordinales (frecuencia de uso de IA, nivel de confianza).

---

## Hallazgos Principales

1. **La IA divide generaciones**: Los juniors (0–4 años) confían más en las herramientas de IA y las adoptan con mayor frecuencia. Los devs Expert (20+ años) tienen la mayor desconfianza activa — posiblemente por haber vivido ciclos anteriores de "hype" tecnológico donde las promesas superaron los resultados.

2. **Momentum de lenguajes**: JavaScript y Python son los más usados, pero muestran brechas *negativas* (más gente los usa de la que los desearía seguir usando). Rust y Go tienen brechas positivas constantes: hay más demanda que oferta de experiencia.

3. **Paradoja salarial del lenguaje popular**: Go, Rust y Scala lideran en salarios medianos (~$120k–$130k/año). JavaScript y PHP — los más usados — están en el extremo inferior: el exceso de oferta deprime el salario aunque la demanda de plazas sea alta.

4. **Los juniors lideran en uso diario de IA**: Casi el 45 % de los devs Junior usa herramientas de IA a diario. En el extremo opuesto, los Expert tienen la tasa más alta de rechazo activo ("no la usaré"). El comportamiento real confirma el patrón de actitudes de la Gráfica 1.

5. **Ecosistemas de herramientas completamente separados**: VS Code es el único IDE verdaderamente transversal (>70 % en todos los roles). React domina front-end y full-stack pero es casi invisible en Data/ML; Jupyter Notebook es omnipresente en Data/ML y prácticamente inexistente en los demás roles.

6. **Brecha salarial LATAM es estructural**: Un desarrollador mediano en América Latina gana ~$35k/año frente a ~$140k/año en EE.UU. — casi 4 veces menos. La brecha frente a Europa Occidental supera el 56 %. Dentro de LATAM, la dispersión salarial es baja: hay pocas oportunidades de salario excepcional.

7. **VS Code es la herramienta estrella**: Es el único IDE en el cuadrante "popular Y satisfactorio" del scatter Popularidad vs. Satisfacción. Algunos IDEs corporativos caen en el cuadrante "popular pero insatisfecho", lo que sugiere uso por obligación, no por elección.

8. **El título importa, pero no de forma lineal**: El doctorado tiene la mediana salarial más alta, pero el salto de máster a doctorado es modesto. Los autodidactas con experiencia práctica superan en mediana a quienes no terminaron la universidad, lo que indica que las habilidades concretas tienen un retorno real independiente del título.

9. **Rust lidera en admiración; TypeScript tiene el mayor momentum**: Rust encabeza el ranking de admiración por quinto año consecutivo entre quienes lo usan. Python domina en deseo absoluto de uso. TypeScript combina alta admiración con alto deseo y momentum positivo: es la tecnología con mayor viento a favor del ecosistema web.

10. **Los Arquitectos Expert maximizan el salario; Data/ML y Full-stack lideran en IA**: En el mapa de burbujas Experiencia × Salario, los Arquitectos con 20+ años ocupan la esquina superior derecha. Los roles con mayor adopción diaria de IA (anillos más visibles) son Data/ML y Full-stack, donde la IA está integrada al flujo de trabajo, no solo como herramienta ocasional.

---

## Visualizaciones Implementadas

| #   | Título                                   | Tipo                           | Control interactivo           |
| --- | ---------------------------------------- | ------------------------------ | ----------------------------- |
| 1   | Confianza en IA por nivel de experiencia | Barras 100 % apiladas          | Tooltips detallados           |
| 2   | Lenguajes usados vs deseados             | Gráfico mariposa               | Slider top-N lenguajes (5–25) |
| 3   | Salario por lenguaje                     | Box plot (P10/P25/P50/P75/P90) | Slider top-N + radio orden    |
| 4   | Experiencia y adopción de IA             | Barras apiladas                | Tooltips detallados           |
| 5   | Frameworks e IDEs por rol                | Heatmap                        | Tooltips por celda            |
| 6   | Salario por región — brecha LATAM        | Barras con bandas IQR          | Multiselect de regiones       |
| 7   | Popularidad vs Satisfacción por IDE      | Scatter con cuadrantes         | Tooltips interactivos         |
| 8   | Educación y salario                      | Box plot                       | Tooltips detallados           |
| 9   | Tecnologías más amadas y deseadas        | Scatter momentum               | Tooltips por tecnología       |
| 10  | Rol × Experiencia: perfiles              | Bubble chart                   | Tooltips por arquetipo        |

---

## Tecnologías Utilizadas

- **Framework**: Streamlit >= 1.30
- **Lenguaje**: Python 3
- **Bibliotecas**: Streamlit, Plotly >= 5.18, Pandas >= 2.0

---

## Instalación y Ejecución Local

### Requisitos Previos

- Python 3.9+
- pip

### Instrucciones

```bash
# Clonar repositorio
git clone https://github.com/usuario/python_streamlit.git
cd python_streamlit

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
streamlit run app.py
# o
python -m streamlit run app.py
```

Se abre automáticamente en `http://localhost:8501`.

---

## Estructura del proyecto

```
python_streamlit/
├── app.py              ← Punto de entrada: configura página, carga datos, enruta
├── data_loader.py      ← Lee survey_clean.csv y produce los 10 datasets
├── data/
│   └── survey_clean.csv
├── charts/
│   ├── theme.py        ← Constantes de color, BASE_LAYOUT, helpers HTML
│   ├── chart1_ai_trust.py … chart10_clustering.py
├── requirements.txt
└── README.md
```

---

## Despliegue

- **URL en producción**: https://graficas-stackoverflow-app.streamlit.app/

---

## Autores

- Deyvid Santiago Galarza Gonzalez
- Jean Paul Solano Hernandez