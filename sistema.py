# sistema.py (MASTER)

def mostrar_menu():
    print("=== Sistema de Reservas de Tenis ===")
    print("1. Registrar reserva simple")
    print("2. Cancelar reserva simple")
    print("3. Mostrar reservas")
    print("4. Salir")

def registrar_reserva():
    print("Registrando reserva (MASTER)...")
    nombre = input("Nombre del jugador: ")
    hora = input("Hora: ")
    print(f"Reserva registrada: {nombre} a las {hora}")

def cancelar_reserva():
    print("Cancelando reserva (MASTER)...")
    nombre = input("Nombre del jugador: ")
    print(f"Reserva de {nombre} cancelada")

def mostrar_reservas():
    print("Reservas actuales (MASTER):")
    print("No hay reservas (archivo MASTER)")

def main():
    while True:
        mostrar_menu()
        opcion = input("Opción: ")
        if opcion == "1":
            registrar_reserva()
        elif opcion == "2":
            cancelar_reserva()
        elif opcion == "3":
            mostrar_reservas()
        elif opcion == "4":
            print("Saliendo del sistema MASTER...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
