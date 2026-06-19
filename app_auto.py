import os
import modulo_auto as ma

# ------------ variables --------------------------
opcion = ""  # Selección del usuario

# ----- Código Principal -------------------------
while True:
    os.system("cls")
    opcion = str(input("""
    --------- MENÚ ---------
    0. Cargar data test (datos para testing)
    1. Crear registro auto
    2. Listar autos
    3. Buscar por marca
    4. Buscar por rango de precio
    5. Eliminar auto
    6. Salir
    \n Elija opción:   """)).strip()

    match (opcion):

        case "0":
            os.system("cls")
            ma.cargar_data_test()
            os.system("pause")

        case "1":
            os.system("cls")
            ma.agregar_auto()  #--> se llama a la transacción
            os.system("pause")

        case "2":
            os.system("cls")
            ma.listar_autos()
            os.system("pause")

        case "3":
            os.system("cls")
            ma.buscar_por_marca()
            os.system("pause")

        case "4":
            os.system("cls")
            ma.buscar_por_rango_precio()
            os.system("pause")

        case "5":
            os.system("cls")
            ma.eliminar_auto()
            os.system("pause")

        case "6":
            print("...saliendo de la app")
            break

        case _:
            print("Error opción NO VALIDA!!!")
            os.system("pause")
