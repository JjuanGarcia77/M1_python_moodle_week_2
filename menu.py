#Aca se importan los colores
import colorama
#Aca se importa el fore para poder mostrarlos y con su as para llamarlo en el codigo
from colorama import Fore as fr
from colorama import Style
import time

#Dandole la bienvenida al usuario
text = '\nBienvenido a nuestro sistema'
for c in text:
    print(fr.MAGENTA + Style.BRIGHT + c, end='', flush=True)
    time.sleep(0.06)
print(Style.RESET_ALL)

#Aca esta el diccinario de colores
colors = {
    'Blue' : fr.CYAN,
    'Yellow' : fr.YELLOW,
    'Red' : fr.RED,
    'Magenta' : fr.MAGENTA,
    'Green' : fr.GREEN
}
#aca esta la lista de inventario doned se almacenana el diccionario de productos
inventory = []

#Creo el bucle while...
while True:
    #Creo un try para que si pone letras me diga diga el mensaje que contine el except y se repita
    try:
        text = '\nQue deseas realizar?...'
        for c in text:
            print(colors['Yellow'] + Style.BRIGHT + c, end='', flush=True)
            time.sleep(0.06)
        print(Style.RESET_ALL)
        ask = int(input(f'{colors["Blue"]}\n 1. Agregar Productos \n 2. Mostrar Inventrario \n 3. Calcular Estadistacas\n 4. Eliminar un producto \n 5. Salir \n {colors["Yellow"]} Tu respuesta es: '))#Creo la variable tipo entero para la eleccion del usuario
        if(ask == 1):#Condicional if para sus demas opciones en la variable de arriba
            while True:#Creo otro condicional de repetir
                ask2 = int(input(f'{colors["Yellow"]}\nQue quieres hacer?{colors["Blue"]}\n 1. Un nuevo producto\n 2. Regresa al menu\n {colors["Yellow"]}Tu respuesta es: ')) #otra variable
                try:#Un try para que si hay un erro como si copie letras envez de numero me lo repita
                    if(ask2 == 1):#Condicionales para mostrar la opcion que escoa el usuario
                        name = input(f'{colors["Yellow"]}\nDime el nombre del producto que quieres agregar: ')#variable de nombre del producto y su mensae de guardado exitoso
                        text = f'\nTu producto{name} se a guardado exitosamente.. '
                        for c in text:
                            print(colors['Green'] + Style.BRIGHT + c, end='', flush=True)
                            time.sleep(0.06)
                        print(Style.RESET_ALL)
                        price = float(input(f'{colors["Yellow"]}Dime el precio del producto: '))#variable de precio del producto y su mensae de guardado exitoso
                        if(price < 1):
                            text = f'Solo se permiten numeros positivos...\n Intentemoslo otra vez'
                            for c in text:
                                print(colors['Red'] + Style.BRIGHT + c, end='', flush=True)
                                time.sleep(0.06)
                            print(Style.RESET_ALL)
                            continue
                        text = f'\nTu precio se a guardado exitosamente.. '
                        for c in text:
                            print(colors['Green'] + Style.BRIGHT + c, end='', flush=True)
                            time.sleep(0.06)
                        print(Style.RESET_ALL)
                        amount = int(input(f'{colors["Yellow"]}Dime la cantidad de tu producto {name}: '))#variable de cantidad del producto y su mensae de guardado exitoso
                        if(amount < 1):
                            text = f'Solo se permiten numeros positivos...\n Intentemoslo otra vez'
                            for c in text:
                                print(colors['Red'] + Style.BRIGHT + c, end='', flush=True)
                                time.sleep(0.06)
                            print(Style.RESET_ALL)
                            continue
                        total = price*amount# una variable que almacene la multiplicacion de precio por cantidad
                        existing_product = None#Varibale que no tenga nada es epecifico hasta que se llame
                        for prod in inventory:#Un for para que prod este en el inventario 
                            if(prod['Nombre'] == name):#El if tiene la variable prod que contiene el Nombre del inventario que es igual al nombre
                                existing_product = prod#Si Esto pasa la varible que no tiene un valor o dato en especifico es igual al prod
                                break
                        if (existing_product):#Un condicional para que muesre al usuario que actualizo el el producto con su mensaje de actualizacion y que se guardew en el inventario
                            print()
                            text = f'\nEl producto "{name}" ya existe. Se actualizará su información...'
                            for c in text:
                                print(colors['Magenta'] + Style.BRIGHT + c, end='', flush=True)
                                time.sleep(0.06)
                            print(Style.RESET_ALL)
                            existing_product['Precio'] = price
                            existing_product['Cantidad'] = amount
                            existing_product['Total'] = price * amount
                            text = f'Producto "{name}" Se actualizado correctamente.\n'
                            for c in text:
                                print(colors['Green'] + Style.BRIGHT + c, end='', flush=True)
                                time.sleep(0.06)
                            print(Style.RESET_ALL)
                        else:#Por si nada de lo anterior pasa que se guarde los productos nuevos
                            products = {
                                'Nombre': name,
                                'Precio': price,
                                'Cantidad': amount,
                                'Total': total
                            }
                            inventory.append(products)#Agregacion de prodcutos al inventario con el mensaje para el usuario
                            text = f'\nTu producto{name} se a registrado exitosamente.. '
                            for c in text:
                                print(colors['Green'] + Style.BRIGHT + c, end='', flush=True)
                                time.sleep(0.06)
                            print(Style.RESET_ALL)
                            continue
                    elif(ask2 == 2):#Por si escoge la opcion 2 te regrese al menu
                        text = f'regresando al menu...\n'
                        for c in text:
                            print(colors['Green'] + Style.BRIGHT + c, end='', flush=True)
                            time.sleep(0.06)
                        print(Style.RESET_ALL)
                        break#Para romper el ciclo y regresar al ciclo anterior
                    elif(ask2 < 1 or ask2 > 2):#Condicion para el mensaje error de si esocge numero mayores o menores que se muestran
                        text = f'Solo se puede los numeros del 1 al 2\nIntentemoslo otra vez..\n'
                        for c in text:
                            print(colors['Red'] + Style.BRIGHT + c, end='', flush=True)
                            time.sleep(0.06)
                        print(Style.RESET_ALL)
                        break#Para que te regrese y puedas continuar en tu agregacion de productos
                except ValueError:#Para que me muestre el mensaje error por si le agrega letras en vez de numeros con su mensaje respectivo y regrese al incio del bucle
                    text = f'Solo se permiten numeros no letras\nIntentemoslo otra vez...\n'
                    for c in text:
                        print(colors['Green'] + Style.BRIGHT + c, end='', flush=True)
                        time.sleep(0.06)
                    print(Style.RESET_ALL)
        elif(ask == 2):#Con dicioanl por si escogen la opcion 2 con su mensaje de mostrar inventario
            text = f'\neste es el inventario de tus productos: '
            for c in text:
                print(colors['Magenta'] + Style.BRIGHT + c, end='', flush=True)
                print('*'*15)
                time.sleep(0.06)
            print(Style.RESET_ALL)
            if(not inventory):#Por si no hay nada en el inventario y muestre su mensae y repita el ciclo
                text = f'\nNo tienes productos agregados para poderse calcular...\nIntentemoslo otra vez....\n '
                for c in text:
                    print(colors['Magenta'] + Style.BRIGHT + c, end='', flush=True)
                    time.sleep(0.06)
                print(Style.RESET_ALL)
                continue
            elif(inventory):#y si inventario es inventario tenga un for  con variable y que hace referencia al inventario y sus menssajes para mostrar lo que hay en el invetario con su total de precio
                print(f'*'*15)
                for inv in inventory:
                    #total_final = price*amount
                    print(f' ')
                    text = f'Estos son todos los productos registrados: \n Nombre:  {inv['Nombre']}\n Precio: ${inv['Precio']:,.0f}\n Cantidad: {inv['Cantidad']}\n El totoal del producto es: ${inv['Total']:,.0f} '
                    for c in text:
                        print(colors['Magenta'] + Style.BRIGHT + c, end='', flush=True)
                        time.sleep(0.06)
                    print(Style.RESET_ALL)
                    continue
                print(f'*'*15)
                continue
        elif(ask == 3):#Condicional por si esocge la opcion 3
            if (not inventory):#Por si no hay nada en el invetario mustre eso
                text = f'No tienes productos agregados para poderse calcular...\nIntentemoslo otra vez....\n'
                for c in text:
                    print(colors['Magenta'] + Style.BRIGHT + c, end='', flush=True)
                    time.sleep(0.06)
                print(Style.RESET_ALL)
                continue
            else:#De lo contrario un mensje de estadisticas con su variable total 0 
                text = f'\n{"*"*20}\n ESTADÍSTICAS DEL INVENTARIO \n{"*"*20}'
                for c in text:
                    print(colors['Magenta'] + Style.BRIGHT + c, end='', flush=True)
                    time.sleep(0.06)
                print(Style.RESET_ALL)
                
                total_general = 0
                for inv in inventory:#un for para que inv este en el inventario y su mensae  de muestra de productos
                    print(f"Producto: {inv['Nombre']}\n Precio unitario: ${inv['Precio']}\n Cantidad: {inv['Cantidad']}\n Total del producto: ${inv['Total']}")
                    print('-'*30)
                    total_general += inv['Total']
                print(f"\n TOTAL DE PRODUCTOS DIFERENTES: {len(inventory)}")
                print(f"\n TOTAL GENERAL DE TODOS LOS PRECIOS DE LOS PRODUCTOS: ${total_general:,.0f}")
                print(f'{"*"*20}\n')
        elif(ask == 4):#Por si escoge la opcion de borra un producto de la lista 
            if(not inventory):#Por si no hay nada en la lista y muestre su mensaje y repita el ciclo
                print()
                text = f'No tienes productos agregados para poderse calcular...\nIntentemoslo otra vez....\n'
                for c in text:
                    print(colors['Red'] + Style.BRIGHT + c, end='', flush=True)
                    time.sleep(0.06)
                print(Style.RESET_ALL)
                continue
            print('*'*15)
            for inv in inventory:#Creo el for para que inv que es el inventario se pueda mostrar al momento de eliminar el producto y el usuario pueda ver que producto vas a eliminar y continue
                print(f" {inv['Nombre']}\n Precio: ${inv['Precio']}\n Cantidad: {inv['Cantidad']}")
                print('*'*15)
                continue
            delete = input(f'\nDime el nombre del producto que quieres borrar: ')#Creo la variable eliminar para que pregunte el nombre del producto guardado
            for dictionary in range(len(inventory)):#Creo un ciclo for para que diccionario coa el rango de el invertario y si inverario esta en el diccionaro con el nombre de la variable eliminar lo borre del inventario con su respectivo mensaje
                if(inventory[dictionary]['Nombre'] == delete):#Un condicional para si en el invenatario y busque la llave nombre si es igual eliminarlo del diccionario y su mensaje
                    del inventory[dictionary]
                    text = f'Se borro el producto {delete} exitosamente....\n'
                    for c in text:
                        print(colors['Green'] + Style.BRIGHT + c, end='', flush=True)
                        time.sleep(0.06)
                    print(Style.RESET_ALL)
                    break
                elif(inventory[dictionary]['Nombre'] != delete):#Un condicional por si en el inventario no esta el producto
                    text = f'Su producto no esta en nuestro inventario....\nAgregemos el producto...\n'
                    for c in text:
                        print(colors['Magenta'] + Style.BRIGHT + c, end='', flush=True)
                        time.sleep(0.06)
                    print(Style.RESET_ALL)
                    break
        elif(ask == 5):#Por si escoge la opcion de salir se salga del menu con un exit()
            text = 'Saliendo del sistema...'
            for c in text:
                print(fr.MAGENTA + Style.BRIGHT + c, end='', flush=True)
                time.sleep(0.06)
            print(Style.RESET_ALL)
            exit()
        elif(ask < 1 or ask > 5):#Un condicional que muestre un mensae de error por si escoge un numero mayor o menor al indicado
            text = f'Solo se permiten los numeros del 1 al 5\nIntentemoslo otra vez\n'
            for c in text:
                print(colors['Red'] + Style.BRIGHT + c, end='', flush=True)
                time.sleep(0.06)
            print(Style.RESET_ALL)
            continue
    #Por si al inicio del menu coloca letras me muestre el error su mensaje y se repita el ciclo
    except ValueError:
            text = f'Solo se permiten numeros no letras \nIntentemoslo otra vez...\n'
            for c in text:
                print(colors['Red'] + Style.BRIGHT + c, end='', flush=True)
                time.sleep(0.06)
            print(Style.RESET_ALL)