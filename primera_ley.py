import math
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import streamlit.components.v1 as components

# ==========================================
# 1. CONFIGURACIÓN Y DISEÑO AGROINDUSTRIAL
# ==========================================
st.set_page_config(layout="wide", page_title="ThermoFirst-Agro Pro", page_icon="🔥")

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

st.markdown("<h1 class='main-title'>🔥 ThermoFirst-Agro Pro: Primera Ley de la Termodinámica</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'><b>Simulador de Balances de Energía, Procesos con Gases Ideales y Sistemas Abiertos Agroindustriales</b></p>", unsafe_allow_html=True)

# ==========================================
# 2. PANEL INTERACTIVO: PISTÓN Y BALANCE EN VIVO
# ==========================================
with st.expander("⚙️ SALA DE PROCESOS TÉRMICOS Y CONVENCIÓN IUPAC", expanded=True):
    col_anim, col_info = st.columns([1, 2.3])
    
    with col_anim:
        st.markdown("""
        <div style='text-align: center; padding: 14px; background-color: rgba(27, 67, 50, 0.06); border-radius: 15px; border: 1px solid rgba(45, 106, 79, 0.25);'>
            <div style='font-size: 42px; margin-bottom: 4px;'>🔥 ➡️ 🛢️ ➡️ ⚙️</div>
            <div style='font-size: 13px; color: #1b4332;'><b>ΔU = Q + W</b> (Cerrado)</div>
            <div style='font-size: 13px; color: #2d6a4f;'><b>Q + W = ΔH + ΔEC + ΔEP</b> (Abierto)</div>
            <p style='margin-top: 6px; margin-bottom: 0; font-size: 12px; color: #40916c;'><b>🟢 CONSERVACIÓN DE ENERGÍA ACTIVA</b></p>
        </div>
        """, unsafe_allow_html=True)

    with col_info:
        st.info("📘 **PRINCIPIO DE CONSERVACIÓN DE LA ENERGÍA (CONVENCIÓN IUPAC):**")
        st.markdown("""
        La energía no se crea ni se destruye, solo se transforma. Bajo la convención **IUPAC**:
        * **Calor ($Q$) o Trabajo ($W$) que ENTRA al sistema:** signo positivo **$(+)$**
        * **Calor ($Q$) o Trabajo ($W$) que SALE del sistema:** signo negativo **$(-)$**
        """)
        if st.button("🔊 Escuchar Síntesis de la Primera Ley (Audio)", use_container_width=True):
            audio_js = """
            <script>
                var msg = new SpeechSynthesisUtterance("Simulador de la Primera Ley de la Termodinámica. La energía total se conserva. En sistemas cerrados en reposo, el cambio de energía interna es igual al calor más el trabajo. En sistemas abiertos de flujo estable como toberas y turbinas, el balance incorpora la entalpía y la energía cinética.");
                msg.lang = 'es-ES';
                msg.rate = 1.0;
                window.speechSynthesis.speak(msg);
            </script>
            """
            components.html(audio_js, height=0)

# ==========================================
# 3. CONSTANTES Y GESTIÓN DE ESTADO
# ==========================================
R = 8.314462618  # J/(mol*K)

if 'proc_tipo' not in st.session_state: st.session_state['proc_tipo'] = "Isobárico (P = cte)"
if 'proc_n' not in st.session_state: st.session_state['proc_n'] = 50.0
if 'proc_t1' not in st.session_state: st.session_state['proc_t1'] = 293.15
if 'proc_p1' not in st.session_state: st.session_state['proc_p1'] = 101.325
if 'proc_t2' not in st.session_state: st.session_state['proc_t2'] = 343.15
if 'proc_v2_ratio' not in st.session_state: st.session_state['proc_v2_ratio'] = 0.20
if 'proc_p2_ratio' not in st.session_state: st.session_state['proc_p2_ratio'] = 5.0

