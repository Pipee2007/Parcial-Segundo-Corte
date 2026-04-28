peliculas = {
    1: ("Avengers", (12000, "10:00 AM")),
    2: ("El Conjuro", (10000, "7:30 PM")),
    3: ("Mario", (8000, "1:00 PM")),
    4: ("Minions", (11000, "3:00 PM"))
}

compras = []

def mostrar_peliculas():
    print("\nCartelera disponible:")
    for id_pelicula, datos in peliculas.items():
        nombre = datos[0]
        precio, horario = datos[1]
        print(f"{id_pelicula}. {nombre} - ${precio} - {horario}")

def seleccionar_pelicula():
    try:
        opcion = int(input("\nSeleccione el número de la película: "))
        if opcion not in peliculas:
            raise ValueError("Película no válida.")
        return opcion
    except ValueError as e:
        print(f"Error: {e}")
        return None

def solicitar_boletas():
    try:
        cantidad = int(input("Ingrese la cantidad de boletas: "))
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0.")
        return cantidad
    except ValueError as e:
        print(f"Error: {e}")
        return None

def procesar_compra(id_pelicula, cantidad):
    nombre = peliculas[id_pelicula][0]
    precio = peliculas[id_pelicula][1][0]
    total = precio * cantidad

    compra = (nombre, cantidad, total)
    compras.append(compra)

    print("\nCompra Realizada")
    print(f"Película: {nombre}")
    print(f"Cantidad: {cantidad}")
    print(f"Total a pagar: ${total}")

def mostrar_compras():
    print("\nResumen de compras:")
    if not compras:
        print("No hay compras registradas.")
    else:
        for compra in compras:
            print(f"Película: {compra[0]}, Boletas: {compra[1]}, Total: ${compra[2]}")

def menu():
    while True:
        print("\nBienvenidos")
        print("1. Ver cartelera")
        print("2. Comprar boletas")
        print("3. Ver compras")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_peliculas()
        elif opcion == "2":
            mostrar_peliculas()
            id_pelicula = seleccionar_pelicula()
            if id_pelicula:
                cantidad = solicitar_boletas()
                if cantidad:
                    procesar_compra(id_pelicula, cantidad)
        elif opcion == "3":
            mostrar_compras()
        elif opcion == "4":
            print("Gracias por su compra. ¡Vuelva pronto!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

menu()