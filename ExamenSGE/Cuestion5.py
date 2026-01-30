class Usuario:
    def __init__(self, nombre, contraseña):
        self.__nombre = nombre
        self.__contraseña = contraseña

    def iniciar_sesion(self, nombre, contraseña):
        intentos = 3
        while intentos > 0:
            if nombre == self.__nombre and contraseña == self.__contraseña:
                print("Inicio de sesión exitoso.")
                return True
            else:
                intentos -= 1
                print(f"Credenciales incorrectas. Te quedan {intentos} intentos.")
                if intentos == 0:
                    print("Has agotado todos los intentos. Acceso bloqueado.")
                    return False
                nombre = input("Ingrese el nombre de usuario: ")
                contraseña = input("Ingrese la contraseña: ")

print("Creemos el usuario primero: \n")
nombre = input("Ingrese el nombre de usuario: ")
contraseña = input("Ingrese la contraseña: ")
usuario = Usuario(nombre, contraseña)

print("\nAhora, inicie sesión: \n")
nombresesion = input("Ingrese el nombre de usuario: ")
contraseñasesion = input("Ingrese la contraseña: ")
usuario.iniciar_sesion(nombresesion, contraseñasesion)