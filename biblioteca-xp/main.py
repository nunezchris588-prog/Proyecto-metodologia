from biblioteca import Biblioteca


def menu():
    print("\n1. Agregar libro")
    print("2. Prestar libro")
    print("3. Devolver libro")
    print("4. Ver préstamos pendientes")
    print("5. Salir")
    return input("Elige una opción: ")


def main():
    b = Biblioteca()
    while True:
        opcion = menu()
        try:
            if opcion == "1":
                codigo = input("Código: ")
                titulo = input("Título: ")
                b.agregar_libro(codigo, titulo)
                print("Libro agregado.")
            elif opcion == "2":
                codigo = input("Código: ")
                persona = input("Nombre de quien lo lleva: ")
                b.prestar(codigo, persona)
                print("Préstamo registrado.")
            elif opcion == "3":
                b.devolver(input("Código: "))
                print("Libro devuelto.")
            elif opcion == "4":
                pendientes = b.listar_prestamos()
                if not pendientes:
                    print("No hay préstamos pendientes.")
                for codigo, titulo, persona in pendientes:
                    print(f"{codigo} - {titulo} (prestado a {persona})")
            elif opcion == "5":
                break
            else:
                print("Opción no válida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()