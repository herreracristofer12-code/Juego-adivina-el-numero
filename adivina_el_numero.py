#Proyecto Adivina el nNúmero
#===========================
# Logica de Programación
# Cristofer Herrera CIB-1A
print('============================================')
print(' Este programa intentará adivinar un número')
print('               Entre 1 y 100')
print('============================================')



# Definir variables
lim_inferior = 1
lim_superior = 100
intentos = 0
respuesta =''

# Repetir mientras no adivine y existan numeros para adivinar

while respuesta != 'correcto' and lim_inferior <= lim_superior:

# Calculo del posible número
    intento = (lim_superior+lim_inferior)//2
    intentos=intentos+1

# Mostrar intento
    print('Tu número es:')
    print(intento)

# Solicitar respuesta del usuario
    respuesta = input('Escribe mayor, menor o correcto').lower().strip()
    print('Tu respuesta es:' , respuesta)

# Evaluar respuesta del usuario 
    if respuesta == 'mayor':
        lim_inferior = intento +1
        print('El numero es mayor:')

    elif respuesta == 'menor':
        lim_superior = intento -1
        print('El número es menor')
    
    elif respuesta == 'correcto':
        print('Encontrmos tu número')
        print('Gracias por Jugar (=')
        print('Número de intentos:' , intentos)
    
    else:
        print('ingrese una respuesta valida')
        
        
if lim_inferior > lim_superior:
    print('Las respuestas son contradictorias.')
        #break


