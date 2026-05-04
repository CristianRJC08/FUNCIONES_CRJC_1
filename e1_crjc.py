import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 1 ***")
print(Fore.CYAN)

# Funcion
def saludo():
    print("¡Hola amiga!")
    return

saludo()

