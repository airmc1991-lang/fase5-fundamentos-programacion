"""
Fase 5 - Evaluación final
Problema 05: Análisis semanal de horas trabajadas y jornada laboral.
Autor: Andersson Mendoza
"""

LIMITE_HORAS_ESTANDAR = 40.0
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def procesar_matriz_recursos(matriz_horas: list[list]) -> list[dict]:
    """
    Recibe una matriz donde cada fila contiene:
    [nombre_recurso, horas_lunes, horas_martes, horas_miercoles, horas_jueves, horas_viernes]
    Calcula el total semanal y clasifica como 'Horario estándar' (<= 40) o 'Sobretiempo' (> 40).
    """
    reporte = []

    for fila in matriz_horas:
        recurso = str(fila[0]).strip()
        horas_dias = [float(h) for h in fila[1:6]]
        total_horas = sum(horas_dias)

        if total_horas > LIMITE_HORAS_ESTANDAR:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        reporte.append({
            "recurso": recurso,
            "horas_dias": horas_dias,
            "total_horas": total_horas,
            "clasificacion": clasificacion,
        })

    return reporte


def mostrar_reporte(reporte: list[dict]) -> None:
    """Imprime en consola el reporte semanal completo de cada recurso."""
    print("=" * 72)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS Y JORNADA LABORAL")
    print(f"Jornada estándar de referencia: {LIMITE_HORAS_ESTANDAR:.1f} horas semanales")
    print("=" * 72)

    for item in reporte:
        detalle_dias = ", ".join(
            f"{dia}: {horas:g}h" for dia, horas in zip(DIAS_SEMANA, item["horas_dias"])
        )
        print(f"Recurso      : {item['recurso']}")
        print(f"Detalle días : {detalle_dias}")
        print(f"Total horas  : {item['total_horas']:.1f}h")
        print(f"Jornada      : {item['clasificacion']}")
        print("-" * 72)


def main() -> None:
    """Ejecuta el flujo principal con la matriz de 4 recursos."""
    matriz_recursos = [
        ["Camila Rojas", 8, 8, 8, 8, 8],
        ["Mateo Suárez", 9, 8.5, 9, 8, 8.5],
        ["Valeria Pinto", 7, 8, 7.5, 8, 7],
        ["Diego Navarro", 8, 9, 8, 9, 7.5],
    ]

    reporte = procesar_matriz_recursos(matriz_recursos)
    mostrar_reporte(reporte)


if __name__ == "__main__":
    main()


