"""
Fase 5 - Evaluación Final POA
Fundamentos de Programación (213022) - UNAD
Problema 5: Cálculo de horas semanales y clasificación de jornada laboral.
"""


def calcular_total_y_clasificacion(horas_diarias: list[float], umbral: float = 40.0) -> tuple[float, str]:
    """
    Calcula el total de horas trabajadas en la semana a partir de una lista
    de valores numéricos (lunes a viernes) y clasifica la jornada laboral.
    """
    total_horas = 0.0
    for hora in horas_diarias:
        total_horas += hora

    if total_horas > umbral:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def procesar_matriz_recursos(matriz_horas: list[list]) -> list[dict]:
    """
    Recorre la matriz de recursos y genera un reporte con el nombre,
    el total de horas semanales y la clasificación de jornada de cada uno.
    """
    reporte = []
    for fila in matriz_horas:
        nombre_recurso = fila[0]
        horas_semana = fila[1:]
        total_horas, clasificacion = calcular_total_y_clasificacion(horas_semana)
        reporte.append({
            "recurso": nombre_recurso,
            "total_horas": total_horas,
            "clasificacion": clasificacion
        })
    return reporte


def mostrar_reporte(reporte: list[dict]) -> None:
    """Imprime en consola los resultados del análisis semanal por recurso."""
    print("=" * 62)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS Y JORNADA LABORAL")
    print("=" * 62)
    for item in reporte:
        print(
            f"Recurso: {item['recurso']:<18} | "
            f"Total horas: {item['total_horas']:>5.1f} | "
            f"Jornada: {item['clasificacion']}"
        )
    print("=" * 62)


def main() -> None:
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_recursos = [
        ["Camila Rojas", 8, 8, 8, 8, 8],       # 40.0 -> Horario estándar
        ["Mateo Suárez", 9, 8.5, 9, 8, 8.5],   # 43.0 -> Sobretiempo
        ["Valeria Pinto", 7, 8, 7.5, 8, 7],    # 37.5 -> Horario estándar
        ["Diego Navarro", 8, 9, 8, 9, 7.5],    # 41.5 -> Sobretiempo
    ]

    reporte = procesar_matriz_recursos(matriz_recursos)
    mostrar_reporte(reporte)


if _name_ == "_main_":
    main()