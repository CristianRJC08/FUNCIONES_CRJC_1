import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 8 ***")
print(Fore.CYAN)

# Funcion
def cuadrado(n):
    lista = []
    for i in n:
        lista.append(i**2)
    return lista

def estadisticas(n):
    estad = {}
    estad['media'] = sum(n)/len(n)
    estad['varianza'] = sum(cuadrado(n))/len(n)-estad['media']**2
    estad['desviacion tipica'] = estad['varianza']**0.5
    return estad

print(estadisticas([1,2,3,4,5]))

