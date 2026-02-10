# sistema_verduleria/nucleo_verduleria.py

def solicitar_float(mensaje):
    """
    Solicita un número decimal validado al usuario.
    No permite ingresar letras ni valores menores o iguales a cero.
    """
    while True:
        try:
            # Captura y limpieza: reemplazamos coma por punto para evitar errores
            entrada = input(mensaje).replace(',', '.')
            valor = float(entrada)
            if valor <= 0:
                print("❌ Error: El valor debe ser mayor a cero.")
                continue
            return round(valor, 1)  # Retornamos el valor con 1 decimal de precisión (redondeado)
        except ValueError:
            print("❌ Error: Debe ingresar un número válido.") 

def solicitar_entero(mensaje): #  Solicita un número entero (para Unidades).
    
    while True:
        try: # Intentar ejecutar código sin que el programa se rompa si hay error sino pasa a except
            valor = int(input(mensaje))
            if valor <= 0:
                print("❌ Error: El valor debe ser mayor a cero.")
                continue
            return valor
        except ValueError:# Se ejecuta si el usuario ingresa letras o números con decimales
            print("❌ Error: Debe ingresar un número entero (sin decimales).")

def validar_nombre(mensaje):
    """
    Solicita un nombre y valida que solo contenga letras y espacios.
    No permite números ni símbolos.
    """
    while True:
        nombre = input(mensaje).strip().upper()
        if not nombre:
            print("⚠️ El nombre no puede estar vacío.")
            continue
        
        # replace(" ", "") elimina los espacios temporalmente para chequear isalpha()
        
        if nombre.replace(" ", "").isalpha(): # Método de las cadenas (strings) que sirve para comprobar si todos los caracteres de un texto son letras.
            return nombre
        else:
            print("❌ Error: El nombre solo puede contener letras.")

def solicitar_tipo_unidad():#  Pregunta si es KG o Unidad el producto.
    
    while True:
        tipo = input("¿Tipo de medida? (1: KG, 2: Unidad): ")
        if tipo == "1":
            return "KG"
        elif tipo == "2":
            return "UN"
        else:
            print("⚠️ Opción no válida. Escriba 1 o 2.")

def agregar_producto(inventario): # Agrega un producto nuevo al inventario usando diccionarios.
    print("\n--- Agregar Producto ---")
    nombre = validar_nombre("Nombre de la fruta/verdura: ")

    # Verificar si ya existe
    for prod in inventario:
        if prod['nombre'] == nombre:
            print(f"\nℹ️ El producto '{nombre}' ya existe ({prod['unidad']}). Se actualizará stock y precio.")
            
            # Lógica condicional según la unidad que ya tiene el producto
            if prod['unidad'] == 'KG':
                cantidad_nueva = solicitar_float(f"Cantidad a agregar ({prod['unidad']}): ")
            else:
                cantidad_nueva = solicitar_entero(f"Cantidad a agregar ({prod['unidad']}): ")
                
            precio_nuevo = solicitar_float("Precio de este ingreso ($): ")

            # Calculos
            valor_actual_stock = prod['cantidad'] * prod['precio']
            valor_nuevo_ingreso = cantidad_nueva * precio_nuevo
            nueva_cantidad_total = prod['cantidad'] + cantidad_nueva
            
            # Evitar división por cero 
            if nueva_cantidad_total > 0:
                    # Calculamos el promedio exacto
                nuevo_precio_promedio = (valor_actual_stock + valor_nuevo_ingreso) / nueva_cantidad_total
        
                # Convertimos a entero redondeado
                prod['precio'] = int(round(nuevo_precio_promedio))
        
                # Si la cantidad también debe ser entera (para UN), la convertimos
                if prod.get('unidad') == 'UN':
                    prod['cantidad'] = int(nueva_cantidad_total)
                else:
                    prod['cantidad'] = nueva_cantidad_total
            
            print(f" Stock actualizado. Precio promedio: ${prod['precio']}. Total: {prod['cantidad']} {prod['unidad']}.")
            return True

    # SI ES UN PRODUCTO NUEVO
    unidad = solicitar_tipo_unidad() # Preguntamos KG o UN
    
    precio = solicitar_float("Precio del producto ($): ")
    
    if unidad == "KG":
        cantidad = solicitar_float(f"Cantidad ({unidad}): ")
    else:
        cantidad = solicitar_entero(f"Cantidad ({unidad}): ")

    producto = {
        'nombre': nombre,   # (str) Identificador único (se valida duplicidad)
        'precio': precio,   # (float) Precio actual promedio
        'cantidad': cantidad,   # (float/int) Stock disponible
        'unidad': unidad  # (str) Tipo de medida: 'KG' o 'UN'
    }

    inventario.append(producto)
    print(f"✅ El producto '{nombre}' ({unidad}) se ha registrado correctamente.")
    return True

