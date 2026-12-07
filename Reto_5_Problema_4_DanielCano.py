"""
Nombre del estudiante: Daniel Ricardo Cano Fagua
Grupo: 213022_481
Programa: Ingeniería de Telecomunicaciones
Código Fuente: autoría propia
Fase 5 - Evaluación Final POA
Problema 4: Videoteca digital - Conteo de títulos por popularidad y actualidad.
Formato de cada fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
"""


def contar_titulos_destacados(
    catalogo: list[list],
    calificacion_minima: float,
    anio_limite: int,
) -> tuple[int, list[str]]:
    """
    Cuenta cuántos títulos cumplen simultáneamente con:
    - Calificación >= calificación mínima definida
    - Año de lanzamiento >= año límite establecido
    Retorna el total y la lista de títulos que cumplen.
    """
    contador = 0
    titulos_cumplen = []

    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            titulos_cumplen.append(titulo)

    return contador, titulos_cumplen


def mostrar_catalogo(catalogo: list[list]) -> None:
    print("=== CATÁLOGO DE LA VIDEOTECA DIGITAL ===")
    for idx, item in enumerate(catalogo, start=1):
        titulo, anio, calificacion, genero = item
        print(f"{idx}. {titulo} ({anio}) | Calificación: {calificacion}/10 | Género: {genero}")
    print("-" * 50)


def main() -> None:
    # Matriz con al menos 7 títulos
    catalogo_videoteca = [
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Dune: Parte Dos", 2024, 8.5, "Ciencia Ficción"],
        ["Spider-Man: A Través del Spider-Verso", 2023, 8.6, "Animación"],
        ["La Llegada", 2016, 7.9, "Misterio"],
        ["Oppenheimer", 2023, 8.3, "Drama"],
        ["Una Película Genérica", 2018, 6.2, "Comedia"],
        ["Crónica de Medianoche", 2025, 9.0, "Suspenso"],
    ]

    # Criterios configurables (puedes ajustarlos o pedirlos por consola)
    umbral_calificacion = 8.0
    anio_minimo = 2020

    mostrar_catalogo(catalogo_videoteca)

    total_cumplen, seleccionados = contar_titulos_destacados(
        catalogo_videoteca,
        umbral_calificacion,
        anio_minimo,
    )

    print(
        f"Criterios aplicados -> Calificación >= {umbral_calificacion} "
        f"y Año >= {anio_minimo}"
    )
    print(f"Total de títulos que cumplen ambos criterios: {total_cumplen}")

    if seleccionados:
        print("Títulos que cumplen:", ", ".join(seleccionados))


if __name__ == "__main__":
    main()
