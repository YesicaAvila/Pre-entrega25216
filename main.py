""" Vas a desarrollar un programa en Python que cumpla con las siguientes características:
Requerimientos:

Ingreso de datos de productos: El sistema debe permitir ingresar datos básicos de los productos: nombre, categoría, y precio (sin centavos). Estos datos deben almacenarse en una lista, donde cada producto sea representado/a como una sublista de tres elementos (nombre, categoría, y precio).

Visualización de productos registrados: El programa debe incluir una funcionalidad para mostrar en pantalla todos los productos ingresados. La información debe presentarse de manera ordenada y legible, con cada producto numerado.

Búsqueda de productos: El sistema debe permitir buscar productos por su nombre. Si encuentra coincidencias, debe mostrar la información completa de los productos que coincidan. Si no hay coincidencias, debe informar que no se encontraron resultados.

Eliminación de productos: El sistema debe permitir eliminar un producto de la lista, identificándolo por su posición (número) en la lista.


Requisitos:

Usar listas para almacenar y gestionar los datos. 

Incorporar bucles while y for según corresponda. 

Validar entradas del usuario o usuaria, asegurándote de que no se ingresen datos vacíos o incorrectos.

Utilizar condicionales para gestionar las opciones del menú y las validaciones necesarias.

Presentar un menú que permita elegir entre las funcionalidades disponibles: agregar productos, visualizar productos, buscar productos y eliminar productos.

El programa debe continuar funcionando hasta que se elija una opción para salir.
"""

print("===💻 Sistema de Gestion de Productos 🎁===\n")

productos = []

while True:
    print("\n" + "~"*40)
    print("Sistema de Gestion de Productos")
    print("~"*40)
    print("1. Agregar producto")
    print("2. Mostrar producto")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")
    print("*"*40)

    opcion = input("Elige una opcion (1-5): ").strip()

    #Agregar producto
    if opcion == "1":
        print("\n--- Seleccionó: Agregar Producto 🛒 ---")

        nombre = input("Ingrese el nombre de un producto: ").strip()
        
        while nombre == "":
            print("Debe ingresar un producto.")
            nombre = input("Vuelva a intentarlo: ").strip()

        print(f"Nombre del producto ingresado: {nombre}")

        #Validar categoria
        categoria = input("Ingrese la categoria del producto: ").strip()
        
        while categoria == "":
            print("Debe ingresar una categoria.")
            categoria = input("Vuelva a intentarlo: ").strip()

        print(f"Nombre de la categoria del producto ingresado: {categoria}")

        #Validar el precio
        while True:
            precio_str = input("Ingrese el precio del producto en numeros y sin decimales: ").strip()

            if precio_str.isdigit() and int(precio_str) > 0:
                precio = int(precio_str)
                break

            print("❌ Error. Vuelva a ingresar un numero entero valido (ej. 100).")

        print(f"Precio de producto ingresado {precio}")

        productos.append([nombre, categoria, precio])
        print(f"\n Se agregó {nombre} ")

    #Mostrar producto
    elif opcion == "2":
        print("\n--- Seleccionó: Mostrar Producto 📋 ---")

        if not productos:
            print("No hay productos registrados para mostrar ⚠")
        else:
            print("Listado de productos:")
            print("="*30)

            
            for i, producto in enumerate(productos):
                nombre = producto[0]
                categoria = producto[1]
                precio = producto[2]

                print(f"{i + 1}. Nombre: {nombre}")
                print(f"Categoria: {categoria}")
                print(f"Precio:{precio}")
                print("*"*30)


    #Buscar producto
    elif opcion == "3":
        print("\n--- Seleccionó: Buscar Producto 🔍 ---")

        busqueda = input("Ingrese el producto que quiere buscar: ").strip()

        if not busqueda:
            print("Debe ingresar un producto.")
        else:
            productos_encontrados = []

            for producto in productos:
                nombre_busqueda = producto[0].lower()
                if busqueda in nombre_busqueda:
                    productos_encontrados.append(producto)

            #Resultado
            if  productos_encontrados:
                cantidad = len(productos_encontrados)
                print(f"\n Se encontraron **{cantidad}** coincidencias para '{busqueda}'")
                print("=" * 40)

                for p, producto in enumerate(productos_encontrados, 1):
                    nombre = producto[0]
                    categoria = producto[1]
                    precio = producto[2]

                    print(f"{p}. Nombre: **{nombre}**")
                    print(f" Categoria: {categoria}")
                    print(f"Precio: {precio}")
                    print("-" * 20)
            else:
                print(f"\n No se encontraron productos que coincidan con '{busqueda}'.")

    #Eliminar producto
    elif opcion == "4":
        print("\n--- Seleccionó: Eliminar Producto 🗑 ---")

        if not productos:
            print("\n** No hay productos **")

        else:
            contador = 1
            for i, producto in enumerate(productos):
                nombre = producto[0]
                print(f"{i + 1}. Nombre: {nombre}")
                print("*"*30)
                contador += 1

            seleccion = input("Ingrese el **numero** del producto a eliminar (o 0 para cancelar): ")

            if seleccion.isdigit():
                num_eliminar = int(seleccion)

                if num_eliminar == 0:
                    print("Operacion cancelada")

                else:
                    indice_real = num_eliminar - 1

                    if 0 <= indice_real < len(productos):
                        producto_eliminado = productos.pop(indice_real)
                        print(f"✔ Producto '{producto_eliminado[0]}' eliminado exitosamente.")
                    else:
                        print(f"❌ Error: El número {num_eliminar} no corresponde a ningún producto.")

            else:
                print("❌ Entrada no válida. Por favor, ingrese el número del producto.")


    elif opcion == "5":
        print("\nGracias por usar el Sistema de Gestion!")
        break

    else:
        print("\nOpcion invalida🤔. Vuelva a elegir una opcion del 1 al 5.")



