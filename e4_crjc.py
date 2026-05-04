import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 4 ***")
print(Fore.CYAN)

# Funcion
def factura(monto, iva=21):
    return monto + monto*iva/100

print(factura(1500))

