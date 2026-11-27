# =====================================================
# EJEMPLO 1: IMAGEN ORIGINAL (OTSU) Y ESPECTRO DE FRECUENCIA
# =====================================================
print("jose solis nc 1472")
import matplotlib.pyplot as plt
from funciones_frecuencia_1472 import (
    cargar_imagen,
    obtener_espectro,
    guardar_grafica
)

# 1. Cargar la imagen (Caso 54: Camarógrafo con Umbral de Otsu)
imagen = cargar_imagen()

# 2. Calcular el espectro de frecuencia
espectro = obtener_espectro(imagen)

# 3. Mostrar dimensiones en consola
print("--- EJEMPLO 1 ---")
print("Imagen del camarógrafo (Umbral de Otsu) cargada.")
print(f"Dimensiones: Alto={imagen.shape[0]}, Ancho={imagen.shape[1]}")

# 4. Crear la figura con 2 subgráficas (1 fila, 2 columnas)
figura, ejes = plt.subplots(1, 2, figsize=(12, 6))

ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Imagen Original - Umbral de Otsu (Dominio Espacial)")
ejes[0].axis("off")

ejes[1].imshow(espectro, cmap="gray")
ejes[1].set_title("Espectro de Frecuencia (Dominio de Frecuencia)")
ejes[1].axis("off")

plt.tight_layout()
guardar_grafica(figura, "01_imagen_y_espectro_1472.png")
plt.show()
print("jose solis nc 1472")