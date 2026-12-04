# app.py
import streamlit as st
import json
import time
import matplotlib.pyplot as plt
import pandas as pd

# Importamos nuestros módulos
from datos.generador import generar_instancia
from problema import ProblemaRecogida
from algoritmos.ucs import busqueda_costo_uniforme
from algoritmos.greedy import busqueda_greedy
from algoritmos.astar import busqueda_astar

# Configuración de la página web
st.set_page_config(page_title="IA: Rutas de Recogida", page_icon="🚛", layout="wide")

st.title("🚛 Optimización de Rutas de Recogida de Residuos")
st.markdown("""
Esta es una interfaz interactiva para el proyecto de **Inteligencia Artificial**. 
Permite simular un entorno de recogida de residuos y comparar el rendimiento de diferentes 
algoritmos de búsqueda (UCS, Greedy y A*).
""")

# Panel lateral (Sidebar)
st.sidebar.header("Configuración del Entorno")
n_puntos = st.sidebar.slider("Número de puntos de recogida", min_value=5, max_value=15, value=10)
semilla = st.sidebar.number_input("Semilla (para reproducibilidad)", value=42)

if st.sidebar.button("Ejecutar Algoritmos"):
    # 1. Generar datos
    instancia = generar_instancia(n_puntos=n_puntos, semilla=semilla)
    deposito = tuple(instancia["deposito"])
    puntos = [tuple(p) for p in instancia["puntos"]]
    
    problema = ProblemaRecogida(deposito, puntos)
    
    algoritmos = [
        ("UCS", busqueda_costo_uniforme, "blue"),
        ("Greedy", busqueda_greedy, "orange"),
        ("A*", busqueda_astar, "green")
    ]
    
    resultados = []
    mejores_caminos = {}
    
    # 2. Ejecutar algoritmos
    with st.spinner('Calculando rutas...'):
        for nombre, funcion, color in algoritmos:
            inicio = time.perf_counter()
            camino, nodos, costo = funcion(problema)
            fin = time.perf_counter()
            
            tiempo_ms = (fin - inicio) * 1000
            resultados.append({
                "Algoritmo": nombre,
                "Costo de Ruta": round(costo, 2),
                "Nodos Expandidos": nodos,
                "Tiempo (ms)": round(tiempo_ms, 2)
            })
            mejores_caminos[nombre] = camino

    # 3. Mostrar Resultados en Tabla
    st.subheader("📊 Resultados del Experimento")
    df = pd.DataFrame(resultados)
    st.dataframe(df, use_container_width=True)
    
    st.divider()

    # 4. Mostrar Gráficas
    st.subheader("📈 Comparación Visual")
    col1, col2 = st.columns(2)
    
    with col1:
        fig, ax = plt.subplots()
        ax.bar(df["Algoritmo"], df["Costo de Ruta"], color=["blue", "orange", "green"])
        ax.set_ylabel("Costo Total")
        ax.set_title("Costo de la Ruta (Menor es mejor)")
        st.pyplot(fig)

    with col2:
        fig2, ax2 = plt.subplots()
        ax2.bar(df["Algoritmo"], df["Nodos Expandidos"], color=["blue", "orange", "green"])
        ax2.set_ylabel("Nodos Expandidos")
        ax2.set_title("Esfuerzo de Búsqueda")
        st.pyplot(fig2)

    st.divider()

    # 5. Visualización del Mapa
    st.subheader("🗺️ Visualización de la Ruta (A*)")
    
    # Seleccionar el camino de A*
    camino_astar = mejores_caminos["A*"]
    
    fig_mapa, ax_mapa = plt.subplots(figsize=(8, 6))
    
    # Dibujar depósito
    ax_mapa.scatter(deposito[0], deposito[1], c='red', marker='s', s=150, label='Depósito (Inicio/Fin)')
    
    # Dibujar puntos
    for i, p in enumerate(puntos):
        ax_mapa.scatter(p[0], p[1], c='gray', s=50)
        ax_mapa.text(p[0]+0.2, p[1]+0.2, f'P{i+1}', fontsize=8)
        
    # Dibujar ruta
    x_coords = [estado[0][0] for estado in camino_astar]
    y_coords = [estado[0][1] for estado in camino_astar]
    ax_mapa.plot(x_coords, y_coords, c='green', linestyle='-', linewidth=2, marker='o', label='Ruta A*')
    
    ax_mapa.set_title("Ruta Óptima Encontrada por A*")
    ax_mapa.set_xlim(-1, instancia["tamaño"] + 1)
    ax_mapa.set_ylim(-1, instancia["tamaño"] + 1)
    ax_mapa.grid(True, linestyle='--', alpha=0.5)
    ax_mapa.legend()
    
    st.pyplot(fig_mapa)
    
else:
    st.info("👈 Configura los parámetros en el panel izquierdo y haz clic en 'Ejecutar Algoritmos'.")