usuarios = {}
publicaciones = []
likes = []
comentarios = []
seguimientos = []

class Persona:
    def __init__(self, nombre, correo, edad, ubicacion):
        self._nombre = nombre
        self._correo = correo
        self._edad = edad
        self._ubicacion = ubicacion

    def es_mayor_de_edad(self):
        return self._edad >= 16

class Usuario(Persona):
    def __init__(self, nombre, correo, contrasena, edad, biografia, ubicacion):
        super().__init__(nombre, correo, edad, ubicacion)
        self.__contrasena = contrasena
        self._biografia = biografia

    def validar_datos(self):
        return all([self._nombre, self._correo, self.__contrasena]) and self.es_mayor_de_edad()

    def cambiar_contrasena(self, nueva_contrasena):
        self.__contrasena = nueva_contrasena
        print("Contraseña actualizada.")

    def verificar_contrasena(self, contrasena):
        return self.__contrasena == contrasena

class Publicacion:
    def __init__(self, autor, contenido):
        self._autor = autor
        self._contenido = contenido

class Like:
    def __init__(self, usuario, publicacion):
        self._usuario = usuario
        self._publicacion = publicacion

class Comentario:
    def __init__(self, usuario, publicacion, contenido):
        self._usuario = usuario
        self._publicacion = publicacion
        self._contenido = contenido

class Seguimiento:
    def __init__(self, seguidor, seguido):
        self._seguidor = seguidor
        self._seguido = seguido

def registrar_usuario():
    nombre = input("Nombre: ")
    correo = input("Correo: ")
    contrasena = input("Contraseña: ")
    edad = int(input("Edad: "))
    ubicacion = input("Ubicación: ")
    bio = input("Biografía: ")

    nuevo_usuario = Usuario(nombre, correo, contrasena, edad, bio, ubicacion)
    if nuevo_usuario.validar_datos():
        usuarios[correo] = nuevo_usuario
        print(f"Usuario {nombre} registrado con éxito.")
    else:
        print("Datos inválidos. No se pudo registrar.")

def iniciar_sesion():
    correo = input("Correo: ")
    contrasena = input("Contraseña: ")

    if correo in usuarios and usuarios[correo].verificar_contrasena(contrasena):
        print(f"¡Bienvenido/a {usuarios[correo]._nombre}!")
        menu_usuario(usuarios[correo])
    else:
        print("Correo o contraseña incorrectos.")

def menu_usuario(usuario):
    while True:
        print("QUE DESEAS HACER HOY")
        print("1. Ver publicaciones")
        print("2. Crear publicación")
        print("3. Dar like a una publicación")
        print("4. Comentar una publicación")
        print("5. Seguir usuario")
        print("6. Ver a quién sigues")
        print("7. Ver tus seguidores")
        print("8. Cambiar contraseña")
        print("9. Cerrar sesión")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            if publicaciones:
                for i, pub in enumerate(publicaciones):
                    print(f"{i+1}. {pub._autor._nombre}: {pub._contenido}")
            else:
                print("No hay publicaciones.")
        elif opcion == "2":
            contenido = input("Escribe tu publicación: ")
            publicaciones.append(Publicacion(usuario, contenido))
            print("Publicación guardada.")
        elif opcion == "3":
            nombre = input("¿A qué usuario quieres darle like?: ")
            encontrado = False
            for pub in publicaciones:
                if pub._autor._nombre == nombre:
                    likes.append(Like(usuario, pub))
                    print(f"Has dado like a la publicación de {nombre}")
                    encontrado = True
                    break
            if not encontrado:
                print("Usuario no encontrado o sin publicaciones.")
        elif opcion == "4":
            nombre = input("¿A qué usuario quieres comentar?: ")
            encontrado = False
            for pub in publicaciones:
                if pub._autor._nombre == nombre:
                    texto = input("Escribe tu comentario: ")
                    comentarios.append(Comentario(usuario, pub, texto))
                    print(f"Comentario añadido a la publicación de {nombre}")
                    encontrado = True
                    break
            if not encontrado:
                print("Usuario no encontrado o sin publicaciones.")
        elif opcion == "5":
            nombre = input("¿A quién deseas seguir?: ")
            for u in usuarios.values():
                if u._nombre == nombre:
                    seguimientos.append(Seguimiento(usuario, u))
                    print(f"Ahora sigues a {nombre}")
                    break
            else:
                print(f"No puedes seguir a {nombre} porque aun no está registrado")
        elif opcion == "6":
            mostrar_seguidos(usuario)
        elif opcion == "7":
            mostrar_seguidores(usuario)
        elif opcion == "8":
            nueva = input("Nueva contraseña: ")
            usuario.cambiar_contrasena(nueva)
        elif opcion == "9":
            print("Sesión cerrada.")
            break
        else:
            print("Opción inválida.")

def mostrar_seguidos(usuario):
    print("Usuarios que sigues:")
    encontrados = False
    for seg in seguimientos:
        if seg._seguidor == usuario:
            print(f"- {seg._seguido._nombre} ({seg._seguido._correo})")
            encontrados = True
    if not encontrados:
        print("No sigues a nadie aún.")

def mostrar_seguidores(usuario):
    print("Tus seguidores:")
    encontrados = False
    for seg in seguimientos:
        if seg._seguido == usuario:
            print(f"- {seg._seguidor._nombre} ({seg._seguidor._correo})")
            encontrados = True
    if not encontrados:
        print("Nadie te sigue aún.")

# Datos de ejemplo
usuarios["juan@examen.com"] = Usuario("juan", "juan@examen.com", "1234", 20, "Me gusta la tecnología", "México")
usuarios["ana@examen.com"] = Usuario("ana", "ana@examen.com", "abcd", 22, "Amante del arte", "Chile")
usuarios["luis@examen.com"] = Usuario("luis", "luis@examen.com", "pass", 18, "Explorador", "Argentina")

while True:
    print("\n--- BIENVENIDO A PRISMA ---")
    print("1. Iniciar sesión")
    print("2. Registrarse")
    print("3. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        iniciar_sesion()
    elif opcion == "2":
        registrar_usuario()
    elif opcion == "3":
        print("¡Hasta luego!")
        break
    else:
        print("Opción inválida.")
        