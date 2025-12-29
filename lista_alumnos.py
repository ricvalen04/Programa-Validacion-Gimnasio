import conexion_database
import tkinter as tk
import subprocess
from tkinter import PhotoImage
from PIL import Image, ImageTk
 

def mostrar_pantalla(frame_contenido):
    # Limpiar el frame_contenido antes de cargar los nuevos widgets
    for widget in frame_contenido.winfo_children():
        widget.destroy()

    # Función para cargar alumnos en las listas
    def cargar_listas():
        # Obtener alumnos activos e inactivos
        alumnos_activos = conexion_database.listar_usuarios_activos()  # Suponiendo que retorna una lista de tuplas (nombre, apellido, días_restantes)
        alumnos_inactivos = conexion_database.listar_usuarios_inactivos()  # Suponiendo que retorna una lista de tuplas (nombre, apellido, días_inactivos)

        # Mostrar alumnos activos
        for i, alumno in enumerate(alumnos_activos):
            # Columna 1: Número de fila
            label_num = tk.Label(frame_alumnos_activos_canvas, text=f"{i + 1}", font=("Greyspark Sans Stamp", 20), bg="white", anchor="center")
            label_num.grid(row=i + 2, column=0, sticky="nsew", padx=5, pady=5)
            
            # Columna 2: Nombre
            label_nombre = tk.Label(frame_alumnos_activos_canvas, text=alumno[0], font=("Greyspark Sans Stamp", 20), bg="white", anchor="w")
            label_nombre.grid(row=i + 2, column=1, sticky="nsew", padx=5, pady=5)
            
            # Columna 3: Apellido
            label_apellido = tk.Label(frame_alumnos_activos_canvas, text=alumno[1], font=("Greyspark Sans Stamp", 20), bg="white", anchor="w")
            label_apellido.grid(row=i + 2, column=2, sticky="nsew", padx=5, pady=5)
            
            # Columna 4: Días Restantes
            label_dias = tk.Label(frame_alumnos_activos_canvas, text=alumno[2], font=("Greyspark Sans Stamp", 20), bg="white", anchor="center")
            label_dias.grid(row=i + 2, column=3, sticky="nsew", padx=5, pady=5)

        # Mostrar alumnos inactivos
        for i, alumno in enumerate(alumnos_inactivos):
            # Columna 1: Número de fila
            label_num = tk.Label(frame_alumnos_inactivos_canvas, text=f"{i + 1}", font=("Greyspark Sans Stamp", 20), bg="white", anchor="center")
            label_num.grid(row=i + 2, column=0, sticky="nsew", padx=5, pady=5)
            
            # Columna 2: Nombre
            label_nombre = tk.Label(frame_alumnos_inactivos_canvas, text=alumno[0], font=("Greyspark Sans Stamp", 20), bg="white", anchor="w")
            label_nombre.grid(row=i + 2, column=1, sticky="nsew", padx=5, pady=5)
            
            # Columna 3: Apellido
            label_apellido = tk.Label(frame_alumnos_inactivos_canvas, text=alumno[1], font=("Greyspark Sans Stamp", 20), bg="white", anchor="w")
            label_apellido.grid(row=i + 2, column=2, sticky="nsew", padx=5, pady=5)
            
            # Columna 4: Días Inactivos
            label_dias = tk.Label(frame_alumnos_inactivos_canvas, text=alumno[2], font=("Greyspark Sans Stamp", 20), bg="white", anchor="center")
            label_dias.grid(row=i + 2, column=3, sticky="nsew", padx=5, pady=5)

        # Actualizar la región del canvas para que se ajuste al contenido
        frame_alumnos_activos_canvas.update_idletasks()
        canvas_alumnos_activos.config(scrollregion=canvas_alumnos_activos.bbox("all"))
        frame_alumnos_inactivos_canvas.update_idletasks()
        canvas_alumnos_inactivos.config(scrollregion=canvas_alumnos_inactivos.bbox("all"))

    # Crear canvas para alumnos activos
    canvas_alumnos_activos = tk.Canvas(frame_contenido)
    canvas_alumnos_activos.configure(bg="white")
    scrollbar_activos = tk.Scrollbar(canvas_alumnos_activos, orient="vertical", command=canvas_alumnos_activos.yview)
    frame_alumnos_activos_canvas = tk.Frame(canvas_alumnos_activos, bg="white")
    canvas_alumnos_activos.configure(yscrollcommand=scrollbar_activos.set)

    # Crear canvas para alumnos inactivos
    canvas_alumnos_inactivos = tk.Canvas(frame_contenido)
    canvas_alumnos_inactivos.configure(bg="white")
    scrollbar_inactivos = tk.Scrollbar(canvas_alumnos_inactivos, orient="vertical", command=canvas_alumnos_inactivos.yview)
    frame_alumnos_inactivos_canvas = tk.Frame(canvas_alumnos_inactivos, bg="white")
    canvas_alumnos_inactivos.configure(yscrollcommand=scrollbar_inactivos.set)

    # Posicionar canvas y scrollbar en la ventana
    canvas_alumnos_activos.place(x=400, y=300, width=500, height=600)
    scrollbar_activos.pack(side="right", fill="y")
    canvas_alumnos_activos.create_window((0, 0), window=frame_alumnos_activos_canvas, anchor="nw")

    canvas_alumnos_inactivos.place(x=925, y=300, width=500, height=600)
    scrollbar_inactivos.pack(side="right", fill="y")
    canvas_alumnos_inactivos.create_window((0, 0), window=frame_alumnos_inactivos_canvas, anchor="nw")

    # Título de alumnos activos
    label_titulo_activos = tk.Label(frame_alumnos_activos_canvas, text="Alumnos Activos", bg="white", font=("Greyspark Sans Stamp", 30))
    label_titulo_activos.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

    # Encabezados para alumnos activos
    headers_activos = ["", "Nombre", "Apellido", "Días Restantes"]
    for col, header in enumerate(headers_activos):
        label_header = tk.Label(frame_alumnos_activos_canvas, text=header, bg="white", anchor="center", font=("Greyspark Sans Stamp", 25))
        label_header.grid(row=1, column=col, sticky="nsew", padx=5, pady=5)

    # Título de alumnos inactivos
    label_titulo_inactivos = tk.Label(frame_alumnos_inactivos_canvas, text="Alumnos Inactivos", bg="white", font=("Greyspark Sans Stamp", 30))
    label_titulo_inactivos.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

    # Encabezados para alumnos inactivos
    headers_inactivos = ["", "Nombre", "Apellido", "Días Inactivos"]
    for col, header in enumerate(headers_inactivos):
        label_header = tk.Label(frame_alumnos_inactivos_canvas, text=header, bg="white", anchor="center", font=("Greyspark Sans Stamp", 25))
        label_header.grid(row=1, column=col, sticky="nsew", padx=5, pady=5)

    # Llamar a la función para cargar las listas
    cargar_listas()