def cargar_ejemplo_clase(num_ej):
    if num_ej == 1:  # Autoclave conservas (Isocórico)
        st.session_state['proc_tipo'] = "Isocórico (V = cte)"
        st.session_state['proc_n'] = 0.02
        st.session_state['proc_t1'] = 298.15
        st.session_state['proc_p1'] = 101.3
        st.session_state['proc_t2'] = 394.15
    elif num_ej == 2:  # Secador de bandejas (Isobárico)
        st.session_state['proc_tipo'] = "Isobárico (P = cte)"
        st.session_state['proc_n'] = 50.0
        st.session_state['proc_t1'] = 293.15
        st.session_state['proc_p1'] = 101.325
        st.session_state['proc_t2'] = 343.15
    elif num_ej == 3:  # Envasado MAP CO2 (Isotérmico)
        st.session_state['proc_tipo'] = "Isotérmico (T = cte)"
        st.session_state['proc_n'] = 2.0
        st.session_state['proc_t1'] = 298.15
        st.session_state['proc_p1'] = 99.1
        st.session_state['proc_v2_ratio'] = 0.20
    elif num_ej == 4:  # Transporte neumático harina (Adiabático)
        st.session_state['proc_tipo'] = "Adiabático (Q = 0)"
        st.session_state['proc_n'] = 1.0
        st.session_state['proc_t1'] = 300.0
        st.session_state['proc_p1'] = 100.0
        st.session_state['proc_p2_ratio'] = 5.0

# ==========================================
# 4. BARRA LATERAL (PRESETS DE CLASE)
# ==========================================
st.sidebar.header("🏭 Ejemplos de Clase (Cargar 1-Clic)")
st.sidebar.button("🥫 Ej. 1: Autoclave Conservas (Isocórico)", on_click=cargar_ejemplo_clase, args=(1,), use_container_width=True)
st.sidebar.button("🍎 Ej. 2: Secador Bandejas (Isobárico)", on_click=cargar_ejemplo_clase, args=(2,), use_container_width=True)
st.sidebar.button("🥗 Ej. 3: Envasado MAP CO₂ (Isotérmico)", on_click=cargar_ejemplo_clase, args=(3,), use_container_width=True)
st.sidebar.button("🌾 Ej. 4: Soplador Harina (Adiabático)", on_click=cargar_ejemplo_clase, args=(4,), use_container_width=True)
st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip:** Usa las pestañas superiores para navegar entre el Simulador P-V, los 4 Ejercicios Propuestos, el Ciclo de 3 Etapas y la Tobera + Turbina.")

# ==========================================
# 5. PESTAÑAS PRINCIPALES
# ==========================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Simulador Procesos P-V",
    "📝 4 Ejercicios Propuestos",
    "🔄 Ciclo P-V y T-V (3 Etapas)",
    "🚀 Sistemas Abiertos (Tobera+Turbina)",
    "📚 Resumen y Fórmulas"
])

