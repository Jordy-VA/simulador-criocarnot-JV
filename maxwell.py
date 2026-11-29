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

st.markdown("<h1 class='main-title'>🔬 Maxwell-Agro Pro: Distribución de Maxwell-Boltzmann</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'><b>Simulación Cinético-Molecular y Estadística de Gases en Ingeniería Agroindustrial</b></p>", unsafe_allow_html=True)

# ==========================================
# 2. PANEL INTERACTIVO: LABORATORIO MOLECULAR
# ==========================================
with st.expander("📡 LABORATORIO CINÉTICO-MOLECULAR EN VIVO", expanded=True):
    col_anim, col_info = st.columns([1, 2.2])
    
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
        st.info("📘 **FUNDAMENTO TEÓRICO (MAXWELL & BOLTZMANN):**")
        st.markdown("""
        En un gas ideal, millones de moléculas chocan elásticamente repartiendo su energía cinética: **no todas viajan a la misma velocidad**. 
        La función $F(v)$ predice qué fracción de moléculas posee una rapidez $v$ en función de la **temperatura absoluta ($T$)** y la **masa molar ($M$)**, gobernando procesos agroindustriales como la difusión de aromas, permeación en envases (MAP), secado y esterilización térmica.
        """)
        if st.button("🔊 Escuchar Explicación del Modelo (Audio)", use_container_width=True):
            audio_js = """
            <script>
                var msg = new SpeechSynthesisUtterance("Simulador de distribución de Maxwell Boltzmann. La temperatura mide la energía cinética media de las moléculas. Al calentar un gas o reducir su masa molar, la curva se ensancha y se desplaza hacia velocidades mayores, aumentando la fracción de moléculas que superan la barrera energética.");
                msg.lang = 'es-ES';
                msg.rate = 1.0;
                window.speechSynthesis.speak(msg);
            </script>
            """
            components.html(audio_js, height=0)

