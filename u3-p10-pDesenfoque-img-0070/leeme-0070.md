# UIII Act 10: Desenfoque de Imágenes con OpenCV (Visión Artificial)
- **Alumno:** Axel Guzman
- **Número de Control:** 0070
- **Número de Lista:** 26 (Artista asignado: **David Bowie**)

---

## 1. Estructura de Carpeta y Archivos del Proyecto
![alt text](image-1.png)
```text
u3-p10-pDesenfoque-img-0070/
├── requirements.txt
├── p10_desenfoque_0070.py
├── original.jpg
├── 1_desenfoque_gaussiano.jpg
├── 2_convolucion.jpg
├── 3_desenfoque_caja.jpg
├── 4_desenfoque_mediana.jpg
└── leeme-0070.md
```

---

## 2. Desarrollo Paso a Paso y Resultados Comparativos

### Paso 0: Carga de la Imagen Original (`cv2.imread`)
Se lee `original.jpg` (fotografía de **David Bowie**) como una matriz de píxeles en formato BGR y se valida su existencia antes de procesar los filtros de manera lineal y secuencial.

### Paso 1: Desenfoque Gaussiano (`cv2.GaussianBlur`)
Aplica una campana de Gauss con un kernel impar de **`(15, 15)`**, dando mayor peso a los píxeles centrales para suavizar el ruido natural conservando la estructura principal de los contornos.

| Imagen Original (`original.jpg`) | Resultado (`1_desenfoque_gaussiano.jpg`) |
| :---: | :---: |
| ![Original](./original.jpg) | ![Desenfoque Gaussiano](./1_desenfoque_gaussiano.jpg) |

### Paso 2: Convolución Personalizada (`cv2.filter2D`)
Construye manualmente una matriz (kernel) de **`9 × 9`** llena de unos y normalizada dividiéndola entre **`81`** (`np.ones((9, 9), np.float32) / 81`) para promediar vecindades sin sobreexponer la imagen.

| Imagen Original (`original.jpg`) | Resultado (`2_convolucion.jpg`) |
| :---: | :---: |
| ![Original](./original.jpg) | ![Convolución 2D](./2_convolucion.jpg) |

### Paso 3: Desenfoque de Caja (`cv2.blur`)
Calcula el promedio aritmético simple con pesos idénticos sobre una ventana de **`(15, 15)`** píxeles, produciendo un difuminado uniforme más marcado sobre los bordes.

| Imagen Original (`original.jpg`) | Resultado (`3_desenfoque_caja.jpg`) |
| :---: | :---: |
| ![Original](./original.jpg) | ![Desenfoque de Caja](./3_desenfoque_caja.jpg) |

### Paso 4: Desenfoque de Mediana (`cv2.medianBlur`)
Ordena los valores de intensidad en una vecindad de tamaño **`15`** y selecciona el valor estadístico central. Elimina eficazmente ruido impulsivo (*sal y pimienta*) generando un acabado tipo pintura al óleo.

| Imagen Original (`original.jpg`) | Resultado (`4_desenfoque_mediana.jpg`) |
| :---: | :---: |
| ![Original](./original.jpg) | ![Desenfoque de Mediana](./4_desenfoque_mediana.jpg) |

---

## 3. Resumen Comparativo para Bitácora de IA

| Filtro Aplicado | Función OpenCV | Comportamiento Matemático | Uso Principal en IA |
| :--- | :--- | :--- | :--- |
| **Gaussiano** | `cv2.GaussianBlur()` | Promedio ponderado (más peso al centro). | Preprocesamiento general antes de detectar bordes. |
| **Convolución** | `cv2.filter2D()` | Multiplicación matriz-imagen personalizada. | Base de las Redes Neuronales Convolucionales (CNN). |
| **Caja (Box)** | `cv2.blur()` | Promedio simple con pesos iguales. | Suavizado rápido cuando no importa perder bordes. |
| **Mediana** | `cv2.medianBlur()` | Toma el valor estadístico central. | Eliminar ruido impulsivo ("sal y pimienta"). |

---

## 4. Salida de Ejecución en Consola
![alt text](image.png)
```text
Cargando imagen original (David Bowie - Lista 26)...



1. Aplicando Desenfoque Gaussiano...

Guardada como '1_desenfoque_gaussiano.jpg'.



2. Aplicando Convolucion 2D...

Guardada como '2_convolucion.jpg'.



3. Aplicando Desenfoque de Caja...

Guardada como '3_desenfoque_caja.jpg'.



4. Aplicando Desenfoque de Mediana...

Guardada como '4_desenfoque_mediana.jpg'.



Practica completada! Revisa las 4 imagenes generadas en tu carpeta.
```