import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import sqlite3
import calendar
from collections import defaultdict

def generar_reportes(frame_principal=None):
    # Crear nueva ventana
    ventana_reporte = tk.Toplevel()
    ventana_reporte.title("Reporte General")
    ventana_reporte.geometry("1600x1000")
    ventana_reporte.configure(bg="white")

    titulo = tk.Label(ventana_reporte, text="REPORTE GENERAL DEL GIMNASIO", font=("Greyspark Sans Stamp", 24, "bold"), bg="white")
    titulo.grid(row=0, column=0, padx=20, pady=20)

    frame_tablas = tk.Frame(ventana_reporte, bg="white")
    frame_tablas.grid(row=1, column=0, padx=20, pady=20, sticky="n")

    frame_graficos = tk.Frame(ventana_reporte, bg="white")
    frame_graficos.grid(row=1, column=1, padx=20, pady=20, sticky="n")

    # Conectar a base de datos
    conn = sqlite3.connect('gym.db')
    cursor = conn.cursor()

    try:
        # ========================================================
        # 1) Cantidad de alumnos activos e inactivos por tipo_plan
        # ========================================================
        label_tabla1 = tk.Label(frame_tablas, text="Cantidad de alumnos activos e inactivos por tipo de plan", font=("Greyspark Sans Stamp", 16, "bold"), bg="white")
        label_tabla1.grid(row=2, column=0)

        tabla_planes = ttk.Treeview(frame_tablas, columns=("Tipo Plan", "Activos", "Inactivos"), show="headings", height=5)
        tabla_planes.heading("Tipo Plan", text="Tipo de Plan")
        tabla_planes.heading("Activos", text="Activos")
        tabla_planes.heading("Inactivos", text="Inactivos")
        tabla_planes.grid(row=3, column=0)

        cursor.execute("""
            SELECT tipo_plan,
                   SUM(CASE WHEN fecha_fin >= CURRENT_DATE THEN 1 ELSE 0 END) AS cantidad_activos,
                   SUM(CASE WHEN fecha_fin < CURRENT_DATE THEN 1 ELSE 0 END) AS cantidad_inactivos
            FROM usuarios
            GROUP BY tipo_plan;
        """)
        datos_planes = cursor.fetchall()

        for fila in datos_planes:
            tabla_planes.insert("", "end", values=fila)

        # ========================================================
        # 2) Ingresos mensuales
        # ========================================================
        label_tabla2 = tk.Label(frame_tablas, text="Ingresos Mensuales", font=("Greyspark Sans Stamp", 16, "bold"), bg="white")
        label_tabla2.grid(row=0, column=0)

        tabla_ingresos = ttk.Treeview(frame_tablas, columns=("MES", "METODO PAGO", "TOTAL INGRESOS"), show="headings", height=12)
        tabla_ingresos.heading("MES", text="MES")
        tabla_ingresos.heading("METODO PAGO", text="METODO PAGO")
        tabla_ingresos.heading("TOTAL INGRESOS", text="TOTAL INGRESOS")
        tabla_ingresos.grid(row=1, column=0)

        # Ejecutar consulta
        cursor.execute("""
            SELECT strftime('%Y-%m', fecha_pago) AS mes, metodo_pago, SUM(monto_pagado) as total
            FROM pagos
            GROUP BY mes, metodo_pago
            ORDER BY mes ASC;
        """)
        datos_mensuales = cursor.fetchall()

        # Agrupar datos por mes
        ingresos_por_mes = defaultdict(list)
        totales_por_mes = defaultdict(int)

        for mes, metodo, total in datos_mensuales:
            ingresos_por_mes[mes].append((metodo, total))
            totales_por_mes[mes] += total

        # Insertar en la tabla
        for mes in sorted(ingresos_por_mes):
            nombre_mes = calendar.month_name[int(mes.split("-")[1])].upper() + " " + mes.split("-")[0]
            
            for i, (metodo, total) in enumerate(ingresos_por_mes[mes]):
                # Solo poner el nombre del mes en la primera fila
                tabla_ingresos.insert(
                    "", 
                    "end", 
                    values=(nombre_mes if i == 0 else "", metodo, f"{total}")
                )
            
            # Fila de total mensual
            tabla_ingresos.insert("", "end", values=("", "", f"TOTAL: {totales_por_mes[mes]}"))

    except Exception as e:
        messagebox.showerror("Error al generar reporte", str(e))
    finally:
        conn.close()

        # ========================================================
    # 3) Gráfico comparativo de ingresos
    # ========================================================

    conn = sqlite3.connect('gym.db')
    cursor = conn.cursor()

    # --- Ingresos Mensuales ---
    cursor.execute("""
        SELECT strftime('%Y-%m', fecha_pago) AS mes, SUM(monto_pagado) as total
        FROM pagos
        GROUP BY mes
        ORDER BY mes;
    """)
    datos_mensuales = cursor.fetchall()

    meses = [calendar.month_name[int(m.split("-")[1])] + " " + m.split("-")[0] for m, _ in datos_mensuales]
    ingresos_mensuales = [total for _, total in datos_mensuales]

    conn.close()
    
    # Crear la primera figura (para el gráfico mensual)
    fig1, ax1 = plt.subplots(figsize=(4, 3))  # Puedes ajustar el tamaño
    ax1.bar(meses, ingresos_mensuales, color="green")
    ax1.set_title("Ingresos Mensuales", fontsize=8)
    ax1.tick_params(axis='x', rotation=0, labelsize=8)
    ax1.tick_params(axis='y', labelsize=8)

    # Mostrar las figuras en Tkinter

    # Canvas para la primera figura
    canvas1 = FigureCanvasTkAgg(fig1, master=frame_graficos)
    canvas1.draw()
    canvas1.get_tk_widget().grid(row=0, column=0) 

    # Grafica de alumnos por plan
    conn = sqlite3.connect("gym.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT tipo_plan,
                SUM(CASE WHEN fecha_fin >= CURRENT_DATE THEN 1 ELSE 0 END) AS cantidad_activos,
                SUM(CASE WHEN fecha_fin < CURRENT_DATE THEN 1 ELSE 0 END) AS cantidad_inactivos
        FROM usuarios
        GROUP BY tipo_plan;
    """)
    datos_usuarios_planes = cursor.fetchall()

    # Separar los datos
    planes = [fila[0] for fila in datos_usuarios_planes]
    activos = [fila[1] for fila in datos_usuarios_planes]
    inactivos = [fila[2] for fila in datos_usuarios_planes]

    # Crear subgráficos
    fig_torta1,ax1 = plt.subplots(figsize=(4, 4))

    # Gráfico de torta para alumnos activos
    ax1.pie(activos, labels=planes, autopct="%1.1f%%", startangle=90, textprops={'fontsize': 8})
    ax1.set_title("Alumnos Activos por Plan", fontsize=10)

    # Canvas para los graficos de torta
    canvas2 = FigureCanvasTkAgg(fig_torta1, master=frame_graficos)
    canvas2.draw()
    canvas2.get_tk_widget().grid(row=1, column=0) 

    fig_torta2,ax2 = plt.subplots(figsize=(4, 4))

    # Gráfico de torta para alumnos inactivos
    ax2.pie(inactivos, labels=planes, autopct="%1.1f%%", startangle=90, textprops={'fontsize': 8})
    ax2.set_title("Alumnos Inactivos por Plan", fontsize=10)

    # Canvas para los graficos de torta
    canvas3 = FigureCanvasTkAgg(fig_torta2, master=frame_graficos)
    canvas3.draw()
    canvas3.get_tk_widget().grid(row=1, column=1) 

    ventana_reporte.mainloop()
