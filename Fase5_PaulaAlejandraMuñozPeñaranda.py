# Nombre del estudiante: Paula Alejandra Muñoz Peñaranda
# Grupo: 213022_336
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría Propia
# Problema 4: Videoteca Digital

# Matriz del catálogo de la videoteca
CATALOGO_VIDEOTECA = [
    ["Spider-Man: Sin Camino a Casa", 2021, 8.2, "Ciencia Ficción"],
    ["Avatar", 2009, 7.9, "Ciencia Ficción"],
    ["Rápidos y Furiosos 9", 2021, 6.2, "Acción"],
    ["El Conjuro", 2013, 7.5, "Terror"],
    ["Orgullo y Prejuicio", 2005, 8.5, "Romance"],
    ["Chicas Blancas", 2004, 8.1, "Comedia"],
    ["Harry Potter y la piedra filosofal", 2001, 7.6, "Fantasía"],
    ["Jumanji: En la selva", 2017, 6.9, "Aventura"]
]


def mostrar_catalogo(catalogo):
    """Muestra todos los títulos registrados en la matriz de la videoteca."""
    print("\n================ CATÁLOGO DE LA VIDEOTECA ================")
    for titulo in catalogo:
        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]
        genero = titulo[3]
        print(f"- {nombre} ({anio}) | Calificación: {calificacion}/10 | Género: {genero}")
    print("==========================================================")


def solicitar_calificacion_minima():
    """Solicita y valida que la calificación mínima esté entre 1 y 10."""
    while True:
        try:
            calificacion = float(input("Ingresa la calificación mínima requerida (1 a 10): "))
            if 1 <= calificacion <= 10:
                return calificacion
            else:
                print("Error: La calificación debe estar entre 1 y 10. Intenta nuevamente.")
        except ValueError:
            print("Error: Debes ingresar un valor numérico válido.")


def solicitar_anio_limite():
    """Solicita y valida que el año límite esté entre 1900 y 2026."""
    while True:
        try:
            anio = int(input("Ingresa el año de lanzamiento límite (ej. 2010): "))
            if 1900 <= anio <= 2026:
                return anio
            else:
                print("Error: Ingresa un año válido entre 1900 y 2026.")
        except ValueError:
            print("Error: Debes ingresar un número entero válido.")


def contar_titulos_criterios(catalogo, calificacion_minima, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen simultáneamente con:
    - Calificación mayor o igual a calificacion_minima.
    - Año de lanzamiento mayor o igual a anio_limite.
    """
    contador_cumplen = 0
    titulos_encontrados = []

    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]

        # Se deben cumplir las dos condiciones al tiempo
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador_cumplen = contador_cumplen + 1
            titulos_encontrados.append(titulo)

    return contador_cumplen, titulos_encontrados


def main():
    """Función principal de la ejecución del sistema de la videoteca."""
    print("====== ANÁLISIS DE POPULARIDAD Y ACTUALIDAD ======")
    mostrar_catalogo(CATALOGO_VIDEOTECA)

    # Solicitar criterios al usuario
    print("\n--- Definición de criterios de búsqueda ---")
    limite_calificacion = solicitar_calificacion_minima()
    limite_anio = solicitar_anio_limite()

    # Ejecutar la función de conteo
    total_cumplen, lista_filtrada = contar_titulos_criterios(
        CATALOGO_VIDEOTECA, limite_calificacion, limite_anio
    )

    # Mostrar resultados finales
    print("\n==================== RESULTADOS ====================")
    print(f"Criterios aplicados: Calificación mayor o igual a {limite_calificacion} y Año mayor o igual a {limite_anio}")
    print(f"Total de títulos que cumplen ambos criterios: {total_cumplen}")

    if total_cumplen > 0:
        print("\nTítulos encontrados:")
        for item in lista_filtrada:
            print(f"* {item[0]} ({item[1]}) - Calificación: {item[2]} - Género: {item[3]}")
    else:
        print("\nNingún título del catálogo cumple simultáneamente con ambos criterios.")
    print("====================================================")


# Ejecutar el programa
main()