# ==========================================
# 3. BASE DE DATOS DE GASES Y ESTADO INICIAL
# ==========================================
GASES_DB = {
    "Nitrógeno (N₂ - Atmósfera / MAP)": 28.013,
    "Oxígeno (O₂ - Respiración / Oxidación)": 31.999,
    "Dióxido de Carbono (CO₂ - Envasado MAP)": 44.010,
    "Vapor de Agua (H₂O - Secado / Deshidratación)": 18.015,
    "Etanol (C₂H₅OH - Aroma Volátil Ligero)": 46.068,
    "Vainillina (C₈H₈O₃ - Aroma Pesado)": 152.150,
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
# 4. PANEL LATERAL DE CONTROLES
# ==========================================
st.sidebar.header("🎛️ Parámetros del Sistema")
st.sidebar.button("📌 Cargar Caso Base (N₂ a 298 K)", on_click=cargar_referencia_n2, use_container_width=True)
st.sidebar.markdown("---")

gas_seleccionado = st.sidebar.selectbox("Selecciona el Gas / Compuesto:", list(GASES_DB.keys()), key='gas_sel')

if gas_seleccionado == "Personalizado (Ingresar Masa Molar)":
    M_g_mol = st.sidebar.number_input("Masa Molar M [g/mol]:", min_value=1.0, max_value=300.0, key='custom_m', step=1.0)
else:
    M_g_mol = GASES_DB[gas_seleccionado]
    st.sidebar.caption(f"Masa Molar: **{M_g_mol:.3f} g/mol** ({M_g_mol/1000:.5f} kg/mol)")

T = st.sidebar.slider("Temperatura Absoluta (T) [K]:", min_value=100.0, max_value=1200.0, key='temp_k', step=5.0)
st.sidebar.caption(f"Equivalente en Celsius: **{T - 273.15:.2f} °C**")

v_max_plot = st.sidebar.slider("Rango Máximo Eje Velocidad [m/s]:", min_value=1000, max_value=4000, value=1600, step=200)

# ==========================================
# 5. CÁLCULOS ANALÍTICOS (MAXWELL-BOLTZMANN)
# ==========================================
R = 8.314462618      # J/(mol*K)
k_B = 1.380649e-23   # J/K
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
# 6. PESTAÑAS DEL SIMULADOR
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Curva F(v) y 3 Velocidades",
    "🎲 Simulación Monte Carlo (IA)",
    "⚖️ Efecto de T y Masa Molar (M)",
    "🌾 Área Bajo la Curva y Agroindustria"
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

    # Líneas verticales para las 3 velocidades características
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
        height=400,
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
        st.info(f"**Orden asimétrico universal:** $v_{{mp}} < \\langle v \\rangle < v_{{rms}}$ en proporción exacta $1 : 1.1284 : 1.2247$. La cola larga hacia velocidades altas desplaza el promedio y el valor cuadrático medio a la derecha del pico.")

# --- PESTAÑA 2: SIMULACIÓN MONTE CARLO ---
with tab2:
    st.subheader("Verificación Estocástica: Simulación de Partículas vs. Deducción Analítica")
    st.write("Generamos las 3 componentes cartesianas de velocidad $(v_x, v_y, v_z)$ como distribuciones gaussianas independientes con desviación estándar $\\sigma = \\sqrt{RT/M}$ y calculamos $v = \\sqrt{v_x^2 + v_y^2 + v_z^2}$.")

    col_mc1, col_mc2 = st.columns([1, 2.5])
    with col_mc1:
        n_particulas = st.select_slider(
            "Número de moléculas simuladas (N):",
            options=[5000, 20000, 50000, 100000, 250000, 500000],
            value=100000
        )
        n_bins = st.slider("Intervalos del histograma (Bins):", 20, 80, 45)
        st.button("🔄 Re-simular Choques Moleculares", use_container_width=True)

    # Generación Monte Carlo 3D
    sigma = math.sqrt((R * T) / M_kg)
    rng = np.random.default_rng()
    vx = rng.normal(0.0, sigma, n_particulas)
    vy = rng.normal(0.0, sigma, n_particulas)
    vz = rng.normal(0.0, sigma, n_particulas)
    v_sim = np.sqrt(vx**2 + vy**2 + vz**2)

    # Estadísticos simulados
    counts, bin_edges = np.histogram(v_sim, bins=n_bins, range=(0, v_max_plot), density=True)
    bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])
    v_mp_sim = bin_centers[np.argmax(counts)]
    v_med_sim = float(np.mean(v_sim))
    v_rms_sim = float(np.sqrt(np.mean(v_sim**2)))
    ec_sim = 0.5 * (M_kg / 6.02214076e23) * (v_rms_sim**2)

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
            height=340,
            bargap=0.05,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color="black"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_mc, use_container_width=True, theme=None)

    # Tabla comparativa tipo diapositiva de verificación
    err_med = abs(v_med_sim - v_med) / v_med * 100
    err_rms = abs(v_rms_sim - v_rms) / v_rms * 100
    err_ec = abs(ec_sim - ec_molecula) / ec_molecula * 100

    st.markdown("#### 📊 Tabla de Verificación (Teoría vs. Simulación)")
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
            f"{v_mp_sim:.2f} m/s (según bin)",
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
            height=330, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black")
        )
        st.plotly_chart(fig_t, use_container_width=True, theme=None)
        st.caption("Al subir **T**, la curva se aplana y se corre a la derecha ($v \\propto \\sqrt{T}$).")

    with c_m:
        st.markdown("#### 2️⃣ Efecto de la Masa Molar (a T fija)")
        t_fija_m = st.selectbox("Temperatura fija para comparar gases [K]:", [298, 300, 500], index=0)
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
            height=330, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black")
        )
        st.plotly_chart(fig_m, use_container_width=True, theme=None)
        st.caption("A igual T, los gases más ligeros viajan mucho más rápido ($v \\propto 1/\\sqrt{M}$).")

    # Resolución automática del Ejercicio de Semana 2 (Diapositiva 30)
    with st.expander("📝 Resolución del Ejercicio de Clase (Semana 2 - Diapositiva 30)"):
        st.write("**Enunciado:** Compare las velocidades cuadráticas medias ($v_{rms} = \\sqrt{3RT/M}$) de: a) $N_2$ a $300, 500$ y $800\\text{ K}$; b) $\\text{He}, \\text{N}_2$ y $\\text{CO}_2$ a $500\\text{ K}$.")
        ej_col1, ej_col2 = st.columns(2)
        with ej_col1:
            st.markdown("**a) Nitrógeno ($M = 0.02801\\text{ kg/mol}$) a distintas T:**")
            for tk in [300, 500, 800]:
                st.write(f"- A **{tk} K**: $v_{{rms}} = {math.sqrt(3*R*tk/0.028013):.2f}\\text{{ m/s}}$")
        with ej_col2:
            st.markdown("**b) Gases distintos a $T = 500\\text{ K}$:**")
            for nombre_g, mm in [("Helio (He)", 0.004003), ("Nitrógeno (N₂)", 0.028013), ("Dióxido de Carbono (CO₂)", 0.044010)]:
                st.write(f"- **{nombre_g}**: $v_{{rms}} = {math.sqrt(3*R*500/mm):.2f}\\text{{ m/s}}$")

