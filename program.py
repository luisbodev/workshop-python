access = False

while not access:
    user = input("Ingrese su nombre de usuario: ")
    password = input("Ingrese su contraseña: ")


    if user == "moises" and password == "123456":
        print("¡Bienvenido, administrador!")
        access = True
    else:
        print("Usuario o contraseña incorrectos. Acceso denegado.") 