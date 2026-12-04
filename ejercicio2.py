listaSocios = []

def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("=====================================")
def leerOpcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingreseuna opcion: "))
            if opcion < 1 or opcion > 6:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")
    return opcion

def validarCodigo(codigo):
    if len(codigo) < 6 or " " in codigo:
        return 0
    pos = 0
    while pos < len(codigo):
        if codigo[pos] >= "0" and codigo[pos] <= "9":
            return 1
        pos = pos + 1
    return 0

def validarNombre(nombre):
    if nombre.strip() == "":
        return 0
    return 1

def validarPlan(plan):
    match plan.upper():
        case "A" | "B" | "C":
            return 1
        case _:
            return 0

def validarMeses(meses):
    if meses >= 1 and meses <= 12:
        return 1
    return 0

def calcularTotal(plan, meses):
    match plan:
        case "A":
            valor, mat = 40000, 0
        case "B":
            valor, mat = 32000, 10000
        case "C":
            valor, mat = 25000, 10000

    sub = valor * meses
    porc = 0
    if meses >= 6:
        porc = 20 if (plan == "A" or plan == "B") else 12
    elif meses >= 3:
        porc = 10 if (plan == "A" or plan == "B") else 5

    return sub - (sub * porc // 100) + mat

def buscarSocio(lista, codigo):
    i = 0
    while i < len(lista):
        if lista[i]["codigo"].lower() == codigo.lower():
            return i
        i = i + 1
    return -1

def registrarSocio(lista):
    codigo = input("Ingrese codigodel socio: ")
    while validarCodigo(codigo) == 0:
        print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
        codigo = input("Ingrese codigodel socio: ")

    if buscarSocio(lista, codigo) != -1:
        print(f"El código '{codigo}' ya se encuentra registrado.")
        return

    nombre = input("Ingrese nombredel socio: ")
    while validarNombre(nombre) == 0:
        print("¡Nombre inválido! No puede estar vacío.")
        nombre = input("Ingrese nombredel socio: ")

    plan = input("Ingrese plan (A, B o C): ").upper()
    while validarPlan(plan) == 0:
        print("¡Plan inválido! Ingrese A, B o C.")
        plan = input("Ingrese plan (A, B o C): ").upper()

    meses = 0
    while validarMeses(meses) == 0:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarMeses(meses) == 0:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    total = calcularTotal(plan, meses)
    lista.append({"codigo": codigo, "nombre": nombre, "plan": plan, "meses": meses, "total": total, "vip": False})
    print(f"Socio registrado con éxito. Total a pagar: ${total}")

print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")
opcion = 0
while opcion != 6:
    mostrarMenu()
    opcion = leerOpcion()
    match opcion:
        case 1:
            registrarSocio(listaSocios)
        case 2:
            codigo = input("Ingrese codigo del socio: ")
            pos = buscarSocio(listaSocios, codigo)
            if pos != -1:
                print("Posicion:", pos, "Datos:", listaSocios[pos])
            else:
                print(f"El socio con código '{codigo}' no se encuentra registrado.")
        case 3:
            codigo = input("Ingrese codigo del socio a elminar: ")
            pos = buscarSocio(listaSocios, codigo)
            if pos != -1:
                listaSocios.pop(pos)
                print("Socio eliminado correctamente.")
            else:
                print(f"El socio con código '{codigo}' no se encuentra registrado.")
        case 4:
            i = 0
            while i < len(listaSocios):
                if listaSocios[i]["total"] >= 150000:
                    listaSocios[i]["vip"] = True
                i = i + 1
            print ("Socios VIP actualizados.")
        case 5:
            if len(listaSocios) == 0:
                print("No hay sociosregistrados.")
            else:
                i = 0
                while i < len(listaSocios):
                    print(listaSocios[i])
                    i = i + 1
        case 6:
            print("Gracias por usar el sistema, hasta lueo.")