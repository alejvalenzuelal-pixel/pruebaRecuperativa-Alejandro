cantidadCotizaciones = 0
sociosVip = 0
sociosRegulares = 0
montoTotal = 0

while cantidadCotizaciones <= 0:
    try:
        cantidadCotizaciones = int(input("Ingrese cantidad decotisaciones: "))
        if cantidadCotizaciones <= 0:
            print("¡Error! Ingrese un número entero positivo.")
    except ValueError:
        print("¡Error! Ingrese un número entero positivo.")

i = 1
while i <= cantidadCotizaciones:
    print("--- Cotización", i, "---")

    codigoOk = 0
    while codigoOk == 0:
        codigo = input("Ingrese códigodel socio: ")
        numeros = 0
        espacios = 0
        pos = 0
        while pos < len(codigo):
            letra = codigo[pos]
            if letra == " ":
                espacios = espacios + 1
            if letra in "0123456789":
                numeros = numeros + 1
            pos = pos + 1

        if len(codigo) >= 6 and espacios == 0 and numeros > 0:
            codigoOk = 1
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    planOk = 0
    while planOk == 0:
        plan = input("Ingrese plan (A, B o C): ").upper()
        match plan:
            case "A":
                planOk = 1
            case "B":
                planOk = 1
            case "C":
                planOk = 1
            case _:
                print("¡Plan inválido! Ingrese A, B o C.")

    meses = 0
    while meses < 1 or meses > 12:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if meses < 1 or meses > 12:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    match plan:
        case "A":
            valorMensual = 40000
            matricula = 0
        case "B":
            valorMensual = 32000
            matricula = 10000
        case "C":
            valorMensual = 25000
            matricula = 10000

    subtotal = valorMensual * meses
    porcentaje = 0
    if meses >= 6:
        if plan == "A" or plan == "B":
            porcentaje = 20
        else:
            porcentaje = 12
    elif meses >= 3:
        if plan == "A" or plan == "B":
            porcentaje = 10
        else:
            porcentaje = 5

    descuento = subtotal * porcentaje // 100
    totalPagar = subtotal - descuento + matricula
    montoTotal = montoTotal + totalPagar

    if totalPagar >= 150000:
        print(f"Total a pagar: ${totalPagar} - Socio VIP")
        sociosVip = sociosVip + 1
    else:
        print(f"Total a pagar: ${totalPagar} - Socio Regular")
        sociosRegulares = sociosRegulares + 1

    i = i + 1

print("=== RESUMEN DE COTIZACIONES ===")
print("Socios VIP:", sociosVip)
print("Socios regulares:", sociosRegulares)
print(f"Monto total cotizado: ${montoTotal}")
