# Versión Beta 0.1 

cont_rojo = 0
cont_amarillo = 0
cont_verde = 0

print("=== DISPENSADOR DE TICKETS - CENTRO DE SALUD (BETA 0.1) ===")

# Solicitud básica del estado del paciente (una sola ejecución)
estado = input("Estado del paciente (1: Grave, 2: Medio, 3: Suave): ").strip()

# Condicionales básicos para asignar color y número de turno
if estado == "1":
    cont_rojo += 1
    ticket = f"ROJO-{cont_rojo}"
    print(f"-> Color: ROJO | Turno asignado: {ticket}")

elif estado == "2":
    cont_amarillo += 1
    ticket = f"AMARILLO-{cont_amarillo}"
    print(f"-> Color: AMARILLO | Turno asignado: {ticket}")

elif estado == "3":
    cont_verde += 1
    ticket = f"VERDE-{cont_verde}"
    print(f"-> Color: VERDE | Turno asignado: {ticket}")

else:
    print("-> Error: Opción no válida. Ingrese 1, 2 o 3.")