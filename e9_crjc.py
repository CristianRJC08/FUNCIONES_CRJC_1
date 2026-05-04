import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 9 ***")
print(Fore.CYAN)

# Funcion
def mcd (n, m):
    rest = 0
    while(m > 0):
        rest = m
        m = n % m
        n = rest
    return n

def mcm(n, m):
    if n > m:
        mayor = n
    else:
        mayor = m
    while (mayor % n != 0) or (mayor % m != 0):
        mayor += 1
    return mayor

print(mcd(24, 36))
print(mcm(24, 36))