# --- PESTAÑA 1: SIMULADOR INTERACTIVO DE PROCESOS ---
with tab1:
    st.subheader("Simulador Interactivo de Procesos Restringidos (Gas Ideal Cerrado)")
    
    c_ctrl, c_graf = st.columns([1.1, 2.1])
    with c_ctrl:
        proceso = st.selectbox(
            "Tipo de Proceso:",
            ["Isocórico (V = cte)", "Isobárico (P = cte)", "Isotérmico (T = cte)", "Adiabático (Q = 0)"],
            key='proc_tipo'
        )
        tipo_gas = st.radio(
            "Naturaleza del Gas Ideal:",
            ["Diatómico (Aire, N₂, O₂ → γ = 1.40)", "Monoatómico (He, Ar → γ = 1.67)"]
        )
        gamma = 1.4 if "Diatómico" in tipo_gas else (5.0 / 3.0)
        Cv = R / (gamma - 1.0)
        Cp = Cv + R

        n_moles = st.number_input("Número de moles (n) [mol]:", min_value=0.01, max_value=500.0, key='proc_n', step=1.0)
        T1 = st.number_input("Temperatura Inicial (T₁) [K]:", min_value=100.0, max_value=1500.0, key='proc_t1', step=10.0)
        P1_kpa = st.number_input("Presión Inicial (P₁) [kPa]:", min_value=10.0, max_value=5000.0, key='proc_p1', step=10.0)
        P1_pa = P1_kpa * 1000.0
        V1_m3 = (n_moles * R * T1) / P1_pa
        V1_L = V1_m3 * 1000.0

        if proceso in ["Isocórico (V = cte)", "Isobárico (P = cte)"]:
            T2 = st.number_input("Temperatura Final (T₂) [K]:", min_value=100.0, max_value=1500.0, key='proc_t2', step=10.0)
        elif proceso == "Isotérmico (T = cte)":
            v_ratio = st.slider("Relación de Volumen (V₂ / V₁):", 0.10, 5.00, key='proc_v2_ratio', step=0.05)
        else:
            p_ratio = st.slider("Relación de Presión (P₂ / P₁):", 0.10, 10.00, key='proc_p2_ratio', step=0.10)

    # Cálculos termodinámicos exactos por proceso
    if proceso == "Isocórico (V = cte)":
        V2_L = V1_L
        P2_kpa = P1_kpa * (T2 / T1)
        dU = n_moles * Cv * (T2 - T1)
        dH = n_moles * Cp * (T2 - T1)
        W = 0.0
        Q = dU
        v_curve = np.array([V1_L, V2_L])
        p_curve = np.array([P1_kpa, P2_kpa])

    elif proceso == "Isobárico (P = cte)":
        P2_kpa = P1_kpa
        V2_L = V1_L * (T2 / T1)
        dU = n_moles * Cv * (T2 - T1)
        dH = n_moles * Cp * (T2 - T1)
        W = -n_moles * R * (T2 - T1)
        Q = dH
        v_curve = np.linspace(V1_L, V2_L, 100)
        p_curve = np.full_like(v_curve, P1_kpa)

    elif proceso == "Isotérmico (T = cte)":
        T2 = T1
        V2_L = V1_L * v_ratio
        P2_kpa = P1_kpa / v_ratio
        dU = 0.0
        dH = 0.0
        W = -n_moles * R * T1 * math.log(v_ratio)
        Q = -W
        v_curve = np.linspace(V1_L, V2_L, 150)
        p_curve = (n_moles * R * T1) / (v_curve / 1000.0) / 1000.0

    else:  # Adiabático (Q = 0)
        P2_kpa = P1_kpa * p_ratio
        T2 = T1 * (p_ratio ** ((gamma - 1.0) / gamma))
        V2_L = V1_L * ((1.0 / p_ratio) ** (1.0 / gamma))
        Q = 0.0
        dU = n_moles * Cv * (T2 - T1)
        dH = n_moles * Cp * (T2 - T1)
        W = dU
        v_curve = np.linspace(V1_L, V2_L, 150)
        p_curve = P1_kpa * ((V1_L / v_curve) ** gamma)

    with c_graf:
        # Métricas de Estado Final
        st1, st2, st3, st4 = st.columns(4)
        st1.metric("Volumen Inicial (V₁)", f"{V1_L:.2f} L")
        st2.metric("Volumen Final (V₂)", f"{V2_L:.2f} L")
        st3.metric("Presión Final (P₂)", f"{P2_kpa:.2f} kPa")
        st4.metric("Temp. Final (T₂)", f"{T2:.2f} K", f"{T2 - 273.15:.1f} °C")

        # Gráfico P-V interactivo con área de trabajo
        fig_pv = go.Figure()
        if proceso != "Isocórico (V = cte)":
            fig_pv.add_trace(go.Scatter(
                x=v_curve, y=p_curve, mode='lines',
                name='Trayectoria del Proceso (Área = |W|)',
                fill='tozeroy', fillcolor='rgba(45, 106, 79, 0.18)',
                line=dict(color='#1b4332', width=3.5)
            ))
        else:
            fig_pv.add_trace(go.Scatter(
                x=v_curve, y=p_curve, mode='lines',
                name='Trayectoria Isocórica (W = 0)',
                line=dict(color='#1b4332', width=3.5)
            ))

        fig_pv.add_trace(go.Scatter(
            x=[V1_L], y=[P1_kpa], mode='markers+text', name='Estado 1',
            text=['Estado 1'], textposition='top right',
            marker=dict(color='#2563eb', size=12)
        ))
        fig_pv.add_trace(go.Scatter(
            x=[V2_L], y=[P2_kpa], mode='markers+text', name='Estado 2',
            text=['Estado 2'], textposition='bottom right',
            marker=dict(color='#dc2626', size=12)
        ))
        fig_pv.update_layout(
            title=f"Diagrama P-V: {proceso}",
            xaxis_title="Volumen V [Litros]",
            yaxis_title="Presión P [kPa]",
            height=330,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color="black")
        )
        st.plotly_chart(fig_pv, use_container_width=True, theme=None)

    # Balance de Primera Ley en Joules o kJ
    escala_kj = abs(Q) >= 2000 or abs(W) >= 2000 or abs(dU) >= 2000
    div_u = 1000.0 if escala_kj else 1.0
    unid = "kJ" if escala_kj else "J"

    e1, e2, e3, e4 = st.columns(4)
    e1.metric("Calor (Q)", f"{Q/div_u:+.2f} {unid}", "Entra (+)" if Q > 0 else ("Sale (-)" if Q < 0 else "Adiabático"))
    e2.metric("Trabajo (W)", f"{W/div_u:+.2f} {unid}", "Compresión (+)" if W > 0 else ("Expansión (-)" if W < 0 else "Nulo"))
    e3.metric("Energía Interna (ΔU)", f"{dU/div_u:+.2f} {unid}", f"Q + W = {(Q+W)/div_u:+.2f} {unid}")
    e4.metric("Entalpía (ΔH)", f"{dH/div_u:+.2f} {unid}", "n·Cp·ΔT")

