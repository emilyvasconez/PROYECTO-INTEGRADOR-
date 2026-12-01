from datetime import datetime, timedelta

fila_roja = []
fila_amarilla = []
fila_verde = []

# Contadores para llevar la numeración correlativa de cada color
cont_rojo = 0
cont_amarillo = 0
cont_verde = 0

print("=== DISPENSADOR DE TICKETS - CENTRO DE SALUD ===")

# Bucle repetitivo para atender a cada persona que llega
while True:
    cedula = input("\nIngrese número de cédula (10 dígitos | 0: Salir): ").strip()

    # Condicional para detener el programa desde la cédula
    if cedula == "0":
        break

    # Validación de exactamente 10 dígitos numéricos
    if not (cedula.isdigit() and len(cedula) == 10):
        print("-> Error: La cédula debe contener exactamente 10 dígitos numéricos.")
        continue

    estado = input("Estado (1: Grave, 2: Medio, 3: Suave | 0: Salir): ").strip()

    # Condicional para detener el programa
    if estado == "0":
        break

    # Captura la hora actual del sistema/terminal al momento de pedir el turno
    ahora = datetime.now()

    # Condicionales para asignar color, sumar minutos, generar ticket y agregarlo a su fila
    if estado == "1":
        cont_rojo += 1
        hora_atencion = ahora + timedelta(minutes=5)
        ticket = f"ROJO-{cont_rojo:02d}"
        fila_roja.append(f"{ticket} - C.I. {cedula} ({hora_atencion.strftime('%H:%M:%S')})")
        print(
            f"-> Cédula: {cedula} | Color: ROJO | Turno: {ticket} | "
            f"Hora emisión: {ahora.strftime('%H:%M:%S')} | "
            f"Atención estimada (+5 min): {hora_atencion.strftime('%H:%M:%S')}"
        )

    elif estado == "2":
        cont_amarillo += 1
        hora_atencion = ahora + timedelta(minutes=10)
        ticket = f"AMARILLO-{cont_amarillo:02d}"
        fila_amarilla.append(f"{ticket} - C.I. {cedula} ({hora_atencion.strftime('%H:%M:%S')})")
        print(
            f"-> Cédula: {cedula} | Color: AMARILLO | Turno: {ticket} | "
            f"Hora emisión: {ahora.strftime('%H:%M:%S')} | "
            f"Atención estimada (+10 min): {hora_atencion.strftime('%H:%M:%S')}"
        )

    elif estado == "3":
        cont_verde += 1
        hora_atencion = ahora + timedelta(minutes=20)
        ticket = f"VERDE-{cont_verde:02d}"
        fila_verde.append(f"{ticket} - C.I. {cedula} ({hora_atencion.strftime('%H:%M:%S')})")
        print(
            f"-> Cédula: {cedula} | Color: VERDE | Turno: {ticket} | "
            f"Hora emisión: {ahora.strftime('%H:%M:%S')} | "
            f"Atención estimada (+20 min): {hora_atencion.strftime('%H:%M:%S')}"
        )

    else:
        print("-> Error: Ingrese solo 1, 2, 3 o 0.")

# Bucle repetitivo para mostrar el resumen final de las tres filas
print("\n===[ TURNOS ASIGNADOS POR LA FILA ]===")
filas = [
    ("Fila Roja [Grave - +20 min]", fila_roja),
    ("Fila Amarilla [Medio - +10 min]", fila_amarilla),
    ("Fila Verde [Suave - +5 min]", fila_verde),
]

for nombre_fila, tickets in filas:
    print(f"{nombre_fila}: {len(tickets)} en fila -> {tickets}")