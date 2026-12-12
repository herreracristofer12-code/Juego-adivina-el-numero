
# ==========================================
# FUNCIONES DEL PROGRAMA
# ==========================================

# Función para mostrar el menú
def mostrar_menu():
    print('\n============================================')
    print('          JUEGO ADIVINA EL NÚMERO')
    print('============================================')
    print('1. Comenzar juego')
    print('2. Instrucciones')
    print('3. Salir')
    print('============================================')


# Función para mostrar las instrucciones
def mostrar_instrucciones():
    print('\n============= INSTRUCCIONES =============')
    print('1. Piensa en un número entre 1 y 100.')
    print('2. La computadora intentará adivinarlo.')
    print('3. Escribe MAYOR si tu número es mayor.')
    print('4. Escribe MENOR si tu número es menor.')
    print('5. Escribe CORRECTO si acertó.')
    print('=========================================')


# Función para validar las respuestas
def validar_respuesta():
    respuesta = input(
        'Escribe mayor, menor o correcto: '
    ).lower().strip()

    while respuesta not in ['mayor', 'menor', 'correcto']:
        print('Respuesta no válida. Intenta nuevamente.')
        respuesta = input(
            'Escribe mayor, menor o correcto: '
        ).lower().strip()

    return respuesta


# Función para ejecutar el juego
def jugar():

    print('\nElige un número entre 1 y 100.')

    lim_inferior = 1
    lim_superior = 100
    intentos = 0
    respuesta = ''

    while lim_inferior <= lim_superior and respuesta != 'correcto':

        intento = (lim_superior + lim_inferior) // 2

        print('\nTu número es:', intento)

        respuesta = validar_respuesta()

        intentos += 1

        if respuesta == 'mayor':
            lim_inferior = intento + 1
            print('El número es mayor.')

        elif respuesta == 'menor':
            lim_superior = intento - 1
            print('El número es menor.')

        elif respuesta == 'correcto':
            print('\n¡Encontramos tu número!')
            print('¡Gracias por jugar! =)')
            print('Número de intentos:', intentos)

    if lim_inferior > lim_superior:
        print('\nLas respuestas son contradictorias.')
        print('No es posible encontrar el número.')


