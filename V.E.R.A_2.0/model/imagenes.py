from conexionBD import Conexiones
from tkinter import *
from tkinter import messagebox
import mysql.connector


class Consultar_imagenes:
    def imagenes(imagen,tipo,fecha,hora,id_vehiculo):
        try:
            print(f"🔧 Intentando registrar imagen para vehículo ID: {id_vehiculo}")
            
            conexion_bd = Conexiones()
            conexion, cursor = conexion_bd.conexion_bd()
                
            if conexion is None or cursor is None:
                    print("❌ No hay conexión a BD")
                    return False
                
            sql = "INSERT INTO imagenes (imagen, tipo, fecha, hora, id_vehiculo) VALUES (%s, %s, %s, %s, %s)"
            valores = (imagen, tipo, fecha, hora, id_vehiculo)
                
            cursor.execute(sql, valores)
            conexion.commit()
            cursor.close()
            conexion.close()
                
            print("✅ Imagen registrada correctamente")
            messagebox.showinfo("Éxito", "Imagen registrada correctamente")
            return True
                
        except Exception as e:
            print(f"❌ Error en reg_imagenes: {e}")
            messagebox.showerror("Error de BD", f"No se pudo guardar imagen: {e}")
        return False

    