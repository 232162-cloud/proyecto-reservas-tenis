<<<<<<< HEAD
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
=======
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
>>>>>>> jhojan

def main():
    while True:
        mostrar_menu()
<<<<<<< HEAD
        opcion = input("Opción: ")
        if opcion == "1":
            registrar_reserva()
        elif opcion == "2":
            cancelar_reserva()
        elif opcion == "3":
            mostrar_reservas()
        elif opcion == "4":
            print("Saliendo del sistema MASTER...")
=======
        opcion = input("Opción: ").upper()

        if opcion == "A":
            crear_reserva()
        elif opcion == "B":
            modificar_reserva()
        elif opcion == "C":
            historial()
        elif opcion == "D":
            print("Saliendo del sistema JHOJAN...")
>>>>>>> jhojan
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
