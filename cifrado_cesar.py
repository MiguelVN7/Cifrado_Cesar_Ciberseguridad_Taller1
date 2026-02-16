# A es 65 y Z es 90, por lo que, 90 - 65 = 25 letras

def cifrar(palabra, clave):
    clave = clave % 26
    resultado = ""
    for letra in palabra:
        if letra.isupper():
            nuevo_codigo = ((ord(letra) - 65 + clave) % 26) + 65
            resultado += chr(nuevo_codigo)
        elif letra.islower():
            nuevo_codigo = ((ord(letra) - 97 + clave) % 26) + 97
            resultado += chr(nuevo_codigo)
        else:
            resultado += letra
    return resultado


def descifrar(cifrada, clave):
    clave = clave % 26
    resultado = ""
    for letra in cifrada:
        if letra.isupper():
            nuevo_codigo = ((ord(letra) - 65 - clave) % 26) + 65
            resultado += chr(nuevo_codigo)
        elif letra.islower():
            nuevo_codigo = ((ord(letra) - 97 - clave) % 26) + 97
            resultado += chr(nuevo_codigo)
        else:
            resultado += letra
    return resultado


def main():
    print("Escoja si quiere cifrar o descifrar con Cesar.")
    tarea = int(input("1. Cifrar \n2. Descifrar \n3. Salir \nRespuesta: "))
    while tarea < 1 or tarea > 3:
        print("\nRespuesta no válida ingresada...")
        tarea = int(input("1. Cifrar \n2. Descifrar \n3. Salir \nRespuesta: "))

    if tarea == 1:
        palabra = input("\nIngrese la palabra a cifrar: ")
        clave = int(input("Ingrese la clave numérica con la que quiere cifrar: "))
        cifrada = cifrar(palabra, clave)
        print(f"La palabra cifrada, con la clave: {clave}, es: {cifrada}")

    if tarea == 2:
        cifrada = input("\nIngrese la palabra cifrada que quiera descifrar: ")
        clave = int(input("Ingrese la clave numérica con la que quiere descifrar la palabra dada: "))
        palabra = descifrar(cifrada, clave)
        print(f"La palabra descifrada, con la clave: {clave}, es: {palabra}")

    if tarea == 3:
        print("Saliendo...")
        return

if __name__ == "__main__":
    main()