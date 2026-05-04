import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 7 ***")
print(Fore.CYAN)

# Funcion
def cuadrado(n):
    lista = []
    for i in n:
        lista.append(i**2)
    return lista

print(cuadrado([1,2,3,4,5]))