# --- PESTAÑA 4: ÁREA BAJO LA CURVA Y AGROINDUSTRIA ---
with tab4:
    st.subheader("Fracción de Moléculas (Área Bajo la Curva) y Aplicaciones Agroindustriales")
    st.latex(r"\text{Fracción entre } v_1 \text{ y } v_2 = \int_{v_1}^{v_2} F(v)\,dv \qquad \left(\text{Área total } \int_{0}^{\infty} F(v)\,dv = 1\right)")

    col_int1, col_int2 = st.columns([1, 2.2])
    with col_int1:
        v1_umbral = st.number_input("Velocidad inferior v₁ [m/s]:", min_value=0, max_value=3000, value=400, step=50)
        v2_umbral = st.number_input("Velocidad superior v₂ [m/s]:", min_value=50, max_value=4000, value=800, step=50)
        if v2_umbral <= v1_umbral:
            v2_umbral = v1_umbral + 50

        frac_bajo_v1 = mb_cdf(v1_umbral, T, M_kg) * 100.0
        frac_entre = (mb_cdf(v2_umbral, T, M_kg) - mb_cdf(v1_umbral, T, M_kg)) * 100.0
        frac_sobre_v2 = (1.0 - mb_cdf(v2_umbral, T, M_kg)) * 100.0

        st.metric(f"Bajo {v1_umbral} m/s (Lentas)", f"{frac_bajo_v1:.2f} %")
        st.metric(f"Entre {v1_umbral} y {v2_umbral} m/s", f"{frac_entre:.2f} %")
        st.metric(f"Sobre {v2_umbral} m/s (Cola Alta E ≥ Ea)", f"{frac_sobre_v2:.2f} %")

    with col_int2:
        fig_area = go.Figure()
        fig_area.add_trace(go.Scatter(
            x=v_grid, y=f_grid * 1e4, mode='lines',
            name='Curva F(v)', line=dict(color='#1b4332', width=3)
        ))
        # Sombreado bajo v1
        v_s1 = np.linspace(0, min(v1_umbral, v_max_plot), 200)
        fig_area.add_trace(go.Scatter(
            x=v_s1, y=mb_pdf(v_s1, T, M_kg) * 1e4, mode='lines',
            name=f'< {v1_umbral} m/s ({frac_bajo_v1:.1f}%)',
            fill='tozeroy', fillcolor='rgba(59, 130, 246, 0.30)', line=dict(width=0)
        ))
        # Sombreado sobre v2 (cola energética)
        if v2_umbral < v_max_plot:
            v_s2 = np.linspace(v2_umbral, v_max_plot, 200)
            fig_area.add_trace(go.Scatter(
                x=v_s2, y=mb_pdf(v_s2, T, M_kg) * 1e4, mode='lines',
                name=f'> {v2_umbral} m/s ({frac_sobre_v2:.1f}%)',
                fill='tozeroy', fillcolor='rgba(220, 38, 38, 0.35)', line=dict(width=0)
            ))
        fig_area.update_layout(
            xaxis_title="Rapidez v [m/s]", yaxis_title="F(v) [×10⁻⁴ s/m]",
            height=350, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black")
        )
        st.plotly_chart(fig_area, use_container_width=True, theme=None)

    st.success("""
    🌾 **Interpretación en Ingeniería Agroindustrial:**
    - **Tratamientos Térmicos (Pasteurización / Esterilización):** La zona roja (cola de altas velocidades) representa la fracción de moléculas con energía cinética superior a la energía de activación ($E \\ge E_a$) capaz de inactivar enzimas y microorganismos (fundamento de la ecuación de Arrhenius).
    - **Pérdida de Aromas (Café, Cacao, Frutas):** Selecciona *Etanol (46 g/mol)* vs. *Vainillina (152 g/mol)* en el menú lateral para comprobar por qué los aromas ligeros escapan primero durante el tostado o almacenamiento.
    - **Cadena de Frío:** Al bajar $T$ a $277\\text{ K}$ ($4\\,^\\circ\\text{C}$), la cola roja de moléculas reactivas cae exponencialmente, frenando el deterioro del alimento.
    """)
