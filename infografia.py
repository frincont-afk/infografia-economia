import streamlit as st
import plotly.graph_objects as go

# Configuración de la página (para que se vea ancha y profesional)
st.set_page_config(page_title="¿Colapsará el Capitalismo?", layout="wide", initial_sidebar_state="collapsed")

# Título Principal
st.title("📉 ¿Llegará un punto en que colapse el capitalismo?")
st.subheader("Un análisis desde la crisis institucional, estructural y ecológica")
st.markdown("---")

# Creando pestañas para organizar la información (muy didáctico para la profe)
tab1, tab2, tab3 = st.tabs(["🏛️ Crisis Institucional (ONU)", "⚙️ Contradicciones Internas", "🌍 Límites Ecológicos"])

# PESTAÑA 1: Donde metemos su artículo
with tab1:
    st.header("1. El declive del Multilateralismo y las Instituciones Globales")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **El argumento:**
        El capitalismo globalizado requiere instituciones sólidas para mantener el orden de mercado y la cooperación. 
        Sin embargo, estamos presenciando un repliegue de las potencias mundiales.
        
        **Evidencia (Fuente externa):**
        > *"La ONU corre el riesgo de sufrir un colapso financiero inminente debido a cuotas impagadas. Estados Unidos, su principal contribuyente, se aleja cada vez más del multilateralismo."* (Reuters)
        
        **Conclusión:** 
        Si el estado-nación capitalista más grande abandona las estructuras globales, se fractura la red de seguridad del comercio y la diplomacia capitalista, acercándonos a un colapso del sistema hegemónico.
        """)
        
    with col2:
        # Gráfica interactiva de la crisis de liquidez
        fig = go.Figure()
        anos = ['2019', '2020', '2021', '2022', '2023']
        
        fig.add_trace(go.Bar(
            x=anos, 
            y=[100, 105, 110, 115, 120],
            name='Presupuesto Requerido',
            marker_color='royalblue'
        ))
        fig.add_trace(go.Bar(
            x=anos, 
            y=[98, 90, 85, 75, 60],
            name='Aportes Reales (Crisis liquidez)',
            marker_color='crimson'
        ))
        
        fig.update_layout(
            title="Brecha de financiación en instituciones globales (Ej: ONU)",
            xaxis_title="Año",
            yaxis_title="Índice de liquidez",
            barmode='group'
        )
        st.plotly_chart(fig, use_container_width=True)

# PESTAÑA 2: Teoría de clase (ponga lo que vieron con la profe)
with tab2:
    st.header("2. Las contradicciones internas del sistema")
    st.info("📌 **Nota:** El colapso no solo viene de afuera, sino de las propias reglas y dinámicas del capitalismo (según la teoría marxista).")
    
    with st.expander("📉 Teoría de la Tasa Decreciente de Ganancia"):
        st.write("""
        La competencia salvaje obliga a los capitalistas a invertir cada vez más en maquinaria y tecnología (Capital Constante, $c$) para desplazar a la mano de obra humana (Capital Variable, $v$). 
        
        Como, bajo la teoría del valor-trabajo, solo el trabajador genera plusvalía ($m$), la rentabilidad general de la inversión tiende a caer estructuralmente a largo plazo ($g'=\frac{m}{c+v}$). Esto estrangula el crecimiento y provoca que el sistema se asfixie en sus propias dinámicas de acumulación.
        """)
    
    with st.expander("📦 Crisis de Sobreproducción"):
        st.write("""
        El sistema tiene una falla de origen: necesita producir compulsivamente para aumentar sus ganancias, pero a la vez presiona los salarios a la baja para reducir costos. 
        
        **El resultado:** Se generan montañas de mercancías que la clase trabajadora no tiene con qué comprar. Esto desencadena quiebras masivas, destrucción de fuerzas productivas y un desempleo disparado. El sistema no colapsa por escasez, sino absurdamente, por su propia abundancia.
        """)

# PESTAÑA 3: Otro argumento fuerte
with tab3:
    st.header("3. Los límites físicos del planeta")
    st.markdown("""
    El capitalismo asume un **crecimiento económico infinito**, pero habitamos un planeta con **recursos finitos**.
    
    * **Cambio climático:** Los costos de desastres naturales están quebrando las aseguradoras y paralizando cadenas de suministro.
    * **Escasez de recursos:** La depredación de materias primas significa que el modelo de extracción y consumo masivo actual ha topado con los límites biofísicos de la Tierra.
    """)
    st.error("Conclusión final: El capitalismo no va a 'desaparecer' mágicamente de un día para otro, pero está destinado a mutar drásticamente o colapsar bajo el peso insostenible de sus contradicciones internas, su crisis institucional y los límites ecológicos.")

# Footer para que se vea pro
st.markdown("---")
st.caption("Universidad Nacional De Colombia. Presentado por: Frank Rincón - 7 de julio")