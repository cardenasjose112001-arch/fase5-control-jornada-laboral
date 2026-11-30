# ==============================================================================
# UNAD - Fundamentos de Programacion
# Evaluacion Final POA - Fase 5
# Problema 5: Control de Jornada Laboral
# ==============================================================================


def calcular_y_clasificar_jornada(horas_semanales):
    """
    Suma las horas diarias de un recurso y clasifica su jornada laboral.

    - Sobretiempo: Total de horas > 40
    - Horario estandar: Total de horas <= 40
    """
    total_horas = sum(horas_semanales)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


def generar_reporte_jornada(matriz_recursos):
    """
    Procesa la matriz de recursos e imprime el reporte de jornada semanal.
    """
    print("=" * 65)
    print(" REPORTE DE CONTROL DE JORNADA LABORAL SEMANAL")
    print("=" * 65)
    print(f"{'Recurso':<15} | {'Total Horas':<12} | {'Clasificacion de Jornada'}")
    print("-" * 65)

    for recurso in matriz_recursos:
        nombre = recurso[0]
        horas_diarias = recurso[1:]  # Horas de lunes a viernes

        total_horas, clasificacion = calcular_y_clasificar_jornada(
            horas_diarias
        )

        print(
            f"{nombre:<15} | {total_horas:<12.1f} | {clasificacion}"
        )

    print("=" * 65)


def main():
    matriz_equipo = [
        # [Nombre, lunes, martes, miercoles, jueves, viernes]
        ["Ana Gomez", 8.0, 8.0, 9.0, 8.5, 8.0],       # 41.5: Sobretiempo
        ["Carlos Perez", 8.0, 7.5, 8.0, 8.0, 8.0],    # 39.5: Horario estandar
        ["Maria Rodriguez", 9.0, 9.0, 9.0, 8.5, 8.0], # 43.5: Sobretiempo
        ["Jorge Martinez", 8.0, 8.0, 8.0, 8.0, 8.0],  # 40.0: Horario estandar
    ]

    generar_reporte_jornada(matriz_equipo)


if __name__ == "__main__":
    main()
