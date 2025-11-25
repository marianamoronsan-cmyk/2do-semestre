def registrar_usuario(usuarios):
    nuevo_usuario = input("Crea un nuevo usuario: ")
    if nuevo_usuario in usuarios:
        print("El usuario ya existe, intenta con otro.")
    else:
        nueva_contraseña = input("Crea una contraseña segura: ")
        usuarios[nuevo_usuario] = nueva_contraseña
        print(f"Usuario '{nuevo_usuario}' registrado con éxito.")
    return usuarios

def hacer_login(usuarios):
    usuario_ingresado = input("Introduce tu usuario: ")
    if usuario_ingresado not in usuarios:
        print("Usuario no encontrado. Por favor, regístrate primero.")
        return False
    contraseña_ingresada = input("Introduce tu contraseña: ")
    if usuarios[usuario_ingresado] == contraseña_ingresada:
        print(f"¡Bienvenido, {usuario_ingresado}!")
        return True
    else:
        print("Contraseña incorrecta. Intenta de nuevo.")
        return False

def mostrar_menu():
    print(""
    "=== Menú Principal ===")
    print("1. Iniciar sesión")
    print("2. Registrarse")
    print("3. Salir")

usuarios = {}

while True:
    mostrar_menu()
    opcion = input("Elige una opción: ")
    if opcion == '1':
        hacer_login(usuarios)
    elif opcion == '2':
        usuarios = registrar_usuario(usuarios)
    elif opcion == '3':
        print("Gracias por usar el programa. ¡Hasta luego!")
        break
    else:
        print("Opción inválida. Por favor, selecciona 1, 2 o 3.")
