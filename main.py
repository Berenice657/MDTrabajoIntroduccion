import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#Configuración de estilo para gráficos
plt.style.use('ggplot')

print("--- INICIO DEL ANÁLISIS DEMOGRÁFICO DE MICHOACÁN ---")

# ==========================================
# [span_0](start_span)DATOS INICIALES[span_0](end_span)
# ==========================================
datos = {
    'Poblacion_Inicial_2024': 4748000,
    'Nacimientos': 65000,
    'Defunciones': 38000,
    'Inmigrantes': 8000,
    'Emigrantes': 25000
}

# ==========================================
# TAREA 2: ECUACIÓN DE BALANCE (Necesaria para Tarea 1 Rigurosa)
# ==========================================
# a) Crecimiento Natural
crecimiento_natural = datos['Nacimientos'] - datos['Defunciones']

# b) Migración Neta
migracion_neta = datos['Inmigrantes'] - datos['Emigrantes']

# c) Crecimiento Total
crecimiento_total = crecimiento_natural + migracion_neta

# d) Población final (2025)
poblacion_final_2025 = datos['Poblacion_Inicial_2024'] + crecimiento_total

# [span_1](start_span)Población Media (Para método riguroso)[span_1](end_span)
poblacion_media = (datos['Poblacion_Inicial_2024'] + poblacion_final_2025) / 2

# [span_2](start_span)e) Tasa de Crecimiento (%)[span_2](end_span)
tasa_crecimiento_porcentual = (crecimiento_total / poblacion_media) * 100

print(f"\n--- RESULTADOS TAREA 2: BALANCE DEMOGRÁFICO ---")
print(f"Crecimiento Natural: {crecimiento_natural:,.0f}")
print(f"Migración Neta: {migracion_neta:,.0f}")
print(f"Crecimiento Total: {crecimiento_total:,.0f}")
print(f"Población Final (2025): {poblacion_final_2025:,.0f}")
print(f"Población Media: {poblacion_media:,.0f}")
print(f"Tasa de Crecimiento: {tasa_crecimiento_porcentual:.4f}%")

# ==========================================
# TAREA 1: CÁLCULO DE TASAS (MÉTODO SIMPLIFICADO VS RIGUROSO)
# ==========================================

# [span_3](start_span)Método 1: Simplificado (Usa Población Inicial)[span_3](end_span)
tbn_simple = (datos['Nacimientos'] / datos['Poblacion_Inicial_2024']) * 1000
tbm_simple = (datos['Defunciones'] / datos['Poblacion_Inicial_2024']) * 1000
tmn_simple = (migracion_neta / datos['Poblacion_Inicial_2024']) * 1000

# [span_4](start_span)Método 2: Riguroso (Usa Población Media)[span_4](end_span)
tbn_rig = (datos['Nacimientos'] / poblacion_media) * 1000
tbm_rig = (datos['Defunciones'] / poblacion_media) * 1000
tmn_rig = (migracion_neta / poblacion_media) * 1000

# DataFrame para comparar
df_tasas = pd.DataFrame({
    'Indicador': ['Tasa Bruta Natalidad (TBN)', 'Tasa Bruta Mortalidad (TBM)', 'Tasa Migración Neta (TMN)'],
    'Método Simplificado': [tbn_simple, tbm_simple, tmn_simple],
    'Método Riguroso': [tbn_rig, tbm_rig, tmn_rig],
    'Diferencia': [tbn_simple - tbn_rig, tbm_simple - tbm_rig, tmn_simple - tmn_rig]
})

print(f"\n--- RESULTADOS TAREA 1: COMPARACIÓN DE TASAS ---")
print(df_tasas.to_string(index=False))

# ==========================================
# TAREA 3: ANÁLISIS DE COMPONENTES
# ==========================================
# a) Contribución porcentual (respecto al valor absoluto del cambio total bruto o impacto)
# Nota: Calculamos la contribución relativa al crecimiento total aritmético.
pct_natalidad = (datos['Nacimientos'] / crecimiento_total) * 100
pct_mortalidad = (-datos['Defunciones'] / crecimiento_total) * 100
pct_migracion = (migracion_neta / crecimiento_total) * 100

print(f"\n--- RESULTADOS TAREA 3: COMPONENTES ---")
print(f"Impacto Natalidad: {pct_natalidad:.2f}% (Aumenta población)")
print(f"Impacto Mortalidad: {pct_mortalidad:.2f}% (Reduce población)")
print(f"Impacto Migración Neta: {pct_migracion:.2f}% (Reduce población)")

# b) Visualización de componentes
componentes = ['Natalidad (+)', 'Mortalidad (-)', 'Migración Neta (-)']
valores_comp = [datos['Nacimientos'], -datos['Defunciones'], migracion_neta]
colores = ['green', 'red', 'orange']

plt.figure(figsize=(10, 6))
bars = plt.bar(componentes, valores_comp, color=colores)
plt.title('Componentes del Cambio Demográfico en Michoacán (2024)')
plt.ylabel('Personas')
plt.axhline(0, color='black', linewidth=0.8)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Etiquetas en las barras
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:,.0f}',
             ha='center', va='bottom' if height > 0 else 'top')

plt.savefig('grafica_componentes.png')
plt.show()

# ==========================================
# TAREA 4: PROYECCIONES A 5 AÑOS (2024-2029)
# ==========================================
# Supuesto: Las tasas y cifras absolutas se mantienen constantes (Crecimiento lineal simple dado el enunciado)
[span_5](start_span)#

anios = list(range(2024, 2030))
poblacion_proyeccion = [datos['Poblacion_Inicial_2024']]

for i in range(5):
    nueva_poblacion = poblacion_proyeccion[-1] + crecimiento_total
    poblacion_proyeccion.append(nueva_poblacion)

print(f"\n--- RESULTADOS TAREA 4: PROYECCIÓN ---")
df_proyeccion = pd.DataFrame({'Año': anios, 'Población': poblacion_proyeccion})
print(df_proyeccion.to_string(index=False))

# Visualización Proyección
plt.figure(figsize=(10, 6))
plt.plot(anios, poblacion_proyeccion, marker='o', linestyle='-', color='blue')
plt.title('Proyección de Población Michoacán (2024-2029)')
plt.xlabel('Año')
plt.ylabel('Población')
plt.grid(True)

# Etiqueta valor final
plt.text(2029, poblacion_proyeccion[-1], f'{poblacion_proyeccion[-1]:,.0f}', 
         ha='left', va='bottom', fontsize=10, fontweight='bold')

plt.savefig('grafica_proyeccion.png')
plt.show()

# ==========================================
# TAREA 5: ANÁLISIS COMPARATIVO
# ==========================================
# Datos Nacionales[span_5](end_span)
tbn_mx = 13.63
tbm_mx = 6.35
tmn_mx = -0.76

# Crear tabla comparativa
df_comparativo = pd.DataFrame({
    'Indicador': ['TBN', 'TBM', 'TMN'],
    'Michoacán (Riguroso)': [tbn_rig, tbm_rig, tmn_rig],
    'México (Promedio)': [tbn_mx, tbm_mx, tmn_mx]
})
df_comparativo['Diferencia'] = df_comparativo['Michoacán (Riguroso)'] - df_comparativo['México (Promedio)']

print(f"\n--- RESULTADOS TAREA 5: COMPARATIVO CON MÉXICO ---")
print(df_comparativo.round(2).to_string(index=False))

print("\n--- FIN DEL ANÁLISIS ---")
