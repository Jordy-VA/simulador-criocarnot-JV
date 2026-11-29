import math
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import streamlit.components.v1 as components

# ==========================================
# 1. CONFIGURACIÓN Y DISEÑO AGROINDUSTRIAL
# ==========================================
st.set_page_config(layout="wide", page_title="Maxwell-Agro Pro", page_icon="🔬")

st.markdown("""
<style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1500382017468-9049fed747ef?q=80&w=2000&auto=format&fit=crop");
        background-size: cover;
        background-attachment: fixed;
    }
    .block-container, [data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.96) !important;
    }
    .block-container {
        border-radius: 20px;
        padding: 2rem;
        margin-top: 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.25);
    }
    h1, h2, h3, p, label, .stMarkdown, span { color: #1b4332 !important; }
    
    div[data-testid="metric-container"] {
        background-color: rgba(45, 106, 79, 0.08);
        border: 1px solid rgba(45, 106, 79, 0.3);
        padding: 12px 16px;
        border-radius: 12px;
        border-left: 6px solid #2d6a4f;
    }
    div[data-testid="stMetricValue"] > div { color: #1b4332 !important; font-weight: 800; }
    .main-title { text-align: center; color: #1b4332 !important; font-weight: 900; padding-bottom: 5px; font-family: sans-serif; }
    .stTabs [data-baseweb="tab"] { font-weight: 700; color: #40916c !important; background-color: transparent; }
    .stTabs [aria-selected="true"] { border-bottom: 4px solid #2d6a4f !important; color: #1b4332 !important; background-color: rgba(45,106,79,0.08); }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>🔬 Maxwell-Agro Pro: Teoría Cinética y Maxwell-Boltzmann</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'><b>Simulador Integral de Dinámica Molecular, Estadística de Gases y Aplicaciones Agroindustriales</b></p>", unsafe_allow_html=True)

# ==========================================
# 2. PANEL INTERACTIVO: LABORATORIO MOLECULAR
# ==========================================
with st.expander("📡 LABORATORIO CINÉTICO-MOLECULAR EN VIVO", expanded=True):
    col_anim, col_info = st.columns([1, 2.3])
    
    with col_anim:
        st.markdown("""
        <div style='text-align: center; padding: 14px; background-color: rgba(27, 67, 50, 0.06); border-radius: 15px; border: 1px solid rgba(45, 106, 79, 0.25);'>
            <div style='position: relative; height: 85px; overflow: hidden;'>
                <span style='font-size: 26px; position: absolute; left: 18%; top: 15px; animation: bounce1 1.6s infinite alternate;'>🔵</span>
                <span style='font-size: 22px; position: absolute; left: 48%; top: 45px; animation: bounce2 1.2s infinite alternate;'>🟢</span>
                <span style='font-size: 28px; position: absolute; left: 72%; top: 18px; animation: bounce1 1.4s infinite alternate-reverse;'>🟠</span>
                <span style='font-size: 20px; position: absolute; left: 32%; top: 52px; animation: bounce2 1.9s infinite alternate-reverse;'>🔴</span>
            </div>
            <p style='margin: 0; font-size: 13px; color: #2d6a4f;'><b>🟢 AGITACIÓN TÉRMICA ACTIVA</b></p>
        </div>
        <style>
            @keyframes bounce1 { 0% { transform: translate(0, 0); } 100% { transform: translate(18px, 32px); } }
            @keyframes bounce2 { 0% { transform: translate(0, 0); } 100% { transform: translate(-20px, -28px); } }
        </style>
        """, unsafe_allow_html=True)

    with col_info:
        st.info("📘 **FUNDAMENTO TEÓRICO (TEORÍA CINÉTICA & MAXWELL-BOLTZMANN):**")
        st.markdown("""
        La temperatura absoluta ($T$) es el reflejo macroscópico de la energía cinética traslacional media de las moléculas ($\\langle E_c \\rangle = \\frac{3}{2}k_BT$). 
        Mediante la función de distribución $F(v)$, predecimos el reparto de velocidades moleculares y su impacto directo en **pérdida de aromas, cadena de frío, envasado MAP y cocción en altura**.
        """)
        if st.button("🔊 Escuchar Síntesis del Simulador (Audio)", use_container_width=True):
            audio_js = """
            <script>
                var msg = new SpeechSynthesisUtterance("Simulador de teoría cinética de los gases y distribución de Maxwell Boltzmann. Explora las tres velocidades características, verifica la teoría mediante simulación de partículas, compara aromas volátiles, evalúa la cadena de frío, calcula la presión en envases MAP y analiza procesos térmicos en la sierra peruana con la fórmula barométrica.");
                msg.lang = 'es-ES';
                msg.rate = 1.0;
                window.speechSynthesis.speak(msg);
            </script>
            """
            components.html(audio_js, height=0)

# ==========================================
# 3. BASE DE DATOS Y ESTADO INICIAL
# ==========================================
GASES_DB = {
    "Nitrógeno (N₂ - Atmósfera / MAP)": 28.013,
    "Oxígeno (O₂ - Respiración / Oxidación)": 31.999,
    "Dióxido de Carbono (CO₂ - Envasado MAP)": 44.010,
    "Vapor de Agua (H₂O - Secado / Deshidratación)": 18.015,
    "Etanol (C₂H₅OH - Aroma Volátil Ligero)": 46.068,
    "Vainillina (C₈H₈O₃ - Aroma Pesado)": 152.150,
    "Fosfina (PH₃ - Fumigación de Silos)": 33.998,
    "Hidrógeno (H₂ - Gas Ultraligero)": 2.016,
    "Helio (He - Gas Noble Ligero)": 4.003,
    "Argón (Ar - Gas Noble)": 39.948,
    "Xenón (Xe - Gas Noble Pesado)": 131.293,
    "Personalizado (Ingresar Masa Molar)": 28.013
}

if 'temp_k' not in st.session_state: st.session_state['temp_k'] = 298.0
if 'gas_sel' not in st.session_state: st.session_state['gas_sel'] = "Nitrógeno (N₂ - Atmósfera / MAP)"
if 'custom_m' not in st.session_state: st.session_state['custom_m'] = 28.013

def cargar_referencia_n2():
    st.session_state['gas_sel'] = "Nitrógeno (N₂ - Atmósfera / MAP)"
    st.session_state['temp_k'] = 298.0

# ==========================================
# 4. PANEL LATERAL DE CONTROLES GLOBALES
# ==========================================
st.sidebar.header("🎛️ Parámetros Globales del Gas")
st.sidebar.button("📌 Cargar Caso Base (N₂ a 298 K)", on_click=cargar_referencia_n2, use_container_width=True)
st.sidebar.markdown("---")

gas_seleccionado = st.sidebar.selectbox("Gas / Compuesto Principal:", list(GASES_DB.keys()), key='gas_sel')

if gas_seleccionado == "Personalizado (Ingresar Masa Molar)":
    M_g_mol = st.sidebar.number_input("Masa Molar M [g/mol]:", min_value=1.0, max_value=300.0, key='custom_m', step=1.0)
else:
    M_g_mol = GASES_DB[gas_seleccionado]
    st.sidebar.caption(f"Masa Molar: **{M_g_mol:.3f} g/mol** ({M_g_mol/1000:.5f} kg/mol)")

T = st.sidebar.slider("Temperatura Absoluta (T) [K]:", min_value=100.0, max_value=1200.0, key='temp_k', step=5.0)
st.sidebar.caption(f"Equivalente en Celsius: **{T - 273.15:.2f} °C**")

v_max_plot = st.sidebar.slider("Rango Máximo Eje Velocidad [m/s]:", min_value=1000, max_value=4000, value=1600, step=200)

# ==========================================
# 5. CONSTANTES Y FUNCIONES ANALÍTICAS
# ==========================================
R = 8.314462618      # J/(mol*K)
k_B = 1.380649e-23   # J/K
N_A = 6.02214076e23  # 1/mol
g_std = 9.80665      # m/s^2
M_kg = M_g_mol / 1000.0

v_mp = math.sqrt((2.0 * R * T) / M_kg)
v_med = math.sqrt((8.0 * R * T) / (math.pi * M_kg))
v_rms = math.sqrt((3.0 * R * T) / M_kg)
ec_molecula = 1.5 * k_B * T
ec_molar = 1.5 * R * T

def mb_pdf(v_arr, temp, m_kg):
    factor = 4.0 * math.pi * ((m_kg / (2.0 * math.pi * R * temp)) ** 1.5)
    return factor * (v_arr ** 2) * np.exp(-(m_kg * (v_arr ** 2)) / (2.0 * R * temp))

def mb_cdf(v_val, temp, m_kg):
    if v_val <= 0:
        return 0.0
    x = v_val * math.sqrt(m_kg / (2.0 * R * temp))
    return math.erf(x) - (2.0 / math.sqrt(math.pi)) * x * math.exp(-(x ** 2))

v_grid = np.linspace(0, v_max_plot, 600)
f_grid = mb_pdf(v_grid, T, M_kg)

# ==========================================
# 6. PESTAÑAS DEL SIMULADOR (6 MÓDULOS)
# ==========================================
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📈 Curva F(v)",
    "🎲 Simulación IA",
    "⚖️ Efecto T y M",
    "🍷 Aromas y Frío",
    "📦 Envases MAP y Silos",
    "🏔️ Altura y Barométrica"
])

# --- PESTAÑA 1: CURVA PRINCIPAL Y LAS 3 VELOCIDADES ---
with tab1:
    st.subheader(f"Distribución de Rapideces Moleculares — {gas_seleccionado.split('(')[0].strip()} a {T:.0f} K")
    
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Vel. Más Probable (v_mp)", f"{v_mp:.2f} m/s", "Máximo de F(v)")
    m2.metric("Vel. Media ⟨v⟩", f"{v_med:.2f} m/s", f"{v_med/v_mp:.4f} × v_mp")
    m3.metric("Vel. Cuadrática (v_rms)", f"{v_rms:.2f} m/s", f"{v_rms/v_mp:.4f} × v_mp")
    m4.metric("Energía Cinética ⟨Ec⟩", f"{ec_molecula*1e21:.3f} ×10⁻²¹ J", f"{ec_molar/1000:.2f} kJ/mol")

    fig_main = go.Figure()
    fig_main.add_trace(go.Scatter(
        x=v_grid, y=f_grid * 1e4,
        mode='lines', name='F(v) Teórica',
        line=dict(color='#1b4332', width=3.5),
        fill='tozeroy', fillcolor='rgba(45, 106, 79, 0.15)'
    ))

    velocidades_info = [
        (v_mp, f"v_mp = {v_mp:.1f} m/s", "#d97706", "dash"),
        (v_med, f"⟨v⟩ = {v_med:.1f} m/s", "#2563eb", "dot"),
        (v_rms, f"v_rms = {v_rms:.1f} m/s", "#dc2626", "dashdot")
    ]
    for vel, etiqueta, color_v, estilo in velocidades_info:
        y_val = mb_pdf(np.array([vel]), T, M_kg)[0] * 1e4
        fig_main.add_trace(go.Scatter(
            x=[vel, vel], y=[0, y_val],
            mode='lines+markers', name=etiqueta,
            line=dict(color=color_v, width=2.5, dash=estilo),
            marker=dict(size=8)
        ))

    fig_main.update_layout(
        xaxis_title="Rapidez molecular v [m/s]",
        yaxis_title="Densidad de probabilidad F(v) [×10⁻⁴ s/m]",
        height=390,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color="black"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_main, use_container_width=True, theme=None)

    col_f1, col_f2 = st.columns(2)
    with col_f1:
        st.latex(r"F(v) = 4\pi \left(\frac{M}{2\pi R T}\right)^{3/2} v^2 e^{-\frac{M v^2}{2 R T}}")
    with col_f2:
        st.info("**Orden asimétrico universal:** $v_{mp} < \\langle v \\rangle < v_{rms}$ en proporción fija $1 : 1.1284 : 1.2247$. La cola larga hacia velocidades altas desplaza el promedio y el valor cuadrático medio a la derecha del pico.")

# --- PESTAÑA 2: SIMULACIÓN MONTE CARLO ---
with tab2:
    st.subheader("Verificación Estocástica: Simulación de Partículas vs. Deducción Analítica")
    st.write("Generamos las 3 componentes cartesianas $(v_x, v_y, v_z)$ como distribuciones gaussianas independientes con desviación $\\sigma = \\sqrt{RT/M}$ y obtenemos la magnitud $v = \\sqrt{v_x^2 + v_y^2 + v_z^2}$.")

    col_mc1, col_mc2 = st.columns([1, 2.5])
    with col_mc1:
        n_particulas = st.select_slider(
            "Moléculas simuladas (N):",
            options=[5000, 20000, 50000, 100000, 250000, 500000],
            value=100000
        )
        n_bins = st.slider("Intervalos del histograma (Bins):", 20, 80, 45)
        st.button("🔄 Re-simular Choques", use_container_width=True)

    sigma = math.sqrt((R * T) / M_kg)
    rng = np.random.default_rng()
    vx = rng.normal(0.0, sigma, n_particulas)
    vy = rng.normal(0.0, sigma, n_particulas)
    vz = rng.normal(0.0, sigma, n_particulas)
    v_sim = np.sqrt(vx**2 + vy**2 + vz**2)

    counts, bin_edges = np.histogram(v_sim, bins=n_bins, range=(0, v_max_plot), density=True)
    bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])
    v_mp_sim = bin_centers[np.argmax(counts)]
    v_med_sim = float(np.mean(v_sim))
    v_rms_sim = float(np.sqrt(np.mean(v_sim**2)))
    ec_sim = 0.5 * (M_kg / N_A) * (v_rms_sim**2)

    with col_mc2:
        fig_mc = go.Figure()
        fig_mc.add_trace(go.Bar(
            x=bin_centers, y=counts * 1e4,
            name=f"Simulación ({n_particulas:,} moléculas)",
            marker_color='rgba(64, 145, 108, 0.55)',
            marker_line=dict(color='#1b4332', width=1)
        ))
        fig_mc.add_trace(go.Scatter(
            x=v_grid, y=f_grid * 1e4,
            mode='lines', name='Curva Analítica F(v)',
            line=dict(color='#d62828', width=3)
        ))
        fig_mc.update_layout(
            xaxis_title="Rapidez molecular v [m/s]",
            yaxis_title="Fracción de moléculas [×10⁻⁴ s/m]",
            height=330,
            bargap=0.05,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color="black"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_mc, use_container_width=True, theme=None)

    err_med = abs(v_med_sim - v_med) / v_med * 100
    err_rms = abs(v_rms_sim - v_rms) / v_rms * 100
    err_ec = abs(ec_sim - ec_molecula) / ec_molecula * 100

    st.table({
        "Magnitud Física": [
            "Velocidad más probable (v_mp)",
            "Velocidad media ⟨v⟩",
            "Velocidad cuadrática media (v_rms)",
            "Energía cinética media ⟨Ec⟩"
        ],
        "Deducción Analítica": [
            f"{v_mp:.2f} m/s",
            f"{v_med:.2f} m/s",
            f"{v_rms:.2f} m/s",
            f"{ec_molecula:.4e} J"
        ],
        f"Simulación (N = {n_particulas:,})": [
            f"{v_mp_sim:.2f} m/s (bin)",
            f"{v_med_sim:.2f} m/s",
            f"{v_rms_sim:.2f} m/s",
            f"{ec_sim:.4e} J"
        ],
        "Error Relativo (%)": [
            f"{abs(v_mp_sim - v_mp)/v_mp*100:.2f} %",
            f"{err_med:.3f} %",
            f"{err_rms:.3f} %",
            f"{err_ec:.3f} %"
        ]
    })

# --- PESTAÑA 3: COMPARACIÓN POR TEMPERATURA Y MASA MOLAR ---
with tab3:
    st.subheader("Dependencia con la Temperatura (T) y la Masa Molar (M)")
    
    c_t, c_m = st.columns(2)
    with c_t:
        st.markdown("#### 1️⃣ Efecto de la Temperatura (N₂)")
        temps_comp = st.multiselect(
            "Temperaturas a comparar [K]:",
            [150, 200, 298, 300, 500, 600, 800, 1000],
            default=[200, 298, 600]
        )
        fig_t = go.Figure()
        colores_t = ["#1d3557", "#2d6a4f", "#e76f51", "#9b2226", "#6a4c93"]
        for idx, t_val in enumerate(sorted(temps_comp)):
            y_t = mb_pdf(v_grid, float(t_val), 0.028013) * 1e4
            v_rms_t = math.sqrt(3 * R * t_val / 0.028013)
            fig_t.add_trace(go.Scatter(
                x=v_grid, y=y_t, mode='lines',
                name=f"T = {t_val} K (v_rms={v_rms_t:.0f} m/s)",
                line=dict(width=3, color=colores_t[idx % len(colores_t)])
            ))
        fig_t.update_layout(
            xaxis_title="Rapidez v [m/s]", yaxis_title="F(v) [×10⁻⁴ s/m]",
            height=320, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black")
        )
        st.plotly_chart(fig_t, use_container_width=True, theme=None)

    with c_m:
        st.markdown("#### 2️⃣ Efecto de la Masa Molar (a T fija)")
        t_fija_m = st.selectbox("Temperatura fija [K]:", [298, 300, 500], index=0)
        gases_comp = st.multiselect(
            "Gases a comparar:",
            ["Helio (He - 4 g/mol)", "Vapor de Agua (H₂O - 18 g/mol)", "Nitrógeno (N₂ - 28 g/mol)", "Oxígeno (O₂ - 32 g/mol)", "Dióxido de Carbono (CO₂ - 44 g/mol)", "Xenón (Xe - 131 g/mol)"],
            default=["Helio (He - 4 g/mol)", "Nitrógeno (N₂ - 28 g/mol)", "Dióxido de Carbono (CO₂ - 44 g/mol)"]
        )
        mapa_m_comp = {
            "Helio (He - 4 g/mol)": 0.004003,
            "Vapor de Agua (H₂O - 18 g/mol)": 0.018015,
            "Nitrógeno (N₂ - 28 g/mol)": 0.028013,
            "Oxígeno (O₂ - 32 g/mol)": 0.031999,
            "Dióxido de Carbono (CO₂ - 44 g/mol)": 0.044010,
            "Xenón (Xe - 131 g/mol)": 0.131293
        }
        v_grid_m = np.linspace(0, 2600, 600)
        fig_m = go.Figure()
        colores_m = ["#d62828", "#2a9d8f", "#264653", "#f4a261", "#7209b7"]
        for idx, g_name in enumerate(gases_comp):
            m_val = mapa_m_comp[g_name]
            y_m = mb_pdf(v_grid_m, float(t_fija_m), m_val) * 1e4
            v_rms_m = math.sqrt(3 * R * t_fija_m / m_val)
            fig_m.add_trace(go.Scatter(
                x=v_grid_m, y=y_m, mode='lines',
                name=f"{g_name.split('(')[0]} (v_rms={v_rms_m:.0f} m/s)",
                line=dict(width=3, color=colores_m[idx % len(colores_m)])
            ))
        fig_m.update_layout(
            xaxis_title="Rapidez v [m/s]", yaxis_title="F(v) [×10⁻⁴ s/m]",
            height=320, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black")
        )
        st.plotly_chart(fig_m, use_container_width=True, theme=None)

    with st.expander("📝 Resolución del Ejercicio de Clase (Semana 2 - Diapositiva 30)", expanded=True):
        st.write("**Enunciado:** Compare las velocidades cuadráticas medias ($v_{rms} = \\sqrt{3RT/M}$) de: a) $N_2$ a $300, 500$ y $800\\text{ K}$; b) $\\text{He}, \\text{N}_2$ y $\\text{CO}_2$ a $500\\text{ K}$.")
        ej_col1, ej_col2 = st.columns(2)
        with ej_col1:
            st.markdown("**a) Nitrógeno ($M = 0.028013\\text{ kg/mol}$) a distintas T:**")
            for tk in [300, 500, 800]:
                st.write(f"- A **{tk} K**: $v_{{rms}} = {math.sqrt(3*R*tk/0.028013):.2f}\\text{{ m/s}}$")
        with ej_col2:
            st.markdown("**b) Gases distintos a $T = 500\\text{ K}$:**")
            for nombre_g, mm in [("Helio (He)", 0.004003), ("Nitrógeno (N₂)", 0.028013), ("Dióxido de Carbono (CO₂)", 0.044010)]:
                st.write(f"- **{nombre_g}**: $v_{{rms}} = {math.sqrt(3*R*500/mm):.2f}\\text{{ m/s}}$")

# --- PESTAÑA 4: MÓDULOS 2 Y 3 (DUELO DE AROMAS + CADENA DE FRÍO / PASTEURIZACIÓN) ---
with tab4:
    st.subheader("🍷 Duelo de Aromas Volátiles y ❄️ Factor de Boltzmann en Cadena de Frío")
    
    # SECCIÓN A: DUELO DE AROMAS
    st.markdown("#### 1️⃣ Duelo de Aromas Volátiles (Tostado de Café, Cacao y Vinos)")
    st.write("Como $v_{rms} \\propto 1/\\sqrt{M}$, los compuestos aromáticos ligeros escapan mucho más rápido que los pesados durante el procesamiento o almacenamiento.")
    
    AROMAS_DB = {
        "Etanol (Vino / Fermentación - 46.07 g/mol)": 46.068,
        "Acetaldehído (Aroma Frutal Verde - 44.05 g/mol)": 44.053,
        "Acetato de Isoamilo (Aroma Plátano/Cacao - 130.19 g/mol)": 130.185,
        "Limoneno (Cítricos / Aceites Esenciales - 136.24 g/mol)": 136.238,
        "Vainillina (Vainilla / Cacao Fino - 152.15 g/mol)": 152.150,
        "Eugenol (Clavo / Especias - 164.20 g/mol)": 164.201
    }
    
    col_ar1, col_ar2, col_ar3 = st.columns(3)
    with col_ar1:
        aroma_1 = st.selectbox("Compuesto Ligero (Aroma A):", list(AROMAS_DB.keys()), index=0)
    with col_ar2:
        aroma_2 = st.selectbox("Compuesto Pesado (Aroma B):", list(AROMAS_DB.keys()), index=4)
    with col_ar3:
        temp_aroma_c = st.slider("Temp. Proceso (Almacenamiento → Tostado) [°C]:", 15, 220, 60, step=5)
        
    T_aroma_k = temp_aroma_c + 273.15
    m_ar1 = AROMAS_DB[aroma_1] / 1000.0
    m_ar2 = AROMAS_DB[aroma_2] / 1000.0
    vrms_ar1 = math.sqrt(3 * R * T_aroma_k / m_ar1)
    vrms_ar2 = math.sqrt(3 * R * T_aroma_k / m_ar2)
    ratio_escape = vrms_ar1 / vrms_ar2

    ca1, ca2, ca3 = st.columns(3)
    ca1.metric(f"v_rms {aroma_1.split('(')[0].strip()}", f"{vrms_ar1:.2f} m/s")
    ca2.metric(f"v_rms {aroma_2.split('(')[0].strip()}", f"{vrms_ar2:.2f} m/s")
    ca3.metric("Relación de Difusión (v₁ / v₂)", f"{ratio_escape:.2f}x más rápido", "Se volatiliza primero")

    v_grid_ar = np.linspace(0, 900, 500)
    fig_ar = go.Figure()
    fig_ar.add_trace(go.Scatter(
        x=v_grid_ar, y=mb_pdf(v_grid_ar, T_aroma_k, m_ar1) * 1e4,
        mode='lines', name=f"{aroma_1.split('(')[0]} ({AROMAS_DB[aroma_1]:.1f} g/mol)",
        fill='tozeroy', fillcolor='rgba(231, 111, 81, 0.25)', line=dict(color='#e76f51', width=3)
    ))
    fig_ar.add_trace(go.Scatter(
        x=v_grid_ar, y=mb_pdf(v_grid_ar, T_aroma_k, m_ar2) * 1e4,
        mode='lines', name=f"{aroma_2.split('(')[0]} ({AROMAS_DB[aroma_2]:.1f} g/mol)",
        fill='tozeroy', fillcolor='rgba(45, 106, 79, 0.25)', line=dict(color='#2d6a4f', width=3)
    ))
    fig_ar.update_layout(
        xaxis_title="Rapidez molecular v [m/s]", yaxis_title="F(v) [×10⁻⁴ s/m]",
        height=290, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black")
    )
    st.plotly_chart(fig_ar, use_container_width=True, theme=None)

    st.markdown("---")
    # SECCIÓN B: CADENA DE FRÍO Y FACTOR DE BOLTZMANN
    st.markdown("#### 2️⃣ Cadena de Frío y Pasteurización (Factor de Boltzmann $e^{-E_a/RT}$)")
    st.write("Al bajar la temperatura, cae exponencialmente la fracción de moléculas que superan la energía de activación ($E_a$) necesaria para deteriorar el alimento u oxidar lípidos.")
    
    cb1, cb2 = st.columns([1.2, 2])
    with cb1:
        escenario_termico = st.radio(
            "Escenario Agroindustrial:",
            [
                "Congelación (-18 °C / 255.15 K)",
                "Refrigeración (4 °C / 277.15 K)",
                "Ambiente (25 °C / 298.15 K)",
                "Pasteurización HTST (72 °C / 345.15 K)"
            ],
            index=1
        )
        ea_kj = st.slider("Energía de Activación de Deterioro Ea [kJ/mol]:", 20.0, 90.0, 45.0, step=5.0)

    mapa_esc_t = {
        "Congelación (-18 °C / 255.15 K)": 255.15,
        "Refrigeración (4 °C / 277.15 K)": 277.15,
        "Ambiente (25 °C / 298.15 K)": 298.15,
        "Pasteurización HTST (72 °C / 345.15 K)": 345.15
    }
    t_esc = mapa_esc_t[escenario_termico]
    ea_j = ea_kj * 1000.0
    factor_boltzmann = math.exp(-ea_j / (R * t_esc))
    factor_ref_25 = math.exp(-ea_j / (R * 298.15))
    velocidad_relativa = (factor_boltzmann / factor_ref_25) * 100.0

    with cb2:
        m_b1, m_b2 = st.columns(2)
        m_b1.metric("Factor de Boltzmann exp(-Ea/RT)", f"{factor_boltzmann:.3e}", "Fracción energética activa")
        m_b2.metric("Tasa Reacción vs. Ambiente (25°C)", f"{velocidad_relativa:.2f} %", "Rapidez de deterioro / inactivación")
        
        if t_esc <= 277.15:
            st.success(f"❄️ **Efecto Conservación:** En **{escenario_termico.split('(')[0].strip()}**, la velocidad de deterioro cae al **{velocidad_relativa:.2f}%** respecto a temperatura ambiente, prolongando la vida útil.")
        elif t_esc == 298.15:
            st.warning("⚠️ **Referencia Ambiente (100%):** Alta fracción de moléculas supera la barrera energética; deterioro acelerado.")
        else:
            st.error(f"🔥 **Tratamiento Térmico:** La fracción activa se multiplica por **{velocidad_relativa/100:.1f}x**, inactivando enzimas y patógenos.")

# --- PESTAÑA 5: MÓDULO 4 (ENVASES MAP Y FUMIGACIÓN DE SILOS) ---
with tab5:
    st.subheader("📦 Presión Cinética en Envases MAP y Fumigación de Silos")
    st.latex(r"P = \frac{1}{3}\frac{N}{V} m \langle v^2 \rangle = \frac{n R T}{V} \qquad \text{Frecuencia de choques por área: } Z_w = \frac{1}{4}\frac{N}{V}\langle v \rangle")

    col_map1, col_map2 = st.columns([1, 1.4])
    with col_map1:
        aplicacion_rec = st.selectbox("Sistema Agroindustrial:", [
            "Envase Atmosférico Modificado (MAP - 1 Litro)",
            "Silo Hermético de Granos (Fumigación - 50 m³)"
        ])
        if "MAP" in aplicacion_rec:
            vol_m3 = st.number_input("Volumen libre del envase [Litros]:", 0.2, 20.0, 1.0, step=0.2) / 1000.0
            moles_gas = st.number_input("Cantidad de gas inyectado [moles]:", 0.01, 1.0, 0.041, step=0.005, format="%.3f")
            t_rec_c = st.slider("Temperatura de almacenamiento / cadena [°C]:", 0, 50, 4, step=1)
        else:
            vol_m3 = st.number_input("Volumen libre del silo [m³]:", 10.0, 500.0, 50.0, step=10.0)
            moles_gas = st.number_input("Moles totales de mezcla aire + fumigante:", 500.0, 25000.0, 2050.0, step=100.0)
            t_rec_c = st.slider("Temperatura interna del silo [°C]:", 10, 45, 28, step=1)

    T_rec_k = t_rec_c + 273.15
    v_med_rec = math.sqrt((8.0 * R * T_rec_k) / (math.pi * M_kg))
    v_rms_rec = math.sqrt((3.0 * R * T_rec_k) / M_kg)
    densidad_num = (moles_gas * N_A) / vol_m3
    presion_pa = (1.0 / 3.0) * densidad_num * (M_kg / N_A) * (v_rms_rec ** 2)
    presion_atm = presion_pa / 101325.0
    choques_m2_s = 0.25 * densidad_num * v_med_rec

    with col_map2:
        r1, r2 = st.columns(2)
        r1.metric("Presión Cinética Interna (P)", f"{presion_atm:.3f} atm", f"{presion_pa/1000:.2f} kPa")
        r2.metric("Velocidad Cuadrática (v_rms)", f"{v_rms_rec:.2f} m/s", f"Gas: {gas_seleccionado.split('(')[0]}")
        
        r3, r4 = st.columns(2)
        r3.metric("Densidad Molecular (N/V)", f"{densidad_num:.2e} moléc/m³")
        r4.metric("Frecuencia de Choques (Zw)", f"{choques_m2_s:.2e} choques/(m²·s)")

        st.info(f"""
        **Interpretación Cinética:** Cada segundo, **{choques_m2_s:.2e} moléculas** impactan elásticamente contra cada metro cuadrado del film plástico o de la superficie del grano. Si la temperatura sube, aumenta $v_{{rms}}$ y crece tanto la presión interna como la tasa de permeación/penetración del gas.
        """)

# --- PESTAÑA 6: MÓDULO 1 (PROCESOS EN ALTURA Y FÓRMULA BAROMÉTRICA) ---
with tab6:
    st.subheader("🏔️ Procesos Térmicos en Altura y Fórmula Barométrica (Sierra Peruana)")
    st.latex(r"P(z) = P_0 \, e^{-\frac{\overline{M}_{\text{aire}}\, g\, z}{R\, T}}")

    CIUDADES_PERU = {
        "Nivel del Mar (Lima / Callao - 0 msnm)": (0, 22),
        "Ejercicio Clase: Cerro San Cristóbal (300 msnm, 30 °C)": (300, 30),
        "Chanchamayo / Selva Alta (750 msnm)": (750, 26),
        "Arequipa (2,335 msnm)": (2335, 18),
        "Cajamarca (2,750 msnm)": (2750, 16),
        "Huancayo (3,259 msnm)": (3259, 14),
        "Cusco (3,399 msnm)": (3399, 13),
        "Puno / Altiplano (3,827 msnm)": (3827, 10),
        "Altitud Personalizada": (1500, 20)
    }

    col_bar1, col_bar2 = st.columns([1.1, 1.5])
    with col_bar1:
        ubicacion = st.selectbox("Selecciona Ubicación / Caso:", list(CIUDADES_PERU.keys()), index=1)
        z_def, t_def = CIUDADES_PERU[ubicacion]
        altitud_z = st.slider("Altitud z [msnm]:", 0, 5000, z_def, step=50)
        temp_amb_c = st.slider("Temperatura Ambiental [°C]:", -5, 40, t_def, step=1)

    M_aire = 0.028964  # kg/mol aire seco
    P0_bar = 1.01325   # bar a nivel del mar
    T_amb_k = temp_amb_c + 273.15
    P_bar = P0_bar * math.exp(-(M_aire * g_std * altitud_z) / (R * T_amb_k))
    P_atm = P_bar / 1.01325
    P_mmhg = P_atm * 760.0

    # Punto de ebullición estimado del agua usando Clausius-Clapeyron (Delta H_vap = 40660 J/mol)
    t_ebull_k = 1.0 / ((1.0 / 373.15) - (R / 40660.0) * math.log(P_atm))
    t_ebull_c = t_ebull_k - 273.15

    with col_bar2:
        b_m1, b_m2, b_m3 = st.columns(3)
        b_m1.metric("Presión Atmosférica (bar)", f"{P_bar:.4f} bar", f"{P_atm:.4f} atm")
        b_m2.metric("Presión en mmHg", f"{P_mmhg:.1f} mmHg", f"-{(1-P_atm)*100:.1f}% vs nivel del mar")
        b_m3.metric("Ebullición del Agua", f"{t_ebull_c:.2f} °C", f"-{100.0 - t_ebull_c:.2f} °C respecto a Lima")

        # Gráfico de caída de presión con la altitud
        z_arr = np.linspace(0, 5000, 200)
        p_arr = P0_bar * np.exp(-(M_aire * g_std * z_arr) / (R * T_amb_k))
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Scatter(
            x=z_arr, y=p_arr, mode='lines', name='Perfil Barométrico P(z)',
            line=dict(color='#1b4332', width=3)
        ))
        fig_bar.add_trace(go.Scatter(
            x=[altitud_z], y=[P_bar], mode='markers+text',
            name='Punto Seleccionado',
            text=[f"{altitud_z} msnm ({P_bar:.4f} bar)"],
            textposition="top right",
            marker=dict(color='#d62828', size=11)
        ))
        fig_bar.update_layout(
            xaxis_title="Altitud z [msnm]", yaxis_title="Presión Atmosférica [bar]",
            height=260, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black")
        )
        st.plotly_chart(fig_bar, use_container_width=True, theme=None)

    st.warning(f"""
    🥔 **Impacto en Ingeniería Agroindustrial ({altitud_z} msnm):**
    A esta altitud, la presión cae a **{P_bar:.4f} bar**, haciendo que el agua hierva a **{t_ebull_c:.2f} °C** en lugar de $100\\,^\\circ\\text{{C}}$. En plantas procesadoras de la sierra peruana (papa nativa, quinua, conservas), esta menor temperatura de ebullición reduce la fracción de moléculas que superan la energía de activación ($E_a$), exigiendo **mayores tiempos de escaldado/cocción o el uso de autoclaves presurizados** para garantizar la esterilidad comercial.
    """)
