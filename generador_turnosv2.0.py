# Versión Beta 0.2
fila_roja = []
fila_amarilla = []
fila_verde = []

# Contadores para llevar la numeración correlativa de cada color
cont_rojo = 0
cont_amarillo = 0
cont_verde = 0

print("=== DISPENSADOR DE TICKETS - CENTRO DE SALUD (BETA 0.2) ===")

# Bucle repetitivo para atender a varios pacientes hasta salir
while True:
    cedula = input("\nIngrese número de cédula (0: Salir): ").strip()

    if cedula == "0":
        break

    if cedula == "":
        print("-> Error: Debe ingresar un número de cédula.")
        continue

    estado = input("Estado (1: Grave, 2: Medio, 3: Suave | 0: Salir): ").strip()

    if estado == "0":
        break

    # Condicionales para asignar color, generar ticket con 2 dígitos y guardar en fila
    if estado == "1":
        cont_rojo += 1
        ticket = f"ROJO-{cont_rojo:02d}"
        fila_roja.append(f"{ticket} - C.I. {cedula}")
        print(f"-> Cédula: {cedula} | Color: ROJO | Turno: {ticket}")

    elif estado == "2":
        cont_amarillo += 1
        ticket = f"AMARILLO-{cont_amarillo:02d}"
        fila_amarilla.append(f"{ticket} - C.I. {cedula}")
        print(f"-> Cédula: {cedula} | Color: AMARILLO | Turno: {ticket}")

    elif estado == "3":
        cont_verde += 1
        ticket = f"VERDE-{cont_verde:02d}"
        fila_verde.append(f"{ticket} - C.I. {cedula}")
        print(f"-> Cédula: {cedula} | Color: VERDE | Turno: {ticket}")

    else:
        print("-> Error: Ingrese solo 1, 2, 3 o 0.")

# Resumen básico de los turnos acumulados por fila
print("\n=== TURNOS ASIGNADOS POR FILA ===")
print(f"Fila Roja [Grave]: {len(fila_roja)} en fila -> {fila_roja}")
print(f"Fila Amarilla [Medio]: {len(fila_amarilla)} en fila -> {fila_amarilla}")
print(f"Fila Verde [Suave]: {len(fila_verde)} en fila -> {fila_verde}")