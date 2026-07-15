#Constantes para las opciones 
OPCION_CALCULO = 1
OPCION_HISTORIAL = 2
OPCION_BUSCAR = 3
OPCION_SALIR = 4

historial_sesion = []

#funcion para calcular cuanto se debe de pagar por cada prestamo 
def costo_total(dias):
    if dias == 1:
        return 50
    else: 
        return 2 * costo_total(dias - 1)
    
#procedimiento para el menu 
def mostrar_menu():
    print("--- Menú principal ---")
    print("1. Calcular cuanto se debe pagar")
    print("2. Mostrar historial de la sesion")
    print("3. Buscar en el historial")
    print("4. Salir")

def hacer_busqueda(nombre_herramienta):
    if nombre_herramienta == nombre_herramienta:
        print("La herramienta ya ha sido prestada")
    else:
        print("La herramienta sigue disponible")


#Procedimiento para mostrar el historial
def mostrar_historial():
    print("=== Historial de la sesión ===")
    
    if len(historial_sesion) == 0: #LEN: obtiene la cantidad de elementos de la lista historial_sesion
        print("No hay operaciones registradas aún.")


    # Encabezado de la tabla con títulos alineados
    print("Nombre\t\tHerramienta\tDias\t\tTotal") #\t sirve para dejar 4 espacios horizontales 
    print("-" * 60)
    
    #Inicialización de contadores 
    contador_prestamos = 0
    
    # Recorremos la lista
    for registro_actual in historial_sesion:
        # Imprimimos los datos buscando las etiquetas dentro de 'registro_actual'
        print(f"{registro_actual['nombre']}\t\t{registro_actual['herramienta']}\t\t{registro_actual['dias']}\t\t{registro_actual['total']}")
        
        contador_prestamos = contador_prestamos + 1
    

    print("-" * 60)
    
    # Resumen final en pantalla
    print(f"total de herramientas prestadas: {contador_prestamos}")

#Condicion para evaluar que opcion se elige en el menu
print("Ferreteria don Juan")

while True:
    mostrar_menu()
    opcion = int(input("elige una opcion: "))
    
    if opcion == OPCION_CALCULO: 
        nombre = input("Porfavor ingrese su nombre: ")
        herramienta = input("Ingrese la herramienta que se le fue prestada: ")
        dias = int(input("¿Cuantos dias se le presto?: "))
        
        if dias <= 0:
            print("Ingrese una cantidad valida: ")
        else: 
            resultado = costo_total(dias)
            print(f"EL TOTAL QUE DEBE PAGAR ES: ${resultado}")

            historial_sesion.append({
                "nombre": nombre,
                "herramienta": herramienta,
                "dias": dias,
                "total": resultado
            })

    elif opcion == OPCION_HISTORIAL:
        mostrar_historial()

    elif opcion == OPCION_BUSCAR:
        nombre_herramienta = input("Que herramienta quieres buscar?: ")
        disponible = hacer_busqueda(nombre_herramienta)


    elif opcion == OPCION_SALIR:
        print("Gracias por su visita, hasta pronto.")
        break
    else: 
        print("Error: opcion no valida")



