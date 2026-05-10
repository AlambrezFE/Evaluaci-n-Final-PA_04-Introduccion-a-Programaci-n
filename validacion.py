# Elaborado por: Flores Enao Eduardo Andre
# Módulo para la validación de integridad de datos
 
def leer_entero_positivo(mensaje):
    """Valida la entrada usando manejo de excepciones (try-except)."""
    while True:
        # El método strip se utiliza para eliminar espacios en blanco al inicio y al final de la entrada del usuario
        entrada = input(mensaje).strip()
        
        if not entrada:
            print("Error: El campo no puede estar vacío.")
            continue
            
        try:
            valor = int(entrada)
            if valor <= 0:
                print("Error: El valor debe ser un entero mayor a cero.")
            else:
                return valor
        except ValueError:
            print("Error: Entrada no válida. Debe ingresar un número entero.")