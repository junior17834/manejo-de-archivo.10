
#Crea un programa que permita crear, leer y actualizar archivos de texto. 
#El archivo debe tener la siguiente estructura:
#NOMBRE: XXXXX
#MATRÍCULA: XXXXXX
#CORREO: XXXXXX
#TELÉFONO: XXXXXXX
#Crea un menú de opciones con las siguientes opciones:
#crear archivo
#guardar registros
#leer archivo
#nombre (permite escribir un nombre y actualizar lo buscado en el archivo para reemplazarlo con otro valor)
#cerrar


def crear_archivo(archivo):
    with open(archivo, "w") as f:
        f.write("NOMBRE:\nMATRÍCULA:\nCORREO:\nTELÉFONO:\n")
    print("Archivo creado.")

def guardar_registros(archivo):
    nombre = input("Nombre: ")
    matricula = input("Matrícula: ")
    correo = input("Correo: ")
    telefono = input("Teléfono: ")

    with open(archivo, "w") as f:
        f.write(f"NOMBRE: {nombre}\n")
        f.write(f"MATRÍCULA: {matricula}\n")
        f.write(f"CORREO: {correo}\n")
        f.write(f"TELÉFONO: {telefono}\n")

    print("Registros guardados.")

def leer_archivo(archivo):
    print(open(archivo).read())

def actualizar_campo(archivo):
    campo = input("Campo a actualizar (NOMBRE/MATRÍCULA/CORREO/TELÉFONO): ").upper()
    nuevo = input("Nuevo valor: ")

    lineas = open(archivo).readlines()
    with open(archivo, "w") as f:
        for l in lineas:
            f.write(f"{campo}: {nuevo}\n" if l.startswith(campo) else l)

    print("Campo actualizado.")

# Programa principal
archivo = "datos.txt"

while True:
    print("\n--- MENÚ ---")
    print("1. Crear archivo")
    print("2. Guardar registros")
    print("3. Leer archivo")
    print("4. Actualizar campo")
    print("5. Cerrar")

    op = input("Opción: ")

    if op == "1": crear_archivo(archivo)
    elif op == "2": guardar_registros(archivo)
    elif op == "3": leer_archivo(archivo)
    elif op == "4": actualizar_campo(archivo)
    elif op == "5":
        print("Programa cerrado.")
        break
    else:
        print("Opción no válida.")
