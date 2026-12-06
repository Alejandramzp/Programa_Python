![Portada - Catálogo de Videoteca Digital](https://i.imgur.com/1W4q8OU.png)

# 🎬 Fase 5 - Evaluación Final POA: Catálogo de Videoteca Digital

**Estudiante:** Paula Alejandra Muñoz Peñaranda  
**Grupo:** 213022_336  
**Curso:** Fundamentos de Programación (213022)  
**Programa:** Ingeniería de Sistemas – UNAD  

## 📝 Descripción del problema (Problema 4)
Una videoteca digital almacena información de su catálogo en una matriz con el formato `[Título, Año de lanzamiento, Calificación (1 a 10), Género]`. El programa permite identificar y contar cuántos títulos cumplen simultáneamente con dos criterios de popularidad y actualidad:
- Calificación mayor o igual a un umbral definido por el usuario.
- Año de lanzamiento mayor o igual a un año límite establecido.

## ⚙️ Estructura de la solución
- **Matriz de datos:** `CATALOGO_VIDEOTECA` con 8 películas de diferentes géneros.
- **Funciones modulares:**
  - `mostrar_catalogo()`: Muestra el listado completo de películas.
  - `solicitar_calificacion_minima()` y `solicitar_anio_limite()`: Validan que los datos ingresados sean numéricos y estén dentro de un rango válido.
  - `contar_titulos_criterios()`: Recorre la matriz y cuenta los títulos que cumplen ambas condiciones.
  - `main()`: Ejecuta las funciones necesarias y muestra el reporte final en consola.

## 🚀 Cómo ejecutar el programa
1. Descarga o clona este repositorio.
2. Abre el archivo `Fase5_PaulaAlejandraMuñozPeñaranda.py`.
3. Ejecuta el programa desde tu entorno de desarrollo.
4. Ingresa los valores solicitados por el programa.
5. Verifica los resultados y el conteo final de películas.
