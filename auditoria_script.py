import pandas as pd

# 1. Cargar los datos
rrhh = pd.read_csv('data/rrhh_empleados.csv')
sistema = pd.read_csv('data/sistema_usuarios.csv')

# 2. Unir las tablas (Cruce de datos)
# Unimos por ID_Empleado para comparar estados
auditoria = pd.merge(sistema, rrhh[['ID_Empleado', 'Estado', 'Fecha_Baja']], on='ID_Empleado', how='left')

# Renombrar columnas para claridad
auditoria = auditoria.rename(columns={'Estado': 'Estado_RRHH'})

# 3. Identificar Discrepancias (El Hallazgo)
# Buscamos: Estado RRHH es 'Baja' Y Estado Sistema es 'Activo'
hallazgos = auditoria[(auditoria['Estado_RRHH'] == 'Baja') & (auditoria['Estado_Sistema'] == 'Activo')]

# 4. Exportar evidencia
print("Auditoría Finalizada. Se encontraron discrepancias:")
print(hallazgos)
hallazgos.to_csv('evidencia/hallazgos_confirmados.csv', index=False)