def buscar_producto(inventario):# Busca un producto por nombre.
    """
    Busca un producto en la lista de inventario por su nombre.
    """
        
    print("\n--- Buscar Producto ---")
    nombre_buscar = validar_nombre("Ingrese nombre a buscar: ")
    for producto in inventario:
        if producto['nombre'] == nombre_buscar:
            return (True, producto)
    return (False, "🔍 Resultado: No encontrado.")

def calcular_valor_total_recursivo(inventario, indice=0): # Función recursiva para calcular el valor total del stock.
    if indice == len(inventario):
        return 0
    prod = inventario[indice]
    valor_actual = prod['precio'] * prod['cantidad']
    return valor_actual + calcular_valor_total_recursivo(inventario, indice + 1)

def mostrar_inventario(inventario): # Muestra la lista completa y el cálculo total.
    print("\n--- Inventario Actual ---")
    if not inventario:
        print("📭 El inventario está vacío.")
        return

    print(f"{'ID':<3} | {'Nombre':<15} | {'Precio':<10} | {'Stock':<10} | {'Unidad':<5}")
    print("-" * 55)

    # 1. Inicializamos una variable para sumar todas las cantidades
    total_stock_fisico = 0 

    for idx, prod in enumerate(inventario, 1):
        unidad = prod.get('unidad', 'KG')
        
        # 2. Sumamos la cantidad de este producto al total general
        total_stock_fisico += prod['cantidad']

        print(f"{idx:<3} | {prod['nombre']:<15} | ${int(prod['precio']):<9} | {prod['cantidad']:<10.1f} | {unidad:<5}")

    total_valor = calcular_valor_total_recursivo(inventario)
    
    print("-" * 55)
    # Aquí mostramos los dos datos:
    print(f"📦 Total productos únicos: {len(inventario)}")
    print(f"⚖️  Total stock acumulado: {total_stock_fisico:.1f}")
    print(f"💰 Valor total del inventario: ${total_valor:.1f}")

def eliminar_producto(inventario): # Elimina un producto completo o reduce su stock.
    print("\n--- Eliminar / Reducir Stock ---")
    nombre_eliminar = validar_nombre("Nombre del producto a eliminar: ")

    for producto in inventario:
        if producto['nombre'] == nombre_eliminar:
            unidad = producto.get('unidad', 'KG')
            # Encontramos el producto. Mostramos su estado actual.
            print(f"\nProducto encontrado: {producto['nombre']}")
            print(f"Stock actual: {producto['cantidad']:.1f} {unidad} | Precio Promedio: ${producto['precio']:.1f}")

            print("\n¿Qué opcion desea?")
            print("1. Borrar el producto completamente")
            print("2. Restar una cantidad ")
            print("3. Cancelar")
            
            opcion = input("Seleccione una opción (1-3): ")

            if opcion == "1": # Lógica: Borrar todo
                inventario.remove(producto)
                print(f"🗑️ El producto '{nombre_eliminar}' ha sido eliminado totalmente.")
                return

            elif opcion == "2": # lógica: Restar cantidad
                if unidad == 'KG':
                    cantidad_a_quitar = solicitar_float(f"Cantidad a retirar ({unidad}): ")
                else:
                    cantidad_a_quitar = solicitar_entero(f"Cantidad a retirar ({unidad}): ")

                if cantidad_a_quitar >= producto['cantidad']:
                    inventario.remove(producto)
                    # Si intenta sacar más de lo que hay, o todo lo que hay, borramos el producto
                    print(f"⚠️ Se retiró todo el stock. El producto '{nombre_eliminar}' fue eliminado.")
                else:# Restamos del stock
                    producto['cantidad'] -= cantidad_a_quitar
                    print(f"✅ Se retiraron {cantidad_a_quitar} {unidad}. Nuevo stock: {producto['cantidad']:.1f} {unidad}")
                return
            else:
                print("Operación cancelada.")
                return

    # Si termina el ciclo for y no encontró nada:
    print("❌ No se encontró ese producto en el inventario.")
