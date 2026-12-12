#Proyecto Adivina el Número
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

# Cálculo del posible número
    intento = (lim_superior + lim_inferior) // 2
    

# Mostrar intento
    print('Tu número es:')
    print(intento)

# Solicitar respuesta del usuario
    respuesta = input('Escribe mayor, menor o correcto').lower().strip()
    print('Tu respuesta es:' , respuesta)
    
    if respuesta in ['mayor' , 'menor', 'correcto']:
        intentos += 1

# Evaluar respuesta del usuario 
    if respuesta == 'mayor':
        lim_inferior = intento +1
        print('El numero es mayor:')

    elif respuesta == 'menor':
        lim_superior = intento -1
        print('El número es menor')
    
    elif respuesta == 'correcto':
        print('¡Encontramos tu número!')
        print('¡Gracias por jugar! (=')
        print('Número de intentos:' , intentos)
    
    else:
        print('Ingrese una respuesta válida')
        
        
if lim_inferior > lim_superior:
    print('Las respuestas son contradictorias.')
        


