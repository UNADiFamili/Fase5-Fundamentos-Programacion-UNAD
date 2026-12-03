# ==============================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022) - Grupo: 213022A_2204
# Fase 5 - Evaluación Final POA
# Estudiante: Steven Andres Ramirez Guzman
# Problema 5: Cálculo de horas trabajadas y clasificación de jornada laboral
# ==============================================================================


def evaluar_jornada(fila_recurso):
  """Recibe la fila de un recurso: [Nombre, Lun, Mar, Mie, Jue, Vie].

  Calcula el total de horas semanales y clasifica su jornada laboral.
  """
  total_horas = 0
  # Recorremos desde la posición 1 hasta la 5 (las horas de Lunes a Viernes)
  for i in range(1, len(fila_recurso)):
    total_horas += fila_recurso[i]

  # Si supera las 40 horas semanales es Sobretiempo; de lo contrario, Horario estándar
  if total_horas > 40:
    clasificacion = "Sobretiempo"
  else:
    clasificacion = "Horario estándar"

  return total_horas, clasificacion


def mostrar_reporte_semanal(matriz_equipo):
  """Recorre la matriz del equipo y muestra el resultado de cada recurso."""
  print("=================================================================")
  print("         REPORTE SEMANAL DE HORAS TRABAJADAS POR EQUIPO          ")
  print("=================================================================")
  print(f"{'Recurso':<20} | {'Total Horas':<12} | {'Clasificación'}")
  print("-" * 65)

  for recurso in matriz_equipo:
    nombre = recurso[0]
    horas_totales, estado_jornada = evaluar_jornada(recurso)
    print(f"{nombre:<20} | {horas_totales:<12} | {estado_jornada}")

  print("=================================================================")


def main():
  # Matriz inicial con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
  equipo_trabajo = [
      ["Carlos Mendoza", 8, 8, 8, 8, 8],  # Total: 40 -> Horario estándar
      ["Laura Gómez", 9, 9, 8, 9, 8],  # Total: 43 -> Sobretiempo
      ["Andrés Torres", 7, 8, 7, 8, 7],  # Total: 37 -> Horario estándar
      ["Sofía Vargas", 8, 10, 9, 8, 9],  # Total: 44 -> Sobretiempo
  ]

  mostrar_reporte_semanal(equipo_trabajo)


if __name__ == "__main__":
  main()
