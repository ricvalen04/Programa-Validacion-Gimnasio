import tkinter as tk
from tkinter import PhotoImage, messagebox
from PIL import Image, ImageTk
import os
import sys

# Importar módulos
import registrar_acceso
import registrar_alumno
import renovar_cuota
import lista_alumnos
import historial_acceso
import conexion_database
import reportes

# Función para obtener la ruta de recursos
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Función para cambiar pantallas dentro del frame_principal
def cambiar_pantalla(funcion_cargar_pantalla):
    for widget in frame_principal.winfo_children():
        widget.destroy()
    funcion_cargar_pantalla(frame_principal)

# Crear base de datos si no existe
conexion_database.crear_base_datos()

# Crear ventana principal
root = tk.Tk()
root.title("Gestión de Gimnasio")
ancho = root.winfo_screenwidth()
alto = root.winfo_screenheight()
root.geometry(f"{ancho}x{alto}")
background_path2 = resource_path("fondo2.png")
imagen_contenido = Image.open(background_path2)
img_contenido = ImageTk.PhotoImage(imagen_contenido)
frame_principal = tk.Label(root, image=img_contenido)
frame_principal.place(relx=0.5, rely=0.5, anchor="center", relwidth=1, relheight=1)

# Icono
image_path = resource_path("download.png")
imagen_logo = PhotoImage(file=image_path)
root.iconphoto(True, imagen_logo)

# Frame cabecera (fijo)
frame_cabecera = tk.Frame(root, bg="red")
frame_cabecera.pack(side="top", fill="x")

# Botones para cambiar pantallas
pantallas = [
    ("REGISTRAR ACCESO", registrar_acceso.mostrar_pantalla),
    ("REGISTRAR ALUMNO", registrar_alumno.mostrar_pantalla),
    ("RENOVAR ALUMNO", renovar_cuota.mostrar_pantalla),
    ("LISTA DE ALUMNOS", lista_alumnos.mostrar_pantalla),
    ("HISTORIAL DE ACCESOS", historial_acceso.mostrar_pantalla)
]

for i, (nombre, funcion) in enumerate(pantallas):
    boton = tk.Button(
        frame_cabecera,
        text=nombre,
        command=lambda funcion=funcion: cambiar_pantalla(funcion),
        font=("Greyspark Sans Stamp", 16),
        bg="black",
        fg="white",
        relief="flat",
        width=23,
        cursor="hand2",
    )
    boton.bind("<Enter>", lambda event, b=boton: b.config(bg="white",fg="black"))
    boton.bind("<Leave>", lambda event, b=boton: b.config(bg="black",fg="white"))
    boton.grid(row=0, column=i, padx=10, pady=10)

# Boton para generar reportes
btn_generar_reportes = tk.Button(frame_cabecera, 
                                 text="GENERAR REPORTE", 
                                 font=("Greyspark Sans Stamp", 16), 
                                 bg="black", 
                                 fg="white", 
                                 relief="flat", 
                                 cursor="hand2", 
                                 command=reportes.generar_reportes)
btn_generar_reportes.bind("<Enter>", lambda event, b=btn_generar_reportes: b.config(bg="white",fg="black"))
btn_generar_reportes.bind("<Leave>", lambda event, b=btn_generar_reportes: b.config(bg="black",fg="white"))
btn_generar_reportes.grid(row=0, column=5, padx=10, pady=10)

# Cargar pantalla inicial
cambiar_pantalla(registrar_acceso.mostrar_pantalla)

root.mainloop()
