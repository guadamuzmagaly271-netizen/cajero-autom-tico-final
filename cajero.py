print("BIENVENIDO(A) AL CAJERO AUTOMATICO")

pin_secreto = 1234
nombre ="Magaly"
saldo = 100000

intentos = 0
es_usuario_valido = False

while intentos < 3 and not es_usuario_valido:
    try:
        entrada = int(input(f"Intento {intentos + 1}/3 - Ingrese su PIN: "))
    except ValueError:
        print("Debe ingresar solo números.")
        continue

    if entrada == pin_secreto:
        print(f"\n¡Bienvenido(a); {nombre}!")
        es_usuario_valido = True
    else:
        print("PIN incorrecto.")
        intentos += 1


        if es_usuario_valido:
            opcion = ""

        while opcion != "4":
         print("\n" + "=" * 30)
        print(f"SALDO ACTUAL: ¢{saldo}")
        print("1. Consultar saldo")
        print("2. Retirar efectivo")
        print("3. Depositar fondos")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

     # Opción 1: Consultar saldo
        if opcion == "1":
            print(f"Su saldo actual es: ¢{saldo}")

        # Opción 2: Retirar efectivo
        elif opcion == "2":
            print("\nBilletes disponibles:")
            print("¢20000 - ¢10000 - ¢5000 - ¢2000 - ¢1000")

            try:
                retiro = int(input("Ingrese el monto a retirar: "))
            except ValueError:
                print("Debe ingresar un monto válido.")
                continue

            if retiro <= 0:
                print("El monto debe ser mayor a cero.")
            elif retiro > saldo:
                print("Fondos insuficientes.")
            elif retiro % 1000 != 0:
                print("El monto debe ser múltiplo de ¢1000.")
            else:
                confirmar = input("¿Desea confirmar el retiro? (s/n): ")

                if confirmar.lower() == "s":
                    pendiente = retiro

                    b20 = pendiente // 20000
                    pendiente %= 20000

                    b10 = pendiente // 10000
                    pendiente %= 10000

                    b5 = pendiente // 5000
                    pendiente %= 5000

                    b2 = pendiente // 2000
                    pendiente %= 2000

                    b1 = pendiente // 1000

                    saldo -= retiro

                    print("\nRetiro realizado con éxito.")
                    print("Desglose de billetes:")
                    print(f"¢20000: {b20}")
                    print(f"¢10000: {b10}")
                    print(f"¢5000 : {b5}")
                    print(f"¢2000 : {b2}")
                    print(f"¢1000 : {b1}")
                    print(f"Saldo restante: ¢{saldo}")
                else:
                    print("Retiro cancelado.")

        # Opción 3: Depositar fondos
        elif opcion == "3":
            try:
                deposito = int(input("Ingrese el monto a depositar: "))
            except ValueError:
                print("Debe ingresar un monto válido.")
                continue

            if deposito <= 0:
                print("El monto debe ser mayor a cero.")
            else:
                saldo += deposito
                print(f"Depósito realizado con éxito. Nuevo saldo: ¢{saldo}")

        # Opción 4: Salir
        elif opcion == "4":
            print("Gracias por usar el cajero automático.")

        else:
            print("Opción inválida. Intente nuevamente.")
else:
    print("Ha superado el número máximo de intentos. Acceso bloqueado.")

    





