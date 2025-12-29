import sqlite3
from datetime import datetime,date

# Conexión a la base de datos
def crear_base_datos():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Crear tabla usuarios
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            nro_celular TEXT NOT NULL UNIQUE,
            fecha_inicio DATE NOT NULL,
            fecha_fin DATE NOT NULL
        );
    """)

    # Crear tabla accesos
    cursor.execute("""
       CREATE TABLE IF NOT EXISTS acceso (
            id_acceso INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            fecha_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_usuario) REFERENCES usuarios (id_usuario)
        );
    """)

    conn.commit()
    conn.close()
    print("Base de datos creada correctamente.")

# Llamar a la función
if __name__ == "__main__":
    crear_base_datos()

# Inserta el usuario nuevo a la base de datos 
def insertar_usuario(id_usuario, nombre, apellido, nro_celular, fecha_inicio, fecha_fin):
    try:
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        
        cursor.execute("""
            INSERT INTO usuarios (id_usuario, nombre, apellido, nro_celular, fecha_inicio, fecha_fin)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (id_usuario, nombre, apellido, nro_celular, fecha_inicio, fecha_fin))
        
        connection.commit()
        print("Usuario registrado correctamente.")
    except sqlite3.Error as e:
        print("Error al insertar usuario:", e)
    finally:
        connection.close()

# Verificar si el usuario ya existe
def usuario_existe(id_usuario):
    # Conectar a la base de datos
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Consulta SQL para verificar si el id_usuario ya existe
    cursor.execute("SELECT COUNT(*) FROM usuarios WHERE id_usuario = ?", (id_usuario,))
    
    # Obtener el resultado de la consulta
    resultado = cursor.fetchone()
    
    # Si el resultado es mayor que 0, significa que ya existe
    if resultado[0] > 0:
        conn.close()
        return True
    
    conn.close()
    return False

# Buscar nombre del usuario
def buscar_nombre(id_usuario):
    try:
        # Conectar a la base de datos
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Consulta SQL para encontrar el nombre del usuario
        cursor.execute("SELECT nombre FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        nombre = cursor.fetchone()
        return nombre[0]
    finally:
        conn.close()

# Buscar apellido del usuario
def buscar_apellido(id_usuario):
    try:
        # Conectar a la base de datos
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Consulta SQL para encontrar el apellido del usuario
        cursor.execute("SELECT apellido FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        apellido = cursor.fetchone()
        return apellido[0]
    finally:
        conn.close()

# Lista de usuarios en la base de datos
def listar_usuarios_activos():
    try:
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        fecha_actual = date.today().strftime("%Y-%m-%d")
        cursor.execute("SELECT nombre,apellido,fecha_fin FROM usuarios WHERE fecha_fin >= ? ORDER BY fecha_fin",(fecha_actual,))
        usuarios = cursor.fetchall()

        lista_de_usuarios = [(usuario[0], usuario[1], (datetime.strptime(usuario[2],"%Y-%m-%d").date()-datetime.strptime(fecha_actual,"%Y-%m-%d").date()).days) for usuario in usuarios] 

        return lista_de_usuarios
    except sqlite3.Error as e:
        print("Error al listar usuarios:", e)
    finally:
        connection.close()

def listar_usuarios_inactivos():
    try:
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        fecha_actual = date.today().strftime("%Y-%m-%d")
        cursor.execute("SELECT nombre,apellido,fecha_fin FROM usuarios WHERE fecha_fin < ?",(fecha_actual,))
        usuarios = cursor.fetchall()

        lista_de_usuarios = [(usuario[0], usuario[1], abs((datetime.strptime(usuario[2],"%Y-%m-%d").date()-datetime.strptime(fecha_actual,"%Y-%m-%d").date()).days)) for usuario in usuarios] 

        return lista_de_usuarios
    except sqlite3.Error as e:
        print("Error al listar usuarios:", e)
    finally:
        connection.close()

# Actualizar informacion de usuario
def actualizar_usuario(id_usuario, nro_celular=None, fecha_fin=None):
    try:
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        
        # Construir consulta dinámica según los datos proporcionados
        if nro_celular and fecha_fin:
            cursor.execute("""
                UPDATE usuarios
                SET nro_celular = ?, fecha_fin = ?
                WHERE id_usuario = ?
            """, (nro_celular, fecha_fin, id_usuario))
        elif nro_celular:
            cursor.execute("""
                UPDATE usuarios
                SET nro_celular = ?
                WHERE id_usuario = ?
            """, (nro_celular, id_usuario))
        elif fecha_fin:
            cursor.execute("""
                UPDATE usuarios
                SET fecha_fin = ?
                WHERE id_usuario = ?
            """, (fecha_fin, id_usuario))
        
        connection.commit()
        print("Usuario actualizado correctamente.")
    except sqlite3.Error as e:
        print("Error al actualizar usuario:", e)
    finally:
        connection.close()

# Eliminar usuario de la base de datos
def eliminar_usuario(id_usuario):
    try:
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        
        cursor.execute("DELETE FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        connection.commit()
        print("Usuario eliminado correctamente.")
    except sqlite3.Error as e:
        print("Error al eliminar usuario:", e)
    finally:
        connection.close()

# Registrar acceso de usuario al gimnasio
def registrar_acceso(id_usuario):
    try:
        # Conectar a la base de datos
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        
        # Verificar si el usuario existe y obtener su nombre y apellido
        cursor.execute("SELECT nombre, apellido, fecha_fin FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        usuario = cursor.fetchone()

        if usuario:
            nombre, apellido, fecha_fin = usuario
            fecha_fin = datetime.strptime(fecha_fin, "%Y-%m-%d").date()
            fecha_actual = datetime.today().date()

            # Validar si la fecha de acceso es válida
            if fecha_actual <= fecha_fin:
                fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Insertar en la tabla acceso
                cursor.execute("""
                    INSERT INTO acceso (id_usuario, nombre, apellido, fecha_hora)
                    VALUES (?, ?, ?, ?)
                """, (id_usuario, nombre, apellido, fecha_hora))
                
                connection.commit()
                return True, (fecha_fin - fecha_actual).days
            else:
                return False, None
        else:
            return False, None
    except sqlite3.Error as e:
        print("Error al registrar acceso:", e)
    finally:
        # Cerrar la conexión a la base de datos
        connection.close()

# Listar accesos registrados
def listar_accesos(fecha):
    try:
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()

        cursor.execute("SELECT id_acceso, id_usuario, nombre, apellido, fecha_hora FROM acceso WHERE DATE(fecha_hora) = ?",(fecha,))
        accesos = cursor.fetchall()

        return accesos
    except sqlite3.Error as e:
        print("Error al listar accesos:", e)
    finally:
        connection.close()

# Buscar usuario en la base de datos
def buscar_usuario(id_usuario):
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT id_usuario,nombre,apellido,nro_celular,fecha_inicio,fecha_fin FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        
        resultado = cursor.fetchone()
        return resultado
    finally:
        conn.close()

# Actualizar fecha fin de usuario
def actualizar_pago(id_usuario, nueva_fecha_fin):
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute( "UPDATE usuarios SET fecha_fin = ? WHERE id_usuario = ?", (nueva_fecha_fin, id_usuario))
        conn.commit()
    finally:
        conn.close()