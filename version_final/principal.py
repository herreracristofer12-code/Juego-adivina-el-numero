
# ==========================================
# CÓDIGO PRINCIPAL
# ==========================================

# Definir variable de control

from funciones import mostrar_menu, mostrar_instrucciones, jugar
opcion = ''

# Mostrar el menú mientras no se seleccione salir
while opcion != '3':

    mostrar_menu()

    opcion = input('Seleccione una opción: ').strip()

    if opcion == '1':
        jugar()

    elif opcion == '2':
        mostrar_instrucciones()

    elif opcion == '3':
        print('\nGracias por utilizar el programa.')
        print('¡Hasta pronto!')

    else:
        print('\nOpción no válida. Seleccione 1, 2 o 3.')

