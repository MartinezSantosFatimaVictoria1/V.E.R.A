from conexionBD import Conexiones
from tkinter import *
from tkinter import messagebox
import mysql.connector


class Consulta_vehiculos:
    def reg_vehiculos(marca, modelo, color, placa, anio, id_usuario):
        try:
            conexion_bd = Conexiones()
            conexion, cursor = conexion_bd.conexion_bd()
            
            if conexion and cursor:
                sql = """
                INSERT INTO vehiculos (marca, modelo, color, placa, anio, id_usuario)
                VALUES (%s, %s, %s, %s, %s, %s)
                """
                valores = (marca, modelo, color, placa, anio, id_usuario)
                cursor.execute(sql, valores)
                conexion.commit()
                cursor.close()
                conexion.close()
                messagebox.showinfo("Éxito", "Vehículo registrado correctamente")
                return True
        except Exception as e:
            messagebox.showerror("Error de BD", f"No se pudo guardar vehículo: {e}")
            return False
    
