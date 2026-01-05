import tkinter as tk
import conexion_database  
import subprocess
from tkinter import messagebox, ttk
from datetime import date,datetime 
from dateutil.relativedelta import relativedelta 
from PIL import Image, ImageTk

def mostrar_pantalla(frame_contenido):
    # Limpiar el frame_contenido antes de cargar los nuevos widgets
    for widget in frame_contenido.winfo_children():
        widget.destroy()
        
    # Función para insertar un usuario
    def insertar_usuario():
        id_usuario = entry_id_usuario.get()
        nombre = (entry_nombre.get()).upper()
        apellido = (entry_apellido.get()).upper()
        nro_celular = entry_nro_celular.get()
        tipo_plan = seleccion_tipo_plan.get()
        metodo_pago = seleccion_metodo_pago.get()
        # Intentar convertir las fechas de entrada
        try:
            fecha_inicio = datetime.strptime(entry_fecha_inicio.get(), "%d-%m-%Y").date()
            fecha_fin = datetime.strptime(entry_fecha_fin.get(), "%d-%m-%Y").date()
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingresa una fecha válida en formato dd-mm-yyyy.")
            return
        
        # Validación de campos vacíos
        if not id_usuario or not nombre or not apellido or not nro_celular or not fecha_inicio or not fecha_fin:
            messagebox.showerror("Error", "Por favor, completa todos los campos.")
            return
        
        # Verificar si el id_usuario ya existe en la base de datos
        if conexion_database.usuario_existe(id_usuario):  # Asumiendo que tienes una función `usuario_existe`
            messagebox.showerror("Error", "El ID de usuario ya está registrado.")
            return
        
        # Actualizar monto, tipo de plan y metodo de pago
        if tipo_plan == "FUNCIONAL" or tipo_plan == "GYM":
            monto_abonado = 150000
        elif tipo_plan == "PERSONALIZADO":
            monto_abonado = 400000
            
        # Insertar el usuario en la base de datos
        conexion_database.insertar_usuario(id_usuario, nombre, apellido, nro_celular, fecha_inicio, fecha_fin, tipo_plan, metodo_pago, monto_abonado)
        messagebox.showinfo("Éxito", "Usuario registrado exitosamente.")

        # Insertar pago en la base de datos
        conexion_database.actualizar_pago(id_usuario, fecha_inicio, tipo_plan, metodo_pago, monto_abonado)
        
        entry_id_usuario.delete(0,tk.END)
        entry_nombre.delete(0,tk.END)
        entry_apellido.delete(0,tk.END)
        entry_nro_celular.delete(0,tk.END)

    # Crear Frame para ingresar los datos
    frame_datos = tk.Frame(frame_contenido, bg="white", bd=5, relief="solid")
    frame_datos.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.5, relheight=0.75)

    frame_datos.columnconfigure(0, weight=1)
    frame_datos.columnconfigure(1, weight=1)

    # Crear widgets (entradas, botones, etc.)
    label_titulo = tk.Label(frame_datos, text="Registrar Alumno", font=("Greyspark Sans Stamp", 25), bg="white")
    label_titulo.grid(row=0, column=0, columnspan=2, pady=10)  

    label_id_usuario = tk.Label(frame_datos, text="Cedula:", font=('Greyspark Sans Stamp',25), bg="white")
    label_id_usuario.grid(row=1, column=0, padx=10, pady=10, sticky="w")

    entry_id_usuario = tk.Entry(frame_datos, font=('Greyspark Sans Stamp',25), relief="solid")
    entry_id_usuario.grid(row=1, column=1, padx=10, pady=10, sticky="w")

    label_nombre = tk.Label(frame_datos, text="Nombre:", font=('Greyspark Sans Stamp',25), bg="white")
    label_nombre.grid(row=2,column=0, padx=10, pady=10, sticky="w")

    entry_nombre = tk.Entry(frame_datos, font=('Greyspark Sans Stamp',25), relief="solid")
    entry_nombre.grid(row=2,column=1, padx=10, pady=10, sticky="w")

    label_apellido = tk.Label(frame_datos, text="Apellido:", font=('Greyspark Sans Stamp',25), bg="white")
    label_apellido.grid(row=3,column=0, padx=10, pady=10, sticky="w")

    entry_apellido = tk.Entry(frame_datos, font=('Greyspark Sans Stamp',25), relief="solid")
    entry_apellido.grid(row=3,column=1, padx=10, pady=10, sticky="w")

    label_nro_celular = tk.Label(frame_datos, text="Número de celular:", font=('Greyspark Sans Stamp',25), bg="white")
    label_nro_celular.grid(row=4,column=0, padx=10, pady=10, sticky="w")

    entry_nro_celular = tk.Entry(frame_datos, font=('Greyspark Sans Stamp',25), relief="solid")
    entry_nro_celular.grid(row=4,column=1, padx=10, pady=10, sticky="w")

    label_fecha_inicio = tk.Label(frame_datos, text="Fecha inicio:", font=('Greyspark Sans Stamp',25), bg="white")
    label_fecha_inicio.grid(row=5,column=0, padx=10, pady=10, sticky="w")

    entry_fecha_inicio = tk.Entry(frame_datos, font=('Greyspark Sans Stamp',25), relief="solid")
    entry_fecha_inicio.insert(0,date.today().strftime("%d-%m-%Y"))
    entry_fecha_inicio.grid(row=5,column=1, padx=10, pady=10, sticky="w")

    label_fecha_fin = tk.Label(frame_datos, text="Fecha fin:", font=('Greyspark Sans Stamp',25), bg="white")
    label_fecha_fin.grid(row=6,column=0, padx=10, pady=10, sticky="w")

    entry_fecha_fin = tk.Entry(frame_datos, font=('Greyspark Sans Stamp',25), relief="solid")
    entry_fecha_fin.insert(0,(date.today() + relativedelta(months=1)).strftime("%d-%m-%Y"))
    entry_fecha_fin.grid(row=6,column=1, padx=10, pady=10, sticky="w")

    label_tipo_plan = tk.Label(frame_datos, text="Tipo de Plan:", font=("Greyspark Sans Stamp", 25), bg="white")
    label_tipo_plan.grid(row=7, column=0, padx=10, pady=10, sticky="w")

    seleccion_tipo_plan = ttk.Combobox(frame_datos, font=("Greyspark Sans Stamp", 25), values=["FUNCIONAL", "GYM", "PERSONALIZADO"], state="readonly",cursor="hand2")
    seleccion_tipo_plan.grid(row=7, column=1, padx=10, pady=10, sticky="w")

    label_metodo_pago = tk.Label(frame_datos, text="Metodo de Pago:", font=("Greyspark Sans Stamp", 25), bg="white")
    label_metodo_pago.grid(row=8, column=0, padx=10, pady=10, sticky="w")

    seleccion_metodo_pago = ttk.Combobox(frame_datos, font=("Greyspark Sans Stamp", 25), values=["TRANSFERENCIA", "EFECTIVO"], state="readonly",cursor="hand2")
    seleccion_metodo_pago.grid(row=8, column=1, padx=10, pady=10, sticky="w")

    # Botón para registrar usuario
    button_registrar = tk.Button(frame_datos, text="Registrar", command=insertar_usuario, font=('Greyspark Sans Stamp',25), bg="white", cursor="hand2")
    button_registrar.grid(row=9, column=0, columnspan=2, pady=20)
    button_registrar.bind("<Enter>", lambda event, b=button_registrar: b.config(bg="red"))
    button_registrar.bind("<Leave>", lambda event, b=button_registrar: b.config(bg="white"))