# --- PESTAÑA 2: RESOLUCIÓN DE LOS 4 EJERCICIOS PROPUESTOS ---
with tab2:
    st.subheader("Solucionador Paso a Paso: Ejercicios Propuestos (Diapositiva 33)")
    
    ej_sel = st.selectbox("Selecciona el Ejercicio Propuesto:", [
        "1. ISOCÓRICO — Envasado de mermelada (Enfriamiento en frasco sellado)",
        "2. ISOBÁRICO — Deshidratador de frutas (Calentamiento de aire a 1 atm)",
        "3. ISOTÉRMICO — Inyección de N₂ (Expansión lenta en envasadora)",
        "4. ADIABÁTICO — Actuador neumático (Expansión rápida en pistón)"
    ])

    Cv_aire = 2.5 * R
    Cp_aire = 3.5 * R

    if ej_sel.startswith("1."):
        st.info("**Enunciado:** Un frasco sellado con $0.01\\text{ mol}$ de aire se enfría de $90\\,^\\circ\\text{C}$ a $20\\,^\\circ\\text{C}$ ($P_1 = 101.3\\text{ kPa}$). Calcule $Q$, $\\Delta U$ y la presión final $P_2$. ¿Por qué la tapa queda sellada?")
        n_e, t1_e, t2_e, p1_e = 0.01, 363.15, 293.15, 101.3
        dt_e = t2_e - t1_e
        du_e = n_e * Cv_aire * dt_e
        q_e = du_e
        p2_e = p1_e * (t2_e / t1_e)
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Calor (Q = ΔU)", f"{q_e:.2f} J", "Sale calor del frasco (-)")
        c2.metric("Trabajo (W)", "0.00 J", "Frasco rígido (V = cte)")
        c3.metric("Presión Final (P₂)", f"{p2_e:.2f} kPa", f"-{p1_e - p2_e:.2f} kPa vacío parcial")
        
        st.latex(r"\Delta U = Q = n C_v \Delta T = (0.01)(20.786)(-70) = -14.55\text{ J} \qquad P_2 = P_1\frac{T_2}{T_1} = 101.3\left(\frac{293.15}{363.15}\right) = 81.77\text{ kPa}")
        st.success("**Respuesta conceptual:** Al enfriarse el aire a volumen constante, la presión interna cae a **$81.8\\text{ kPa}$** (menor que la presión atmosférica exterior de $101.3\\text{ kPa}$). Esta diferencia de presión genera un vacío parcial que succiona la tapa hacia adentro, logrando el sellado hermético.")

    elif ej_sel.startswith("2."):
        st.info("**Enunciado:** $120\\text{ mol}$ de aire se calientan a $1\\text{ atm}$ de $25\\,^\\circ\\text{C}$ a $60\\,^\\circ\\text{C}$. Calcule $Q$, $W$ y $\\Delta U$, y compruebe la Primera Ley.")
        n_e, t1_e, t2_e = 120.0, 298.15, 333.15
        dt_e = t2_e - t1_e
        q_e = (n_e * Cp_aire * dt_e) / 1000.0
        w_e = (-n_e * R * dt_e) / 1000.0
        du_e = (n_e * Cv_aire * dt_e) / 1000.0

        c1, c2, c3 = st.columns(3)
        c1.metric("Calor Absorvido (Q = ΔH)", f"+{q_e:.2f} kJ")
        c2.metric("Trabajo de Expansión (W)", f"{w_e:.2f} kJ")
        c3.metric("Energía Interna (ΔU)", f"+{du_e:.2f} kJ", f"Q + W = {q_e + w_e:.2f} kJ")

        st.latex(r"Q = n C_p \Delta T = 120(29.10)(35) = +122.22\text{ kJ} \qquad W = -n R \Delta T = -120(8.314)(35) = -34.92\text{ kJ}")
        st.success(f"**Comprobación Primera Ley:** $\\Delta U = Q + W = 122.22 - 34.92 = +87.30\\text{{ kJ}}$, lo cual coincide exactamente con $n C_v \\Delta T = +87.30\\text{{ kJ}}$.")

    elif ej_sel.startswith("3."):
        st.info("**Enunciado:** $3\\text{ mol}$ de $\\text{N}_2$ a $20\\,^\\circ\\text{C}$ se expanden lentamente de $10\\text{ L}$ a $60\\text{ L}$ dentro de una envasadora. Calcule $Q$, $W$, $\\Delta U$ y $\\Delta H$.")
        n_e, t_e, v1_e, v2_e = 3.0, 293.15, 10.0, 60.0
        w_e = (-n_e * R * t_e * math.log(v2_e / v1_e)) / 1000.0
        q_e = -w_e

        c1, c2, c3 = st.columns(3)
        c1.metric("Calor Absorvido (Q)", f"+{q_e:.2f} kJ")
        c2.metric("Trabajo Realizado (W)", f"{w_e:.2f} kJ")
        c3.metric("ΔU y ΔH", "0.00 kJ", "T = cte (Gas Ideal)")

        st.latex(r"\Delta U = \Delta H = 0 \quad (T = \text{cte}) \qquad W = -n R T \ln\left(\frac{V_2}{V_1}\right) = -3(8.314)(293.15)\ln(6) = -13.10\text{ kJ} \implies Q = +13.10\text{ kJ}")

    else:
        st.info("**Enunciado:** $1.5\\text{ mol}$ de aire a $1.2\\text{ MPa}$ y $500\\text{ K}$ se expanden rápido hasta $200\\text{ kPa}$ en el pistón de una llenadora ($\\gamma = 1.4$). Calcule $T_2$, $W$ y $\\Delta U$.")
        n_e, p1_e, p2_e, t1_e, g_e = 1.5, 1200.0, 200.0, 500.0, 1.4
        t2_e = t1_e * ((p2_e / p1_e) ** ((g_e - 1.0) / g_e))
        du_e = (n_e * Cv_aire * (t2_e - t1_e)) / 1000.0
        w_e = du_e

        c1, c2, c3 = st.columns(3)
        c1.metric("Temperatura Final (T₂)", f"{t2_e:.2f} K", f"{t2_e - 273.15:.2f} °C")
        c2.metric("Calor (Q)", "0.00 kJ", "Expansión rápida adiabática")
        c3.metric("Trabajo (W = ΔU)", f"{w_e:.2f} kJ", "Energía entregada por el gas")

        st.latex(r"T_2 = T_1\left(\frac{P_2}{P_1}\right)^{\frac{\gamma-1}{\gamma}} = 500\left(\frac{200}{1200}\right)^{0.2857} = 299.6\text{ K} \approx 300\text{ K} \qquad W = \Delta U = n C_v (T_2 - T_1) = -6.24\text{ kJ}")

