import json

with open("clima.json", "r", encoding="utf-8") as archivo:
    datos = json.load(archivo)

while True:
    print("")
    print("=== MENÚ CLIMA ===")
    print("1) Ver ciudades disponibles")
    print("2) Consultar clima por ciudad")
    print("3) Salir")

    opcion = input("Seleccione una opción (1-3): ")

    if opcion == "1":
        print("")
        print("ciudades disponibles:")

        contador = 1
        for ciudad in datos["ciudades"]:
            print(contador, "-", ciudad["nombre"])
            contador += 1

        input("Presione ENTER para continuar")

    elif opcion == "2":
        nombre_ciudad = input("Ingrese nombre de la ciudad: ")
        encontrada = False

        for ciudad in datos["ciudades"]:
            if ciudad["nombre"].lower() == nombre_ciudad.lower():
                print("")
                print("ciudad:", ciudad["nombre"])

               
                temp_c = (ciudad["temperatura_f"] - 32) * 5 / 9

                print("Temperatura:", round(temp_c, 2), "°C")
                print("Condición:", ciudad["condicion"])
                print("Humedad:", ciudad["humedad"], "%")

                encontrada = True

        if not encontrada:
            print("ciudad no encontrada")

        input("Presione ENTER para continuar")


    elif opcion == "3":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida")
