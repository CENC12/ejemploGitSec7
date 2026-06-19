import os 

os.system("cls")

inventario =[]


def mostrar_menu():
    print('''
-----------------------------
    SISTEMA DE INVENTARIO
-----------------------------

1. Registrar producto
2. Buscar producto
3. Eliminar producto
4. Actualizar disponibilidad
5. Ver inventario 
6. Salir
------------------------------
Elija opción: 
''')
def leer_opcion():
    while True:
        try: 
            op=int(input("Elija opción: "))
            if 1 <= op <= 6:
                return op
            else:
                print("ERROR, Opción Invalida Número de 1 a 6 ")
        except:
            print("ERROR, Tiene que ser un número positivo!!!")

def obtener_nombre_valido():
    while True:
        nombre = input("ingrese el nombre del producto: ")
        if nombre.strip() == "":
            print("El Nombre No Puede Ser Vacio!!!!")
        else: 
            return nombre
def obtener_precio_valido():
        while True:
            try:
                precio = float(input("ingrese el precio: "))
                if precio <= 0:
                    print("ERROR, DEBE SER MAYOR A CERO!!!!")
                else: 
                    return precio
            except:
                print("ERROR, INGRESE NUMERO ENTERO POSITIVO!!!!!")
def obtener_cantidad_valida():
    while True:
            try:
                cantidad = int(input("ingrese la cantidad: "))
                if cantidad <= 0:
                    print("ERROR, CANTIDAD DEBE SER MAYOR A CERO!!!!")
                else: 
                    return cantidad
            except:
                print("ERROR, INGRESE CANTIDAD EN NUMERO ENTERO POSITIVO!!!!!")
def tiene_stock(cantidad):
    if cantidad > 0:
        return True
    else:
        return False
    
def obtener_producto():
    os.system("cls")
    print("INGRESAR PRODUCTO")
while True:
    os.system("cls")
    
    mostrar_menu()
    op = leer_opcion()
    
    if leer_opcion == 1:
        os.system("cls")
        input("opción 1")
    elif leer_opcion == 2: 
        os.system("")
        pass
    elif leer_opcion == 3:
        os.system("cls")
        pass
    elif leer_opcion == 4:
        os.system("cls")
        pass
    elif leer_opcion == 5:
        os.system("cls")
        pass
    elif leer_opcion == 6:
        pass