import json
import sqlite3
import os

def cargar_datos():
    db_file = 'database.db'
    sql_file = 'BD.sql'
    json_file = 'posts.json'
    
    # Conectar a la base de datos (se crea si no existe)
    try:
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        print(f"Conectado a la base de datos: {db_file}")
    except sqlite3.Error as e:
        print(f"Error conectando a la base de datos: {e}")
        return

    # Leer y ejecutar el script SQL para crear la tabla
    try:
        if os.path.exists(sql_file):
            with open(sql_file, 'r') as f:
                sql_script = f.read()
            cursor.executescript(sql_script)
            print("Tabla 'posts' verificada/creada correctamente.")
        else:
            print(f"Error: No se encontró el archivo {sql_file}")
            conn.close()
            return
    except sqlite3.Error as e:
        print(f"Error ejecutando el script SQL: {e}")
        conn.close()
        return

    # Leer el archivo JSON e insertar datos
    try:
        if os.path.exists(json_file):
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            print(f"Leídos {len(data)} registros del archivo JSON.")
            
            count = 0
            for item in data:
                # Verificar si el registro ya existe para evitar duplicados (opcional pero totalmente util para evitar datos copiados (y))
                cursor.execute("SELECT id FROM posts WHERE id = ?", (item['id'],))
                if cursor.fetchone() is None:
                    cursor.execute('''
                        INSERT INTO posts (id, userId, title, body)
                        VALUES (?, ?, ?, ?)
                    ''', (item['id'], item['userId'], item['title'], item['body']))
                    count += 1
            
            conn.commit()
            print(f"Se insertaron {count} nuevos registros correctamente.")
        else:
            print(f"Error: No se encontró el archivo {json_file}")
    except json.JSONDecodeError as e:
        print(f"Error decodificando el JSON: {e}")
    except sqlite3.Error as e:
        print(f"Error insertando datos: {e}")
    finally:
        conn.close()
        print("Conexión cerrada.")

if __name__ == "__main__":
    cargar_datos()
