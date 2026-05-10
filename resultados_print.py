# Elaborado por: Flores Enao Eduardo Andre
# Módulo especializado en salidas por terminal (Interfaz de Usuario)


# muestra el menú de opciones al usuario y retorna la opción seleccionada
def mostrar_menu():
    print("===== SISTEMA DE REDES CAPACITIVAS =====")
    print("1. Capacitores en Serie")
    print("2. Capacitores en Paralelo")
    print("3. Mixta (Serie -> Paralelo)")
    print("4. Mixta (Paralelo -> Serie)")
    print("5. Ver Historial")
    print("6. Salir")
    return input("Seleccione opción: ")


# muestra el reporte técnico con los datos ingresados y el resultado calculado
def mostrar_reporte(tipo, c1, c2, c3, resultado):
    print("\n==============================================")
    print("        REPORTE TÉCNICO DE RED CAPACITIVA")
    print("==============================================")
    print(f"Configuración:      [{tipo}]")
    print(f"Capacitor 1:        [{c1}] F")
    print(f"Capacitor 2:        [{c2}] F")
    print(f"Capacitor 3:        [{c3}] F")
    print("----------------------------------------------")
    print(f"CAPACITANCIA EQUIVALENTE: [{resultado:.2f}] F")
    print("==============================================\n")

#muestra el historial de cálculos realizados por el usuario
def mostrar_historial(historial):
    print("\n===== HISTORIAL =====")
    if not historial:
        print("No hay registros en el historial.")
    else:
        # El bucle for con enumerate permite mostrar un índice junto con cada registro del historial
        for i, reg in enumerate(historial, 1):
            """
            las variables 'i', 'reg['tipo']' y 'reg['valor']' 
            se formatean para mostrar el número de registro, 
            el tipo de configuración y el valor de capacitancia 
            equivalente con dos decimales.
            """
            print(f"{i}. {reg['tipo']:20} -> {reg['valor']:10.2f} F")
    print("")

#muestra un mensaje de despedida 
def mostrar_despedida():
    print("\n------------------------------")
    print("Programa finalizado...")
    print("------------------------------")
    print("Elaborado por:")
    print("* FEEA")
    print("------------------------------")