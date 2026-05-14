import os
import time
from clases.libro_fisico import LibroFisico
from clases.libro_digital import LibroDigital


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def animacion_carga():
    print("Iniciando Sistema de Biblioteca...")
    print()

    print("Cargando", end="")
    for i in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)

    print(" Completado!")
    time.sleep(0.5)
    print("Sistema listo para usar.")
    time.sleep(1)


def animacion_cierre():
    print("Cerrando sistema", end="")
    for i in range(3):
        time.sleep(0.4)
        print(".", end="", flush=True)

    print(" Completado!")
    time.sleep(0.5)


def mostrar_menu():
    limpiar_pantalla()
    print("=" * 50)
    print("         SISTEMA DE BIBLIOTECA")
    print("=" * 50)
    print()
    print("1. Registrar Libro Físico")
    print("2. Registrar Libro Digital")
    print("3. Prestar Material")
    print("4. Devolver Material")
    print("5. Mostrar Materiales")
    print("6. Salir del Sistema")
    print()
    print("-" * 50)


def buscar_material(lista, codigo):
    for material in lista:
        if material.get_codigo() == codigo:
            return material
    return None


def registrar_libro_fisico(materiales):
    print("\n--- REGISTRO DE LIBRO FÍSICO ---")

    titulo = input("Titulo: ").strip()
    if not titulo:
        print("Error: El titulo no puede estar vacio.")
        input("Presione Enter para continuar...")
        return

    autor = input("Autor: ").strip()
    if not autor:
        print("Error: El autor no puede estar vacio.")
        input("Presione Enter para continuar...")
        return

    ejemplar = input("Numero de ejemplar: ").strip()
    if not ejemplar:
        print("Error: El numero de ejemplar no puede estar vacio.")
        input("Presione Enter para continuar...")
        return

    libro = LibroFisico(titulo, autor, ejemplar)
    materiales.append(libro)

    print(f"\nLibro fisico registrado exitosamente.")
    print(f"Codigo asignado: {libro.get_codigo()}")
    input("Presione Enter para continuar...")


def registrar_libro_digital(materiales):
    print("\n--- REGISTRO DE LIBRO DIGITAL ---")

    titulo = input("Titulo: ").strip()
    if not titulo:
        print("Error: El titulo no puede estar vacio.")
        input("Presione Enter para continuar...")
        return

    autor = input("Autor: ").strip()
    if not autor:
        print("Error: El autor no puede estar vacio.")
        input("Presione Enter para continuar...")
        return

    tamano = input("Tamaño del archivo (MB): ").strip()
    if not tamano:
        print("Error: El tamaño del archivo no puede estar vacio.")
        input("Presione Enter para continuar...")
        return

    try:
        float(tamano)
    except ValueError:
        print("Error: El tamaño debe ser un numero valido.")
        input("Presione Enter para continuar...")
        return

    libro = LibroDigital(titulo, autor, tamano)
    materiales.append(libro)

    print(f"\nLibro digital registrado exitosamente.")
    print(f"Codigo asignado: {libro.get_codigo()}")
    input("Presione Enter para continuar...")


def prestar_material(materiales):
    print("\n--- PRESTAMO DE MATERIAL ---")

    if not materiales:
        print("No hay materiales registrados en el sistema.")
        input("Presione Enter para continuar...")
        return

    codigo = input("Ingrese el codigo del material: ").strip()
    if not codigo:
        print("Error: Debe ingresar un codigo valido.")
        input("Presione Enter para continuar...")
        return

    material = buscar_material(materiales, codigo)
    if material:
        if material.is_prestado():
            print(
                f"Lo siento, el material '{material.get_titulo()}' ya fue prestado!")
        else:
            material.prestar()
            print(f"Material '{material.get_titulo()}' prestado exitosamente.")
    else:
        print("Material no encontrado.")

    input("Presione Enter para continuar...")


def devolver_material(materiales):
    print("\n--- DEVOLUCION DE MATERIAL ---")

    if not materiales:
        print("No hay materiales registrados en el sistema.")
        input("Presione Enter para continuar...")
        return

    codigo = input("Ingrese el codigo del material: ").strip()
    if not codigo:
        print("Error: Debe ingresar un codigo valido.")
        input("Presione Enter para continuar...")
        return

    material = buscar_material(materiales, codigo)
    if material:
        if not material.is_prestado():
            print(f"El material '{material.get_titulo()}' no estaba prestado.")
        else:
            material.devolver()
            print(f"Material '{material.get_titulo()}' devuelto exitosamente.")
    else:
        print("Material no encontrado.")

    input("Presione Enter para continuar...")


def mostrar_materiales(materiales):
    print("\n--- INVENTARIO DE MATERIALES ---")

    if not materiales:
        print("No hay materiales registrados en el sistema.")
        print("Agregue libros fisicos o digitales para comenzar.")
    else:
        print(f"Total de materiales: {len(materiales)}")
        print("-" * 60)

        for i, material in enumerate(materiales, 1):
            print(f"\nMaterial #{i}:")
            material.mostrar_info()
            print("-" * 40)

    input("Presione Enter para continuar...")


def salir_sistema():
    limpiar_pantalla()
    print("=" * 50)
    print("     Gracias por usar el Sistema de Biblioteca")
    print("=" * 50)
    print()
    animacion_cierre()
    return False


def menu(opcion, materiales):
    opcion_str = str(opcion).strip()

    match opcion_str:
        case "1":
            registrar_libro_fisico(materiales)

        case "2":
            registrar_libro_digital(materiales)

        case "3":
            prestar_material(materiales)

        case "4":
            devolver_material(materiales)

        case "5":
            mostrar_materiales(materiales)

        case "6":
            return salir_sistema()

        case _:
            print("\nError: Opcion invalida. Seleccione una opcion del 1 al 6.")
            input("Presione Enter para continuar...")

    return True
