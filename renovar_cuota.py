import conexion_database
import tkinter as tk
import subprocess
from tkinter import PhotoImage, messagebox, ttk
from PIL import Image, ImageTk
from datetime import datetime, timedelta 


def mostrar_pantalla(frame_contenido):
    # Limpiar el frame_contenido antes de cargar los nuevos widgets
    for widget in frame_contenido.winfo_children():
        widget.destroy()

    def buscar_usuario():
        # Busca un usuario por ID y muestra su información en la interfaz
        id_usuario = entry_id_usuario.get()
        if not id_usuario:
            messagebox.showwarning("Advertencia", "Por favor, ingrese un número de identificación.")
            return
        
        # Llama a la función de conexion_database para buscar el usuario
        usuario = conexion_database.buscar_usuario(id_usuario)  
        if not usuario:
            messagebox.showerror("Error", "Usuario no encontrado.")
            return

        # Mostrar información del usuario
        label_nombre_valor.config(text=usuario[1] + " " + usuario[2])
        label_telefono_valor.config(text=usuario[3])
        label_fecha_inicio_valor.config(text=usuario[4])
        label_fecha_fin_valor.config(text=usuario[5])
        label_id_valor.config(text=usuario[0])


    def actualizar_pago():
        # Actualiza la fecha_fin del usuario y registra el pago
        id_usuario = label_id_valor.cget("text")
        if not id_usuario:
            messagebox.showerror("Error", "No hay un usuario seleccionado.")
            return

        # Obtener los datos del formulario
        meses_renovacion = seleccion_meses_renovacion.get()
        tipo_plan = seleccion_tipo_plan.get()
        metodo_pago = seleccion_metodo_pago.get()
        
        if not meses_renovacion or not tipo_plan or not metodo_pago:
            messagebox.showwarning("Advertencia", "Por favor, complete todos los campos.")
            return

        try:
            meses_renovacion = int(meses_renovacion)
        except ValueError:
            messagebox.showerror("Error", "Meses debe ser un valor numérico válido.")
            return

        try:
            # Obtener la fecha actual y la fecha_fin desde la base de datos
            verificar_fecha = conexion_database.buscar_usuario(id_usuario)[5]  # Obtener fecha_fin del usuario
            fecha_actual = datetime.today().date()

            # Verificar si la fecha_fin ya pasó o sigue activa
            if verificar_fecha:
                fecha_fin_actual = datetime.strptime(verificar_fecha, "%Y-%m-%d").date()
            else:
                fecha_fin_actual = fecha_actual

            if fecha_fin_actual < fecha_actual:
                nueva_fecha_fin = fecha_actual + timedelta(days=(meses_renovacion * 30))
            else:
                nueva_fecha_fin = fecha_fin_actual + timedelta(days=(meses_renovacion * 30))

            # Actualizar monto, tipo de plan y metodo de pago
            if tipo_plan == "FUNCIONAL" or tipo_plan == "GYM":
                monto_abonado = 150000
            elif tipo_plan == "PERSONALIZADO":
                monto_abonado = 400000

            # Actualizar la fecha_fin del usuario en la base de datos
            conexion_database.actualizar_usuario(id_usuario, nueva_fecha_fin.strftime("%Y-%m-%d"), tipo_plan, metodo_pago, monto_abonado)
            
            # Actualizar informacion de pagos 
            conexion_database.actualizar_pago(id_usuario, fecha_actual.strftime("%Y-%m-%d"), tipo_plan, metodo_pago, monto_abonado)

            # Mostrar un mensaje de confirmación
            messagebox.showinfo(
                "Pago Actualizado",
                f"El pago ha sido registrado correctamente.\nNueva fecha de vencimiento: {nueva_fecha_fin.strftime('%d-%m-%Y')}"
            )

            # Actualizar la información del usuario en la interfaz
            label_fecha_fin_valor.config(text=nueva_fecha_fin.strftime("%Y-%m-%d"))
        except Exception as e:
            messagebox.showerror("Error", f"Se produjo un error al actualizar el pago: {e}")


    def limpiar_formulario():
        """Limpia los campos de entrada y deshabilita el frame de actualización."""
        entry_id_usuario.delete(0, tk.END)
        label_nombre_valor.config(text="---")
        label_telefono_valor.config(text="---")
        label_fecha_inicio_valor.config(text="---")
        label_fecha_fin_valor.config(text="---")
        label_id_valor.config(text="---")

    # Frame principal
    frame_principal = tk.Frame(frame_contenido, bg="white", bd=5, relief="solid")
    frame_principal.place(relx=0.5,rely=0.5, width=800, height=650,anchor="center")

    # Título
    label_titulo = tk.Label(frame_principal, text="Actualización de Pago", font=("Greyspark Sans Stamp", 35), bg="white")
    label_titulo.pack(pady=10)

    # Sección de búsqueda
    frame_busqueda = tk.Frame(frame_principal, bg="white")
    frame_busqueda.pack(pady=10)

    label_id_usuario = tk.Label(frame_busqueda, text="ID Usuario:", font=("Greyspark Sans Stamp", 30), bg="white")
    label_id_usuario.grid(row=0, column=0, padx=5)

    entry_id_usuario = tk.Entry(frame_busqueda, font=("Greyspark Sans Stamp", 30), width=20, relief="solid")
    entry_id_usuario.grid(row=0, column=1, padx=5)

    btn_buscar = tk.Button(frame_busqueda, text="Buscar", font=("Greyspark Sans Stamp", 30), bg="white", fg="black", command=buscar_usuario, cursor="hand2")
    btn_buscar.grid(row=0, column=2, padx=5)
    btn_buscar.bind("<Enter>", lambda event, b=btn_buscar: b.config(bg="red"))
    btn_buscar.bind("<Leave>", lambda event, b=btn_buscar: b.config(bg="white"))

    # Sección de información del usuario
    frame_info = tk.Frame(frame_principal, bg="white")
    frame_info.pack(pady=10)

    labels_info = [
        "Nombre Completo:", "Teléfono:", "Fecha de Inicio:", "Fecha de Vencimiento:", "ID Usuario:"
    ]
    values_info = [
        "---", "---", "---", "---", "---"
    ]
    labels_widgets = []

    for i, (label_text, value_text) in enumerate(zip(labels_info, values_info)):
        tk.Label(frame_info, text=label_text, font=("Greyspark Sans Stamp", 25), bg="white").grid(row=i, column=0, padx=5, pady=2, sticky="e")
        value_label = tk.Label(frame_info, text=value_text, font=("Greyspark Sans Stamp", 25), bg="white")
        value_label.grid(row=i, column=1, padx=5, pady=2, sticky="w")
        labels_widgets.append(value_label)

    [label_nombre_valor, label_telefono_valor, label_fecha_inicio_valor, label_fecha_fin_valor, label_id_valor] = labels_widgets

    # Sección de actualización de pago
    frame_actualizacion = tk.Frame(frame_principal, bg="white")
    frame_actualizacion.pack(pady=20)

    label_meses_renovacion = tk.Label(frame_actualizacion, text="Meses de Renovación:", font=("Greyspark Sans Stamp", 25), bg="white")
    label_meses_renovacion.grid(row=0, column=0, padx=5, pady=5)

    seleccion_meses_renovacion = ttk.Combobox(frame_actualizacion, font=("Greyspark Sans Stamp", 25), values=[1, 3, 6, 12], state="readonly",cursor="hand2")
    seleccion_meses_renovacion.grid(row=0, column=1, padx=5, pady=5)

    label_tipo_plan = tk.Label(frame_actualizacion, text="Tipo de Plan:", font=("Greyspark Sans Stamp", 25), bg="white")
    label_tipo_plan.grid(row=1, column=0, padx=5, pady=5)

    seleccion_tipo_plan = ttk.Combobox(frame_actualizacion, font=("Greyspark Sans Stamp", 25), values=["FUNCIONAL", "GYM", "PERSONALIZADO"], state="readonly",cursor="hand2")
    seleccion_tipo_plan.grid(row=1, column=1, padx=5, pady=5)

    label_metodo_pago = tk.Label(frame_actualizacion, text="Metodo de Pago:", font=("Greyspark Sans Stamp", 25), bg="white")
    label_metodo_pago.grid(row=2, column=0, padx=5, pady=5)

    seleccion_metodo_pago = ttk.Combobox(frame_actualizacion, font=("Greyspark Sans Stamp", 25), values=["TRANSFERENCIA", "EFECTIVO"], state="readonly",cursor="hand2")
    seleccion_metodo_pago.grid(row=2, column=1, padx=5, pady=5)

    btn_actualizar = tk.Button(frame_actualizacion, text="Registrar Pago", font=("Greyspark Sans Stamp", 25), bg="white", fg="black", command=actualizar_pago, cursor="hand2")
    btn_actualizar.grid(row=3, column=0, columnspan=2, pady=15)
    btn_actualizar.bind("<Enter>", lambda event, b=btn_actualizar: b.config(bg="red"))
    btn_actualizar.bind("<Leave>", lambda event, b=btn_actualizar: b.config(bg="white"))


