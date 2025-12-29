import conexion_database
import tkinter as tk
import subprocess
from tkinter import PhotoImage, messagebox
from PIL import Image, ImageTk
from datetime import datetime 


def mostrar_pantalla(frame_contenido):
    # Limpiar el frame_contenido antes de cargar los nuevos widgets
    for widget in frame_contenido.winfo_children():
        widget.destroy()

    def cargar_alumnos_por_fecha():
        # Obtener la fecha indicada en el entry
        fecha_seleccionada = entry_fecha.get()
        try:
            # Verificar que la fecha esté en formato válido (YYYY-MM-DD)
            datetime.strptime(fecha_seleccionada, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingrese una fecha válida en formato YYYY-MM-DD.")
            return

        # Limpiar la tabla antes de agregar nuevos datos
        for widget in frame_tabla.winfo_children():
            widget.destroy()

        # Encabezados de la tabla
        encabezados = ["#", "ID Usuario", "Nombre", "Apellido", "Fecha y Hora"]
        for col, encabezado in enumerate(encabezados):
            label_encabezado = tk.Label(frame_tabla, text=encabezado, font=("Greyspark Sans Stamp", 30), bg="white", relief="solid", padx=5, pady=5)
            label_encabezado.grid(row=0, column=col, sticky="nsew")

        # Obtener la lista de alumnos que ingresaron en la fecha indicada
        alumnos = conexion_database.listar_accesos(fecha_seleccionada)  
        # Agregar los datos de los alumnos
        for i, alumno in enumerate(alumnos):
            id_acceso, id_usuario, nombre, apellido, fecha_hora = alumno
            datos = [i + 1, id_usuario, nombre, apellido, fecha_hora]
            for col, dato in enumerate(datos):
                label_dato = tk.Label(frame_tabla, text=dato, font=("Greyspark Sans Stamp", 25), bg="white", relief="solid", padx=5, pady=5)
                label_dato.grid(row=i + 1, column=col, sticky="nsew")

    # Crear frame principal para la sección de alumnos por fecha
    frame_alumnos_fecha = tk.Frame(frame_contenido, bg="white", bd=5, relief="solid")
    frame_alumnos_fecha.place(relx=0.5,rely=0.5, width=1000, height=600,anchor="center")

    # Título
    label_titulo = tk.Label(frame_alumnos_fecha, text="Alumnos que ingresaron al gimnasio en fecha", font=("Greyspark Sans Stamp", 30), bg="white")
    label_titulo.pack(pady=10)

    # Frame para la fecha y el botón
    frame_fecha = tk.Frame(frame_alumnos_fecha, bg="white")
    frame_fecha.pack(pady=10)

    # Label y Entry para la fecha
    label_fecha = tk.Label(frame_fecha, text="Fecha (YYYY-MM-DD):", font=("Greyspark Sans Stamp", 30), bg="white")
    label_fecha.grid(row=0, column=0, padx=5)

    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    entry_fecha = tk.Entry(frame_fecha, font=("Greyspark Sans Stamp", 25), width=15)
    entry_fecha.insert(0, fecha_actual)
    entry_fecha.grid(row=0, column=1, padx=5)

    # Botón para cargar alumnos
    btn_cargar = tk.Button(frame_fecha, text="Cargar Alumnos", font=("Greyspark Sans Stamp", 30), bg="white", fg="black", command=cargar_alumnos_por_fecha, cursor="hand2")
    btn_cargar.grid(row=0, column=2, padx=5)
    btn_cargar.bind("<Enter>", lambda event, b=btn_cargar: b.config(bg="red"))
    btn_cargar.bind("<Leave>", lambda event, b=btn_cargar: b.config(bg="white"))

    # Crear el canvas y el scrollbar
    canvas_alumnos = tk.Canvas(frame_alumnos_fecha)
    scrollbar = tk.Scrollbar(frame_alumnos_fecha, orient="vertical", command=canvas_alumnos.yview)
    canvas_alumnos.config(yscrollcommand=scrollbar.set,bg="white")

    # Crear un frame dentro del canvas para contener la tabla
    frame_tabla = tk.Frame(canvas_alumnos, bg="white")

    # Agregar el frame de la tabla al canvas
    canvas_alumnos.create_window((0, 0), window=frame_tabla, anchor="nw")
    canvas_alumnos.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Configurar el tamaño del canvas automáticamente con el contenido
    def on_frame_configure(event):
        canvas_alumnos.config(scrollregion=canvas_alumnos.bbox("all"))

    frame_tabla.bind("<Configure>", on_frame_configure)

    # Cargar los datos del día actual al iniciar
    cargar_alumnos_por_fecha()


