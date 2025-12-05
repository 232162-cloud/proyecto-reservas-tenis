"print('Sistema de Reservas de Canchas de Tenis')" 
# sistema.py (JHOJAN)

def mostrar_menu():
    print("=== Sistema PRO de Reservas ===")
    print("A. Crear reserva avanzada")
    print("B. Modificar reserva PRO")
    print("C. Historial")
    print("D. Salir")

def crear_reserva():
    print("Creando reserva AVANZADA (JHOJAN)...")
    jugador = input("Jugador: ")
    cancha = input("Cancha: ")
    hora = input("Hora: ")
    print(f"Reserva PRO creada: {jugador} - Cancha {cancha} - {hora}")

def modificar_reserva():
    print("Modificando reserva (JHOJAN)...")
    jugador = input("Jugador: ")
    nueva_hora = input("Nueva hora: ")
    print(f"Reserva actualizada: {jugador} ahora jugará a las {nueva_hora}")

def historial():
    print("Mostrando historial (versión avanzada)...")
    print("Historial no disponible (JHOJAN)")

def main():
    while True:
        mostrar_menu()
        opcion = input("Opción: ").upper()

        if opcion == "A":
            crear_reserva()
        elif opcion == "B":
            modificar_reserva()
        elif opcion == "C":
            historial()
        elif opcion == "D":
            print("Saliendo del sistema JHOJAN...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
