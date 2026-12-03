# ==============================================================================
# UIII Act 10: Desenfoque con OpenCV y Python (Lineal y Secuencial)
# Alumno: Axel Guzman | NC: 0070 | Numero de Lista: 26 (David Bowie)
# ==============================================================================

# 0. IMPORTACION DE LIBRERIAS
import os          # Permite detectar modo batch para automatizacion sin ventanas.
import cv2         # Importa OpenCV para aplicar filtros de procesamiento de imagenes.
import numpy as np # Importa NumPy para construir el kernel (matriz) de convolucion.
import sys         # Importa Sys para cerrar el programa de forma segura si falta la imagen.

mostrar_ventanas = os.environ.get('MODO_BATCH') != '1'

# ==============================================================================
# LECTURA DE LA IMAGEN ORIGINAL
# ==============================================================================
print('Cargando imagen original (David Bowie - Lista 26)...')
img = cv2.imread('original.jpg')

if img is None:
    print("Error: No se encontro 'original.jpg' en la carpeta de trabajo.")
    sys.exit()

if mostrar_ventanas:
    cv2.imshow('0. Imagen Original', img)
    print('Presiona cualquier tecla sobre la imagen para aplicar el Filtro 1...')
    cv2.waitKey(0)

# ==============================================================================
# 1. DESENFOQUE GAUSSIANO (GAUSSIAN BLUR)
# ==============================================================================
print('\n1. Aplicando Desenfoque Gaussiano...')
gauss_img = cv2.GaussianBlur(img, (15, 15), 0)
cv2.imwrite('1_desenfoque_gaussiano.jpg', gauss_img)
print("Guardada como '1_desenfoque_gaussiano.jpg'.")
if mostrar_ventanas:
    cv2.imshow('1. Desenfoque Gaussiano', gauss_img)
    cv2.waitKey(0)

# ==============================================================================
# 2. CONVOLUCION PERSONALIZADA (FILTER2D)
# ==============================================================================
print('\n2. Aplicando Convolucion 2D...')
kernel = np.ones((9, 9), np.float32) / 81
conv_img = cv2.filter2D(img, -1, kernel)
cv2.imwrite('2_convolucion.jpg', conv_img)
print("Guardada como '2_convolucion.jpg'.")
if mostrar_ventanas:
    cv2.imshow('2. Convolucion (Kernel 9x9)', conv_img)
    cv2.waitKey(0)

# ==============================================================================
# 3. DESENFOQUE DE CAJA (BOX FILTER / BLUR PROMEDIO)
# ==============================================================================
print('\n3. Aplicando Desenfoque de Caja...')
box_img = cv2.blur(img, (15, 15))
cv2.imwrite('3_desenfoque_caja.jpg', box_img)
print("Guardada como '3_desenfoque_caja.jpg'.")
if mostrar_ventanas:
    cv2.imshow('3. Desenfoque de Caja (Blur)', box_img)
    cv2.waitKey(0)

# ==============================================================================
# 4. DESENFOQUE DE MEDIANA (MEDIAN BLUR)
# ==============================================================================
print('\n4. Aplicando Desenfoque de Mediana...')
median_img = cv2.medianBlur(img, 15)
cv2.imwrite('4_desenfoque_mediana.jpg', median_img)
print("Guardada como '4_desenfoque_mediana.jpg'.")
if mostrar_ventanas:
    cv2.imshow('4. Desenfoque de Mediana', median_img)
    cv2.waitKey(0)

# ==============================================================================
# CIERRE Y LIMPIEZA DE MEMORIA
# ==============================================================================
if mostrar_ventanas:
    cv2.destroyAllWindows()
print('\nPractica completada! Revisa las 4 imagenes generadas en tu carpeta.')
print("Axel Guzman 0070")