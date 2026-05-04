import pyfiglet

from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Cristian Juarez")
init()
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print("*** EJERCICIO 11 ***")
print(Fore.CYAN)

# Funcion
def contar(text):
    text = text.split()
    words = {}
    for i in text:
        if i in words:
            words[i] += 1
        else:
            words[i] = 1
    return words

def repe(words):
    max_word = ''
    max_freq = 0
    for word, freq in words.items():
        if freq > max_freq:
            max_word = word
            max_freq = freq
    return max_word, max_freq

text = 'Como quieres que te quiera si el que quiero que me quiera no me quiere como quiero que me quiera'
print(contar(text))
print(repe(contar(text)))

