import secrets
import string

# Funcion para solicitar respuestas de si o no
def seleccionar_opcion(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()

        if respuesta in ("s", "n"):
            return respuesta == "s"
        
        print("Opción incorrecta. Escriba s o n.")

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
    secrets.SystemRandom().shuffle(contrasena)
    return "".join(contrasena)   