# --- PESTAÑA 3: CICLO TERMODINÁMICO DE 3 ETAPAS (DIAPOSITIVAS 34-35) ---
with tab3:
    st.subheader("Análisis de Ciclo Completo en Cilindro-Pistón (Diagramas P-V y T-V)")
    st.write("Simulación del ciclo para gas ideal diatómico ($\\gamma = 1.4$): **1→2** Compresión adiabática, **2→3** Enfriamiento isocórico hasta $T_1$, **3→1** Expansión isotérmica.")

    cc1, cc2, cc3 = st.columns(3)
    with cc1:
        n_ciclo = st.number_input("Moles de gas (n) [mol]:", 0.5, 10.0, 1.4, step=0.1)
    with cc2:
        t1_ciclo = st.number_input("Temperatura Estado 1 (T₁) [K]:", 300.0, 800.0, 500.0, step=10.0)
    with cc3:
        p1_ciclo = st.number_input("Presión Estado 1 (P₁) [kPa]:", 100.0, 1000.0, 300.0, step=20.0)

    inc_p = st.slider("Incremento de presión en compresión adiabática 1→2 (%):", 10, 100, 20, step=5)

    g_c = 1.4
    Cv_c = 2.5 * R
    Cp_c = 3.5 * R

    # Estado 1
    V1_c_m3 = (n_ciclo * R * t1_ciclo) / (p1_ciclo * 1000.0)
    V1_c = V1_c_m3 * 1000.0  # L

    # Estado 2 (Adiabático)
    P2_c = p1_ciclo * (1.0 + inc_p / 100.0)
    V2_c = V1_c * ((p1_ciclo / P2_c) ** (1.0 / g_c))
    T2_c = (P2_c * 1000.0 * (V2_c / 1000.0)) / (n_ciclo * R)

    # Estado 3 (Isocórico hasta T1)
    V3_c = V2_c
    T3_c = t1_ciclo
    P3_c = (n_ciclo * R * T3_c) / (V3_c / 1000.0) / 1000.0

    # Energías por etapa (J)
    # 1 -> 2 Adiabático
    du_12 = n_ciclo * Cv_c * (T2_c - t1_ciclo)
    dh_12 = n_ciclo * Cp_c * (T2_c - t1_ciclo)
    q_12 = 0.0
    w_12 = du_12

    # 2 -> 3 Isocórico
    du_23 = n_ciclo * Cv_c * (T3_c - T2_c)
    dh_23 = n_ciclo * Cp_c * (T3_c - T2_c)
    q_23 = du_23
    w_23 = 0.0

    # 3 -> 1 Isotérmico
    du_31 = 0.0
    dh_31 = 0.0
    w_31 = -n_ciclo * R * T3_c * math.log(V1_c / V3_c)
    q_31 = -w_31

    # Totales del ciclo
    q_neto = q_12 + q_23 + q_31
    w_neto = w_12 + w_23 + w_31

    # Curvas para gráficos P-V y T-V
    v_12 = np.linspace(V1_c, V2_c, 60)
    p_12 = p1_ciclo * ((V1_c / v_12) ** g_c)
    t_12 = t1_ciclo * ((V1_c / v_12) ** (g_c - 1.0))

    v_23 = np.array([V2_c, V3_c])
    p_23 = np.array([P2_c, P3_c])
    t_23 = np.array([T2_c, T3_c])

    v_31 = np.linspace(V3_c, V1_c, 60)
    p_31 = (n_ciclo * R * T3_c) / (v_31 / 1000.0) / 1000.0
    t_31 = np.full_like(v_31, T3_c)

    g_col1, g_col2 = st.columns(2)
    with g_col1:
        fig_c_pv = go.Figure()
        fig_c_pv.add_trace(go.Scatter(x=v_12, y=p_12, mode='lines', name='1→2 Adiabático', line=dict(color='#d62828', width=3)))
        fig_c_pv.add_trace(go.Scatter(x=v_23, y=p_23, mode='lines', name='2→3 Isocórico', line=dict(color='#2563eb', width=3)))
        fig_c_pv.add_trace(go.Scatter(x=v_31, y=p_31, mode='lines', name='3→1 Isotérmico', line=dict(color='#2d6a4f', width=3)))
        fig_c_pv.add_trace(go.Scatter(
            x=[V1_c, V2_c, V3_c], y=[p1_ciclo, P2_c, P3_c],
            mode='markers+text', text=['1', '2', '3'], textposition='top right',
            name='Estados', marker=dict(size=10, color='black')
        ))
        fig_c_pv.update_layout(title="Diagrama P-V del Ciclo", xaxis_title="V [L]", yaxis_title="P [kPa]", height=310, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black"))
        st.plotly_chart(fig_c_pv, use_container_width=True, theme=None)

    with g_col2:
        fig_c_tv = go.Figure()
        fig_c_tv.add_trace(go.Scatter(x=v_12, y=t_12, mode='lines', name='1→2 Adiabático', line=dict(color='#d62828', width=3)))
        fig_c_tv.add_trace(go.Scatter(x=v_23, y=t_23, mode='lines', name='2→3 Isocórico', line=dict(color='#2563eb', width=3)))
        fig_c_tv.add_trace(go.Scatter(x=v_31, y=t_31, mode='lines', name='3→1 Isotérmico', line=dict(color='#2d6a4f', width=3)))
        fig_c_tv.add_trace(go.Scatter(
            x=[V1_c, V2_c, V3_c], y=[t1_ciclo, T2_c, T3_c],
            mode='markers+text', text=['1', '2', '3'], textposition='top right',
            name='Estados', marker=dict(size=10, color='black')
        ))
        fig_c_tv.update_layout(title="Diagrama T-V del Ciclo", xaxis_title="V [L]", yaxis_title="T [K]", height=310, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black"))
        st.plotly_chart(fig_c_tv, use_container_width=True, theme=None)

    t_col1, t_col2 = st.columns([1, 1.4])
    with t_col1:
        st.markdown("**Tabla B: Propiedades por Estado**")
        st.table({
            "Estado": ["1", "2", "3"],
            "P [kPa]": [f"{p1_ciclo:.1f}", f"{P2_c:.1f}", f"{P3_c:.1f}"],
            "V [L]": [f"{V1_c:.2f}", f"{V2_c:.2f}", f"{V3_c:.2f}"],
            "T [K]": [f"{t1_ciclo:.1f}", f"{T2_c:.1f}", f"{T3_c:.1f}"]
        })
    with t_col2:
        st.markdown("**Tabla C: Balance de Energía por Proceso [J] (IUPAC)**")
        st.table({
            "Proceso": ["1→2 Adiabático", "2→3 Isocórico", "3→1 Isotérmico", "CICLO NETO"],
            "ΔU [J]": [f"{du_12:+.1f}", f"{du_23:+.1f}", "0.0", "0.0"],
            "ΔH [J]": [f"{dh_12:+.1f}", f"{dh_23:+.1f}", "0.0", "0.0"],
            "Q [J]": ["0.0", f"{q_23:+.1f}", f"{q_31:+.1f}", f"{q_neto:+.1f}"],
            "W [J]": [f"{w_12:+.1f}", "0.0", f"{w_31:+.1f}", f"{w_neto:+.1f}"]
        })

# --- PESTAÑA 4: SISTEMAS ABIERTOS (TOBERA + TURBINA - DIAPOSITIVA 43) ---
with tab4:
    st.subheader("🚀 Sistemas Abiertos en Flujo Estable: Tobera + Turbina Adiabática")
    st.latex(r"\dot{m} = \rho_1 v_1 A_1 \qquad \text{Tobera: } \Delta h + \Delta ec = 0 \qquad \text{Turbina: } \dot{W}_{\text{turbina}} = \dot{m}\,\Delta h = \dot{m}\,c_p\,(T_3 - T_2)")

    ca1, ca2 = st.columns([1.1, 1.8])
    with ca1:
        st.markdown("**Condiciones de Entrada a la Tobera (1):**")
        A1_m2 = st.number_input("Área entrada A₁ [m²]:", 0.001, 0.100, 0.010, step=0.002, format="%.3f")
        T1_ab = st.number_input("Temperatura T₁ [K]:", 350.0, 1000.0, 600.0, step=20.0)
        P1_bar = st.number_input("Presión P₁ [bar]:", 1.2, 10.0, 2.0, step=0.2)
        v1_ab = st.number_input("Velocidad entrada v₁ [m/s]:", 5.0, 100.0, 20.0, step=5.0)
        
        st.markdown("**Condiciones Intermedias y Salida:**")
        v2_ab = st.number_input("Velocidad salida tobera v₂ [m/s]:", 30.0, 300.0, 80.0, step=10.0)
        T3_ab = st.number_input("Temperatura salida turbina T₃ [K]:", 250.0, 500.0, 300.0, step=10.0)

    # Cálculos para Aire (gas ideal diatómico, M = 28.97 g/mol)
    R_aire = 287.058       # J/(kg*K)
    cp_aire_esp = 1004.7   # J/(kg*K)
    P1_ab_pa = P1_bar * 100000.0

    # a) Cambio de energía cinética en la tobera
    delta_ec_j_kg = 0.5 * (v2_ab**2 - v1_ab**2)
    delta_ec_kj_kg = delta_ec_j_kg / 1000.0

    # b) Temperatura a la salida de la tobera (2)
    T2_ab = T1_ab - (delta_ec_j_kg / cp_aire_esp)

    # c) Flujo másico en (1)
    rho1 = P1_ab_pa / (R_aire * T1_ab)
    m_dot = rho1 * v1_ab * A1_m2
    delta_ec_kw = m_dot * delta_ec_kj_kg

    # d) Potencia de la turbina (2 -> 3)
    w_turb_kw = m_dot * (cp_aire_esp / 1000.0) * (T3_ab - T2_ab)

    with ca2:
        r_ab1, r_ab2 = st.columns(2)
        r_ab1.metric("a) ΔEC en Tobera", f"+{delta_ec_kj_kg:.2f} kJ/kg", f"+{delta_ec_kw:.2f} kW totales")
        r_ab2.metric("b) Temp. Salida Tobera (T₂)", f"{T2_ab:.2f} K", f"-{T1_ab - T2_ab:.2f} K convertidos en velocidad")

        r_ab3, r_ab4 = st.columns(2)
        r_ab3.metric("c) Flujo Másico (ṁ)", f"{m_dot:.4f} kg/s", f"Densidad ρ₁ = {rho1:.3f} kg/m³")
        r_ab4.metric("d) Potencia Turbina (Ẇ)", f"{w_turb_kw:.2f} kW", f"Entrega {abs(w_turb_kw):.2f} kW al eje")

        # Diagrama de flujo tipo Sankey del sistema Tobera + Turbina
        h_in_kw = m_dot * (cp_aire_esp / 1000.0) * T1_ab
        h_out_kw = m_dot * (cp_aire_esp / 1000.0) * T3_ab
        fig_sankey_ab = go.Figure(data=[go.Sankey(
            node=dict(
                pad=25, thickness=25,
                label=[
                    f"Entrada Aire (T₁={T1_ab:.0f}K)",
                    f"Tobera (T₂={T2_ab:.1f}K)",
                    f"Turbina Adiabática",
                    f"Potencia Útil ({abs(w_turb_kw):.2f} kW)",
                    f"Escape Aire (T₃={T3_ab:.0f}K)"
                ],
                color=["#d62828", "#f77f00", "#2a9d8f", "#1b4332", "#457b9d"]
            ),
            link=dict(
                source=[0, 1, 2, 2],
                target=[1, 2, 3, 4],
                value=[h_in_kw, h_in_kw - delta_ec_kw, abs(w_turb_kw), h_out_kw],
                color=["rgba(214,40,40,0.35)", "rgba(247,127,0,0.35)", "rgba(27,67,50,0.45)", "rgba(69,123,157,0.35)"]
            )
        )])
        fig_sankey_ab.update_layout(height=280, margin=dict(l=0, r=0, t=20, b=0), paper_bgcolor='rgba(0,0,0,0)', font=dict(color="black"))
        st.plotly_chart(fig_sankey_ab, use_container_width=True, theme=None)

    st.success("🌾 **Aplicación Agroindustrial:** En ingenios azucareros y plantas procesadoras de aceite, las toberas aceleran el vapor o aire caliente hacia los álabes de la turbina para cogenerar electricidad propia para toda la planta.")

# --- PESTAÑA 5: TABLA RESUMEN DE ECUACIONES ---
with tab5:
    st.subheader("📚 Tabla Resumen de Procesos Restringidos (Gas Ideal Cerrado)")
    st.table({
        "Proceso": [
            "Isocórico (V = cte)",
            "Isobárico (P = cte)",
            "Isotérmico (T = cte)",
            "Adiabático (Q = 0)"
        ],
        "Calor (Q)": [
            "ΔU = n·Cv·ΔT",
            "ΔH = n·Cp·ΔT",
            "n·R·T·ln(V₂/V₁)",
            "0"
        ],
        "Trabajo (W)": [
            "0",
            "-P·ΔV = -n·R·ΔT",
            "-Q = -n·R·T·ln(V₂/V₁)",
            "ΔU = n·Cv·ΔT"
        ],
        "Energía Interna (ΔU)": [
            "n·Cv·ΔT",
            "n·Cv·ΔT",
            "0",
            "n·Cv·ΔT"
        ],
        "Entalpía (ΔH)": [
            "n·Cp·ΔT",
            "n·Cp·ΔT",
            "0",
            "n·Cp·ΔT"
        ],
        "Ejemplo Agroindustrial": [
            "Esterilización de latas en autoclave",
            "Secador de frutas con aire caliente",
            "Compresión lenta de CO₂ para envases MAP",
            "Transporte neumático de harina / compresor"
        ]
    })
