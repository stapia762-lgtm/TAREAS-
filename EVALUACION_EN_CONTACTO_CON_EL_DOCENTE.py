import secrets
import string

# Funcion para solicitar respuestas de si o no
def seleccionar_opcion(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()

        if respuesta in ("sí", "no"):
            return respuesta == "sí"
        
        print("Opción incorrecta. Escriba sí o no.")

# Funcion para generar contraseñas seguras
def generar_contrasena(longitud, mayusculas, minusculas, numeros, simbolos):

    caracteres = ""
    obligatorios = []

    if mayusculas:
        caracteres += string.ascii_uppercase
        obligatorios.append(secrets.choice(string.ascii_uppercase))

    if minusculas:
        caracteres += string.ascii_lowercase
        obligatorios.append(secrets.choice(string.ascii_lowercase))

    if numeros:
        caracteres += string.digits
        obligatorios.append(secrets.choice(string.digits))

    if simbolos:
        simbolos_disponibles = "!@#$&*+-_¡"
        caracteres += simbolos_disponibles
        obligatorios.append(secrets.choice(simbolos_disponibles))

    if longitud < len(obligatorios):
        raise ValueError("La longitud de la contraseña no permite incluir todas las categorias.")

# Completar la longitud solicitada de la contraseña
    restantes = [secrets.choice(caracteres) for _ in range(longitud - len(obligatorios))]

    contrasena = obligatorios + restantes
    #Mezclar los caracteres
    secrets.SystemRandom().shuffle(contrasena)
    return "".join(contrasena)

# Función principal del programa   
def main():
    print("\n======================================")
    print("    GENERADOR SEGURO DE CONTRASEÑAS")
    print("======================================")

    while True:

    #Solicitar y validar la longitud
        try:
            longitud = int(input("\nIngrese la longitud (8 a 64) : "))

            if not 8 <= longitud <= 64:
                print("La longitud debe estar entre 8 y 64.")
                continue

        except ValueError:
            print("Error: Ingrese un número entero.")
            continue

        # Seleccionar las tipos de caracteres
        mayusculas = seleccionar_opcion("Incluir letras mayúsculas? (s/n): ")

        minusculas = seleccionar_opcion("Incluir letras minúsculas? (s/n): ")

        numeros = seleccionar_opcion("Incluir números? (s/n): ")

        simbolos = seleccionar_opcion("Incluir símbolos? (s/n): ")

        # Validar que exista al menos una categoría seleccionada
        if not any([mayusculas, minusculas, numeros, simbolos]):
            print("Debe seleccionar al menos una categoría.")
            continue

        # Generar la contraseña
        contrasena = generar_contrasena(longitud, mayusculas, minusculas, numeros, simbolos)


        # Mostrar el resultado
        print("\n======================================")
        print("CONTRASEÑA GENERADA: ")
        print(contrasena)
        print("======================================")
    
        # Preguntar si desea repetir
        otra = seleccionar_opcion("\n¿Desea generar otra contraseña? (s/n): ")
    
        if not otra:
            print("\nGracias por utilizar el programa. ¡Hasta pronto! ")
            break
    
if __name__ == "__main__":
    main()


