# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por semana

UMBRAL_HORAS = 40
CANTIDAD_RECURSOS = 4
DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]


def pedir_horas(dia):
    """Pide las horas de un día y repite hasta recibir un numero válido (>= 0)."""
    while True:
        try:
            horas = float(input(f"  Horas del {dia}: "))
            if horas < 0:
                print("  Ingrese un valor mayor o igual a 0.")
            else:
                return horas
        except ValueError:
            print("  Ingrese un valor numérico.")


def llenar_matriz(cantidad):
    """Construye la matriz [Nombre, Lunes, ..., Viernes] con datos del usuario."""
    matriz = []
    for i in range(cantidad):
        nombre = input(f"Nombre del recurso {i + 1}: ")
        fila = [nombre]
        for dia in DIAS:
            fila.append(pedir_horas(dia))
        matriz.append(fila)
    return matriz


def calcular_jornada(recurso):
    """Suma las horas de una fila y retorna (nombre, total, clasificación)."""
    nombre = recurso[0]
    total = 0
    for horas in recurso[1:]:  # se omite el nombre (posición 0)
        total = total + horas

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz e imprime nombre, total y clasificación."""
    print("\nINFORME DE HORAS SEMANALES")
    print("-" * 50)
    print(f"{'Recurso':<12}{'Total horas':<14}{'Clasificación'}")
    print("-" * 50)
    for fila in matriz:
        nombre, total, clasificacion = calcular_jornada(fila)
        print(f"{nombre:<12}{total:<14}{clasificacion}")


def main():
    print(f"Registro de horas de {CANTIDAD_RECURSOS} recursos\n")
    horas_equipo = llenar_matriz(CANTIDAD_RECURSOS)
    mostrar_informe(horas_equipo)


main()
