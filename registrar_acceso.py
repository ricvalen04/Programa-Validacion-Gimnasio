import tkinter as tk
from tkinter import messagebox
import conexion_database  # Importar el módulo donde están las funciones lógicas

def mostrar_pantalla(frame_contenido):
    """Muestra la pantalla de Registrar Acceso en el frame contenido."""
    
    # Limpiar el frame_contenido antes de cargar los nuevos widgets
    for widget in frame_contenido.winfo_children():
        widget.destroy()

    def verificar_acceso():
        id_usuario = entry_id_usuario.get()
        entry_id_usuario.delete(0, tk.END)
        if conexion_database.usuario_existe(id_usuario):
            resultado = conexion_database.registrar_acceso(id_usuario)
            if resultado[0]:
                label_acceso.config(
                    text=f"Acceso correcto\nNombre: {conexion_database.buscar_nombre(id_usuario)}\nApellido: {conexion_database.buscar_apellido(id_usuario)}\nDías restantes: {resultado[1]} días",
                    fg="green",
                )
                # Eliminar el mensaje después de 30 segundos
                frame_contenido.after(30000, lambda: label_acceso.config(text=""))
            else:
                messagebox.showerror("ERROR", "Renueve la cuota")
        else:
            messagebox.showerror("ERROR", "No existe usuario")

    # Crear Frame interno para los widgets (dentro de frame_contenido)
    frame_datos = tk.Frame(frame_contenido, bg="white", bd=5, relief="solid")
    frame_datos.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.5, relheight=0.5)

    label_bienvenida = tk.Label(
        frame_datos,
        text="Registrar Acceso\nIngresa tu número de cédula",
        font=("Greyspark Sans Stamp", 32),
        bg="white",
    )
    label_bienvenida.pack(pady=20)

    entry_id_usuario = tk.Entry(frame_datos, font=("Greyspark Sans Stamp", 26), relief="solid")
    entry_id_usuario.pack(pady=10)

    boton_verificar = tk.Button(
        frame_datos,
        text="Verificar Acceso",
        font=("Greyspark Sans Stamp", 28),
        bg="white",
        fg="black",
        command=verificar_acceso,
        cursor="hand2"
    )
    boton_verificar.bind("<Enter>", lambda event, b=boton_verificar: b.config(bg="red"))
    boton_verificar.bind("<Leave>", lambda event, b=boton_verificar: b.config(bg="white"))
    boton_verificar.pack(pady=10)

    label_acceso = tk.Label(frame_datos, text="", font=("Greyspark Sans Stamp", 14), bg="white")
    label_acceso.pack(pady=20)

    # No se requiere un botón de "Volver al Menú Principal", ya que la navegación
    # entre pantallas se maneja desde el menú principal (main.py).
