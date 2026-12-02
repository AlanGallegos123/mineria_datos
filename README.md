# Análisis Automatizado de la Satisfacción de Clientes en Amazon mediante Minería de Datos

**Universidad Privada Franz Tamayo — Minería de Datos — 2026**
**Docente:** Enrique Alejandro Laurel Cossio

**Integrantes**
- Univ. Said Eduardo Lazarte Vasquez
- Univ. Ario Mauricio Chacon Orosco
- Univ. Adrian Alejandro Chavez Zambrana
- Univ. Simón Hakim Parrado Romero
- Univ. Alan Brian Gallegos
- Univ. Ramiro Alex Ramirez Choque

## Objetivo

Clasificar automáticamente reseñas de productos de Amazon (en español) como **Negativa, Neutral o Positiva**, identificar qué problemas bajan la calificación y segmentar los tipos de reseña, siguiendo la metodología **CRISP-DM**.

## Estructura del repositorio

```
data/
  reseñas.html.gz              Datos originales (reseñas.html comprimido, 200.000 reseñas)
  resenas.csv.gz               Tabla extraída del HTML (generada por el notebook 00)
  resenas_preparadas.csv.gz    Datos limpios, variables y partición 80/20 (generada por el notebook 02)
  futbol.png                   Imagen de fútbol para K-Means con imágenes (generada por el notebook 09)
notebooks/
  00_extraccion_datos.ipynb                 Extrae id, estrellas y comentario del HTML
  01_comprension_negocio_y_EDA.ipynb        Objetivo, métrica principal y las 5 preguntas del EDA
  02_preparacion_datos.ipynb                Limpieza, variable objetivo, variables y partición
  03_regresion_logistica.ipynb              Modelo supervisado: regresión logística (3 clases)
  04_arbol_decision_clasificacion.ipynb     Modelo supervisado: árbol de decisión (3 clases)
  05_regresion_estrellas_y_mejora.ipynb     Regresión lineal OLS y árbol de regresión + escenario de mejora
  06_kmeans_segmentacion_resenas.ipynb      Modelo no supervisado: K-Means (6 grupos)
  07_evaluacion_final.ipynb                 Comparación con los criterios de éxito y siguientes pasos
  08_evaluacion_grupal_10_preguntas.ipynb   Respuestas a las 10 preguntas de la evaluación grupal + uso de IA
  09_kmeans_imagen_futbol.ipynb             K-Means con imágenes: restauración de una imagen de fútbol
outputs/                       Métricas de los notebooks 03 a 06 (las usan el 07 y el 08) e imágenes del 09 (kmeans_imagen/)
requirements.txt               Librerías necesarias
```

## Cómo ejecutar

1. Instalar las librerías (una sola vez):
   ```bash
   pip install -r requirements.txt
   ```
2. Abrir la carpeta `notebooks/` en Jupyter o VS Code.
3. Ejecutar los notebooks **en orden, del 00 al 09** (en cada uno: *Restart & Run All*). Los notebooks 00 y 02 vuelven a generar los archivos de `data/`, y los notebooks 03 a 06 generan las métricas de `outputs/` que usan el 07 y el 08. El 09 es independiente y puede ejecutarse en cualquier momento.

Todos los resultados usan semillas fijas (`random_state=777` para la partición y los modelos supervisados, y `random_state=42` para K-Means), así que se obtienen los mismos números en cada ejecución.

## Relación con CRISP-DM

| Fase CRISP-DM | Notebook |
|---|---|
| 1. Comprensión del negocio | 01 |
| 2. Comprensión de los datos | 00, 01 |
| 3. Preparación de los datos | 02 |
| 4. Modelado supervisado | 03, 04, 05 |
| 4. Modelado no supervisado | 06, 09 |
| 5. Evaluación | 03 a 08 |
| 6. Despliegue (propuesta) | 05, 07 |

## Relación con el repositorio de la materia (MINERIA_DATOS_2026_2)

| Archivo de la materia | Dónde se aplica en este proyecto |
|---|---|
| h2_03_entendimiento_datos | 01 |
| h2_04_comprension_negocio_eda | 01 |
| h2_05_EDA (las 5 preguntas) y rúbrica oral | 01 |
| h3_01_Regresion_Logistica | 03 |
| h3_02_Arboles_de_decisión_clasificacion | 04 |
| h3_03_ejemplo_entrega_tarea | Formato de todos los notebooks |
| h3_03_evaluacion1_grupal (10 preguntas) | 08 |
| h3_04 y h3_3_Arboles_de_decisión_regresion | 05 |
| h3_4_Regresion_Lineal_v2 (incluye supuestos) | 05 |
| h4_1_kmeans_ifood | 06 |
| h4_2_kmeans_imagen_restauracion (v1 y v2) | 09 (con una imagen de fútbol) |
| h4_3_Data Storytelling y Gestalt | Todos los gráficos |
| h5_guia_github | Flujo de ramas (abajo) |
| evaluacion2_practica_hito3 | Examen individual con datos de clase (no forma parte del proyecto) |

Los gráficos aplican **Data Storytelling y principios de Gestalt**: el título de cada gráfico dice el hallazgo, el color se usa solo para destacar el dato clave y el resto va en gris.

## Resultados principales (conjunto de prueba, 39.946 reseñas)

| Modelo | Accuracy | F1 macro |
|---|---|---|
| Línea base (siempre "Negativa") | 0,600 | 0,250 |
| Regresión logística (10 variables) | 0,607 | 0,515 |
| Árbol de decisión (10 variables + 300 palabras) | 0,666 | 0,588 |
| **Regresión logística (TF-IDF)** | **0,760** | **0,687** |

- Regresión de estrellas: el árbol de regresión obtiene RMSE ≈ 0,81 y R² ≈ 0,51 (línea base: RMSE 1,17).
- K-Means: 6 tipos de reseña, Silhouette ≈ 0,28.
- K-Means con imágenes: con K = 8 colores, el ruido en una zona pareja de la cancha baja alrededor de 65 %.
- Escenario de mejora (**meta, no resultado**): si las reseñas con defectos, devoluciones o problemas de envío subieran un nivel, el promedio pasaría de 2,20 a 2,42 estrellas.

## Flujo de trabajo con Git

- `main`: versión final y estable (se actualiza solo por Pull Request desde `develop`).
- `develop`: integración del equipo.
- `feat/...`: una rama por tarea (por ejemplo, `feat/eda`, `feat/logistica`, `feat/clustering`), que se une a `develop` por Pull Request.
