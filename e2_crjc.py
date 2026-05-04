import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 2 ***")
print(Fore.CYAN)

# Funcion
def saludo_nombre(nombre):
    print("¡Hola", nombre, "!")
    return

saludo_nombre("Cristian")

