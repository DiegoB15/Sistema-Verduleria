# sistema_verduleria/menu_verduleria.py

# Muestra en pantalla el menú principal del sistema y devuelve la opción elegida por el usuario

def mostrar_menu_principal(nombre_verduleria): 
    print("\n" + "="*40)
    print(f"🍅 Verdulería: {nombre_verduleria} 🥦")
    print("="*40)
    print("1. Agregar Fruta/Verdura")
    print("2. Buscar Producto")
    print("3. Mostrar Inventario y Total")
    print("4. Eliminar Producto")
    print("5. Salir")
    
    opcion = input("\n👉 Seleccione una opción: ")
    return opcion