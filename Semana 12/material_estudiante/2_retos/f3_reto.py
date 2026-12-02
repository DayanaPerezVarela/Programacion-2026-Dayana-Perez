"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_2020        el registro del año 2020

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path
import pandas as pd 
RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

mi_anio = datos['Año'] == 2005

filtro = datos['Año'] >= 2005

desde_mi_anio = datos[filtro]

print(desde_mi_anio, "\nCantidad Registros desde 2005:", len(desde_mi_anio))

filtro = datos["Defunciones"] > 25000
muchas_defunciones = datos[filtro]
print(mi_anio)
print(muchas_defunciones, '\nCantidad años:' , len(muchas_defunciones))