from utils.menu import mostrar_menu, menu, animacion_carga


def main():
    animacion_carga()

    materiales = []

    continuar = True
    while continuar:
        try:
            mostrar_menu()
            opcion = input("\nSeleccione una opcion (1-6): ")
            continuar = menu(opcion, materiales)

        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario.")
            break
        except Exception as e:
            print(f"\nError inesperado: {str(e)}")
            input("Presione Enter para continuar...")


if __name__ == "__main__":
    main()
