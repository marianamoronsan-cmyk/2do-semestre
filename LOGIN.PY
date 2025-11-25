usuarios = {
    "mariana": ("onichan12", "mariana@gmail.com"),
    "luz": ("mocos7", "luz@gmail.com"),
    "keiner": ("gay.01", "keiner@gmail.com")
}

auditoria = []

usuario = input("Usuario: ")
password = input("Contraseña: ")

if usuario in usuarios:
  
    datos = usuarios[usuario]
    if password == datos[0]:
        print(f" Bienvenido {usuario}")
        print(f"Correo registrado: {datos[1]}")
        auditoria.append(f"{usuario} inició sesión correctamente")
    else:
        print("Contraseña incorrecta")
        auditoria.append(f"Intento fallido de {usuario} (contraseña incorrecta)")
else:
    print("El usuario no existe en el sistema")
    auditoria.append(f"Intento fallido con usuario inexistente: {usuario}")
