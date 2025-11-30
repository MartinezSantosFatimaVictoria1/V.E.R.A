from conexionBD import Conexiones
from tkinter import *
from tkinter import messagebox
import mysql.connector

class Consultas_usuarios:
    def registrar_usuario(nombre, apellido_paterno, apellido_materno, tipo, estado):
        try:
            conexion_bd = Conexiones()
            conexion, cursor = conexion_bd.conexion_bd()  # Nombres correctos
            
            if conexion and cursor:
                sql = """
                INSERT INTO usuarios (nombre, apellido_paterno, apellido_materno, tipo, estado)
                VALUES (%s, %s, %s, %s, %s)
                """
                valores = (nombre, apellido_paterno, apellido_materno, tipo, estado)
                cursor.execute(sql, valores)
                conexion.commit()
                cursor.close()
                conexion.close()
                messagebox.showinfo("Éxito", "Usuario registrado correctamente")
                return True
        except Exception as e:
            messagebox.showerror("Error de BD", f"No se pudo guardar usuario: {e}")
            return False

      
