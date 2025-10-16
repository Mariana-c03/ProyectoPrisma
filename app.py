#.\venv\Scripts\Activate
import pyodbc # Para conectar a SQL server
from flask import Flask, flash, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key' # Necesario para usar flash

# Conexión a la base de datos
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 18 for SQL Server};'
    'SERVER=DESKTOP-D1UIE6I;'  #servidor SQL Server
    'DATABASE=Prisma;'  #base de datos
    'UID=sa;'  #usuario SQL Server
    'PWD=110302;'  #contraseña SQL Server
    'TrustServerCertificate=yes;'  #Aceptar certificados
    'Encrypt=no;'  #Deshabilitar encriptación
)

# Clase base
class Persona:
    def __init__(self, nombre, correo, edad, ubicacion):
        self._nombre = nombre
        self._correo = correo
        self._edad = int(edad)
        self._ubicacion = ubicacion

    def es_mayor_de_edad(self):
        return self._edad >= 16 # Solo mayores de 16 pueden registrarse
    
# Clase usuario(hereda de persona)
class Usuario(Persona):
    def __init__(self, nombre, correo, contrasena, edad, biografia, ubicacion):
        super().__init__(nombre, correo, edad, ubicacion)
        self.__contrasena = contrasena # Contraeña Privada
        self._biografia = biografia

    def validar_datos(self):
        # Validar que los campos no esten vacios y sea mayor de edad
        if not all([self._nombre, self._correo, self.__contrasena]):
            return False
        if not self.es_mayor_de_edad():
            return False
        return True

    def cambiar_contrasena(self, nueva_contrasena):
        self.__contrasena = nueva_contrasena
        print("La contraseña ha sido cambiada exitosamente.")

# Clase para publicaciones
class Publicacion:
    def __init__(self, id_usuario, contenido):
        self._id_usuario = id_usuario
        self._contenido = contenido

    def guardar(self):
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Publicaciones (PubIdUsuario, PubContenido)
            VALUES (?, ?)
        """, (self._id_usuario, self._contenido))
        conn.commit()

# Clase para likes
class Like:
    def __init__(self, id_usuario, id_publicacion):
        self._id_usuario = id_usuario
        self._id_publicacion = id_publicacion

    def dar_like(self):
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Likes (LikIdUsuarios, LikIdPublicacion)
            VALUES (?, ?)
        """, (self._id_usuario, self._id_publicacion))
        conn.commit()

# Clase para comentarios
class Comentario:
    def __init__(self, id_usuario, id_publicacion, contenido):
        self._id_usuario = id_usuario
        self._id_publicacion = id_publicacion
        self._contenido = contenido

    def guardar_en_bd(self):
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Comentarios (ComIdUsuario, ComIdPublicacion, ComContenido)
            VALUES (?, ?, ?)
        """, (self._id_usuario, self._id_publicacion, self._contenido))
        conn.commit()

# Clase para seguir a otros usuarios
class Seguimiento:
    def __init__(self, id_seguidor, id_seguido):
        self._id_seguidor = id_seguidor
        self._id_seguido = id_seguido

    def seguir(self):
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Seguidores (SegIdSeguidor, SegIdSeguido)
            VALUES (?, ?)
        """, (self._id_seguidor, self._id_seguido))
        conn.commit()

# Ruta: Pagina de registro
@app.route('/')
def index():
    return render_template('Registro.html')  # carga formulario de registro

# Ruta: Pagina inicio de sesion
@app.route('/iniciar-sesion')
def inicio_sesion():
    return render_template('Iniciosesion.html')

# Ruta: Registro de usuario
@app.route('/register', methods=['POST'])
def register():
    # Obtener los datos del formulario
    nombre = request.form['nombre']
    correo = request.form['correo']
    contrasena = request.form['contrasena']
    edad = request.form['edad']
    biografia = request.form['biografia']
    ubicacion = request.form['ubicacion']

    # Validar campos obligatorios
    if not nombre or not correo or not contrasena or not edad:
        flash('Por favor complete todos los campos obligatorios.')
        return redirect(url_for('index'))
    
    # Verificar si el correo ya esta registrado
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Usuarios WHERE UsuCorreo = ?", (correo,))
    if cursor.fetchone():
        flash('Este correo ya está registrado. ¿Quieres iniciar sesion?')
        return redirect(url_for('inicio_sesion')) # Redirige a la pagina de iniciar sesion

    # Insertar los datos en la base de datos
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Usuarios (UsuNombre, UsuCorreo, UsuContrasena, UsuEdad, UsuBiografia, UsuUbicacion)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nombre, correo, contrasena, edad, biografia, ubicacion))
    conn.commit()  # Confirmar la transacción

    # Redirigir al usuario a otra página (puedes cambiarla por la página de inicio o una confirmación)
    flash('Registro exitoso. Ya puedes iniciar sesion.')
    return redirect(url_for('inicio_sesion'))

# Ruta: Inicio de sesion
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        correo = request.form['correo']
        contrasena = request.form['contrasena']

        cursor = conn.cursor()
        cursor.execute("SELECT UsuNombre, UsuContrasena FROM Usuarios WHERE UsuCorreo = ?", (correo,))
        usuario = cursor.fetchone()

        if usuario:
            nombre_usuario, contrasena_bd = usuario
            if contrasena == contrasena_bd:
                session['usuario'] = nombre_usuario  # Guardar en sesión
                flash(f'Bienvenido {nombre_usuario}')
                return redirect(url_for('pagina_principal'))
            else:
                flash('Contraseña incorrecta.')
        else:
            flash('Correo no registrado.')

        return redirect(url_for('login'))  # En caso de error, vuelve al formulario

    # Si el método es GET, muestra el formulario
    return render_template('Iniciosesion.html')

# Ruta: Pagina principal despues de iniciar sesion
@app.route('/prisma')
def pagina_principal():
    if 'usuario' in session:
        return render_template('Prisma.html', Usuario=session['usuario'])
    else:
        flash('Primero debes iniciar sesión.')
        return redirect(url_for('inicio_sesion'))

# Ruta: Cerrar sesion
@app.route('/logout')
def logout():
    session.pop('usuario', None) # Eliminar sesion
    flash('Sesión cerrada exitosamente.')
    return redirect(url_for('inicio_sesion'))

# Ejecutar servidor
if __name__ == '__main__':
    app.run(debug=True)



