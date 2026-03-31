# histogram_100m.py
import pandas as pd
import matplotlib.pyplot as plt
import requests
from io import StringIO

# URLs de ejemplo para los datos públicos (hombres y mujeres)
url_men = "https://raw.githubusercontent.com/cmustatistics/data-repository/main/sprinters/sprint_m.txt"
url_women = "https://raw.githubusercontent.com/cmustatistics/data-repository/main/sprinters/sprint_w.txt"

def download_data(url):
    """Descargar datos desde una URL y devolver un DataFrame"""
    response = requests.get(url)
    response.raise_for_status()
    data = StringIO(response.text)
    df = pd.read_csv(data, sep="\t")  # Ajustar separador según el archivo real
    return df

# Descargar datos
men = download_data(url_men)
women = download_data(url_women)

# Limpiar columna 'Time' (quitar sufijo A si existe y convertir a float)
men['Time'] = men['Time'].astype(str).str.rstrip('A').astype(float)
women['Time'] = women['Time'].astype(str).str.rstrip('A').astype(float)

# Unir todos los tiempos
all_times = pd.concat([men['Time'], women['Time']], ignore_index=True)

# Crear histograma
plt.figure(figsize=(10, 6))
plt.hist(all_times, bins=50, color='dodgerblue', edgecolor='black')
plt.title("Distribución de los mejores tiempos de 100 m lisos (Hombres + Mujeres)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Frecuencia")
plt.grid(True, linestyle="--", alpha=0.5)
plt.savefig("histograma_100m.png")  # Guardar la figura como PNG
plt.show()
