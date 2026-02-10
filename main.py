# ==========================================
# Nombre del Proyecto: Sistema de Gestión de una Verdulería
# Autor: Diego Bernett Morales
# Fecha: Febrero 2026
# Descripción: Sistema principal de control de Inventario el que esta diseñado para facilitar la 
            # administración operativa de una verdulería. El sistema permite el control eficiente de Stock/Total_Precio 
            # de frutas y verduras,manejando tanto productos por peso (KG) como por unidad (UN).
            # El sistema destaca por su capacidad de cálculo automático de costos promedio ponderados, 
            # lo que permite actualizar el precio de venta sugerido cada vez que ingresa nueva mercadería 
            # con un costo diferente.
# ==========================================


# main.py

# Importamos el módulo desde la carpeta sistema_verduleria
from sistema_verduleria import nucleo_verduleria
from sistema_verduleria import menu_verduleria

def main(): # Función principal que controla el flujo del programa
    
    nombre_verduleria = "La Vega Chica"
    
    # Estructura de datos: Lista para almacenar el inventario
    
    inventario = []

    while True:
        
        # Le pasamos el nombre de la verdulería para que lo imprima en el título
        
        opcion = menu_verduleria.mostrar_menu_principal(nombre_verduleria)


        # Estructura de control: Condicionales (if, elif, else)
        
        if opcion == "1":
            nucleo_verduleria.agregar_producto(inventario)
        
        elif opcion == "2":
            encontrado, dato = nucleo_verduleria.buscar_producto(inventario)
            if encontrado:
                unidad = dato.get('unidad', 'KG') # Obtiene la unidad o asume KG si no existe
                print(f"\n✅ ENCONTRADO: {dato['nombre']}")
                print(f"Precio: ${dato['precio']:.1f} | Cantidad: {dato['cantidad']:.1f} {unidad}")
            else:
                print(f"\n{dato}")
        
        elif opcion == "3":
            nucleo_verduleria.mostrar_inventario(inventario)
        
        elif opcion == "4":
            nucleo_verduleria.eliminar_producto(inventario)
        
        elif opcion == "5":
            print(f"\n👋 Gracias por venir a {nombre_verduleria}. ¡Adiós!")
            break # Estructura de control: Break para salir del bucle
        
        else:
            print("\n⚠️  Opción no válida. Por favor elija entre 1 y 5.")

if __name__ == "__main__":
    main()