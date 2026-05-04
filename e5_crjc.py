import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 5 ***")
print(Fore.CYAN)

# Funciones
def area_circulo(radio):
    pi = 3.1416
    return pi*radio**2

def volumen_cilindro(radio, altura):
    return area_circulo(radio)*altura

print(volumen_cilindro(3,5))

