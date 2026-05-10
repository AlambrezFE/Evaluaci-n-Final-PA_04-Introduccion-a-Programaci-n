# Elaborado por: Flores Enao Eduardo Andre
# Programa principal (Controlador del Sistema)

#importacion de módulos
import validacion
import calculo
import resultados_print
 
def ejecutar_sistema():
    historial = []
    
    # Bucle principal del programa para que el usuario pueda realizar múltiples cálculos hasta decidir salir
    while True:
        opcion = resultados_print.mostrar_menu()
        
        if opcion in ["1", "2", "3", "4"]:
            # Obtener datos validados
            c1 = validacion.leer_entero_positivo("Capacitor 1: ")
            c2 = validacion.leer_entero_positivo("Capacitor 2: ")
            c3 = validacion.leer_entero_positivo("Capacitor 3: ")
            
            # Procesar según opción para dirigir calculo correspondiente del mod calculo
            if opcion == "1":
                res = calculo.calc_serie(c1, c2, c3)
                tipo = "Serie"
            elif opcion == "2":
                res = calculo.calc_paralelo(c1, c2, c3)
                tipo = "Paralelo"
            elif opcion == "3":
                res = calculo.calc_serie_paralelo(c1, c2, c3)
                tipo = "Mixta (Serie-Paralelo)"
            else:
                res = calculo.calc_paralelo_serie(c1, c2, c3)
                tipo = "Mixta (Paralelo-Serie)"
            
            # Guardar y mostrar
            historial.append({"tipo": tipo, "valor": res})
            resultados_print.mostrar_reporte(tipo, c1, c2, c3, res)
            
        elif opcion == "5":
            resultados_print.mostrar_historial(historial)
            
        elif opcion == "6":
            resultados_print.mostrar_despedida()
            break
        else:
            print("Opción no válida jiji. Intente de nuevo @.\n")

# Codigo para que se ejecute como punto de entrada del programa
if __name__ == "__main__":
    ejecutar_sistema()