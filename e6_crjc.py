import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 6 ***")
print(Fore.CYAN)

# Funcion
def n(lista):
    return sum(lista)/len(lista)

print(n([1,2,3,4,5]))

