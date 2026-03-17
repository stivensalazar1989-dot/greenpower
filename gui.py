# gui.py -  (usa GreenPowerApp)
import tkinter as tk
from tkinter import ttk, messagebox
from models import (plantas_db, equipos_db, estaciones_db, lecturas_db)
from utils import (agregar_planta, agregar_equipo, agregar_estacion,
                   obtener_tabla_plantas, obtener_tabla_equipos)


class GreenPowerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌿 GreenPower - Gestión Energía Renovable")
        self.root.geometry("1000x600")  # ← ✅ TAMAÑO COMPACTO
        # self.root.state('zoomed')    # ← ✅ DESACTIVADO

        self.crear_menu()
        self.crear_pestanas()

        self.crear_menu()
        self.crear_pestanas()

    def crear_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        archivo_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📁 Archivo", menu=archivo_menu)
        archivo_menu.add_command(label="🔄 Limpiar Datos", command=self.limpiar_todo)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="❌ Salir", command=self.root.quit)

    def crear_pestanas(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        self.crear_pestana_plantas(self.notebook)
        self.crear_pestana_equipos(self.notebook)
        self.crear_pestana_meteorologia(self.notebook)
        self.crear_pestana_produccion(self.notebook)

    def crear_pestana_plantas(self, notebook):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="🏭 Plantas Generación")

        # FORMULARIO
        form_frame = ttk.LabelFrame(frame, text="📝 Nueva Planta", padding=15)
        form_frame.pack(fill='x', padx=15, pady=10)
        form_frame.columnconfigure(1, weight=1)

        row = 0
        self.entries_plantas = {}
        campos = [
            ('Código *', 'codigo_planta'), ('Nombre *', 'nombre_planta'),
            ('Tipo *', 'tipo_planta'), ('Ubicación', 'ubicacion_planta'),
            ('Coordenadas', 'coordenadas_planta'), ('Extensión (ha)', 'extension_planta'),
            ('Capacidad (MW)', 'capacidad_planta'), ('Inversión ($)', 'inversion_planta'),
            ('Vida útil (años)', 'vida_util_planta')
        ]

        for label, varname in campos:
            ttk.Label(form_frame, text=label).grid(row=row, column=0, sticky='w', pady=3, padx=(0, 10))
            entry = ttk.Entry(form_frame, width=25)
            entry.grid(row=row, column=1, pady=3, sticky='ew')
            self.entries_plantas[varname] = entry
            row += 1

        ttk.Button(form_frame, text="➕ AGREGAR PLANTA",
                   command=self.agregar_planta_gui).grid(row=row, column=1, pady=15)

        # TABLA
        tabla_frame = ttk.LabelFrame(frame, text="📋 Plantas Registradas", padding=10)
        tabla_frame.pack(fill='both', expand=True, padx=15, pady=10)

        columnas = ('Código', 'Nombre', 'Tipo', 'Capacidad MW', 'Estado')
        self.tabla_plantas = ttk.Treeview(tabla_frame, columns=columnas, show='headings', height=12)
        for col in columnas:
            self.tabla_plantas.heading(col, text=col)
            self.tabla_plantas.column(col, width=150)
        self.tabla_plantas.pack(fill='both', expand=True)
        ttk.Button(tabla_frame, text="🔄 Actualizar", command=self.actualizar_tabla_plantas).pack(pady=5)

    def crear_pestana_equipos(self, notebook):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="⚙️ Equipos Generación")

        form_frame = ttk.LabelFrame(frame, text="📝 Nuevo Equipo", padding=15)
        form_frame.pack(fill='x', padx=15, pady=10)
        form_frame.columnconfigure(1, weight=1)

        row = 0
        self.entries_equipos = {}
        campos = [
            ('N° Serie *', 'n_serie_equipo'), ('Tipo específico', 'tipo_equipo'),
            ('Marca', 'marca_equipo'), ('Modelo', 'modelo_equipo'),
            ('Potencia (kW)', 'potencia_equipo'), ('Eficiencia (%)', 'eficiencia_equipo')
        ]

        for label, varname in campos:
            ttk.Label(form_frame, text=label).grid(row=row, column=0, sticky='w', pady=3, padx=(0, 10))
            entry = ttk.Entry(form_frame, width=25)
            entry.grid(row=row, column=1, pady=3, sticky='ew')
            self.entries_equipos[varname] = entry
            row += 1

        ttk.Button(form_frame, text="➕ AGREGAR EQUIPO", command=self.agregar_equipo_gui).grid(row=row, column=1,
                                                                                              pady=15)

        tabla_frame = ttk.LabelFrame(frame, text="📋 Equipos Registrados", padding=10)
        tabla_frame.pack(fill='both', expand=True, padx=15, pady=10)

        columnas = ('N° Serie', 'Tipo', 'Marca', 'Potencia kW', 'Estado')
        self.tabla_equipos = ttk.Treeview(tabla_frame, columns=columnas, show='headings', height=12)
        for col in columnas:
            self.tabla_equipos.heading(col, text=col)
            self.tabla_equipos.column(col, width=150)
        self.tabla_equipos.pack(fill='both', expand=True)
        ttk.Button(tabla_frame, text="🔄 Actualizar", command=self.actualizar_tabla_equipos).pack(pady=5)

    def crear_pestana_meteorologia(self, notebook):
        """✅ MÉTODO COMPLETO"""
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="🌤️ Estaciones Meteorológicas")

        form_frame = ttk.LabelFrame(frame, text="📝 Nueva Estación", padding=15)
        form_frame.pack(fill='x', padx=15, pady=10)

        row = 0
        self.entries_estaciones = {}
        campos = [
            ('Código *', 'codigo_estacion'), ('Ubicación', 'ubicacion_estacion'),
            ('Coordenadas', 'coordenadas_estacion'), ('Equipos', 'equipos_estacion'),
            ('Frecuencia', 'frecuencia_estacion')
        ]

        for label, varname in campos:
            ttk.Label(form_frame, text=label).grid(row=row, column=0, sticky='w', pady=3)
            entry = ttk.Entry(form_frame, width=35)
            entry.grid(row=row, column=1, padx=10, pady=3, sticky='ew')
            self.entries_estaciones[varname] = entry
            row += 1

        ttk.Button(form_frame, text="➕ AGREGAR ESTACIÓN", command=self.agregar_estacion_gui).grid(row=row, column=1,
                                                                                                  pady=15)

    def crear_pestana_produccion(self, notebook):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="📊 Producción")

        info_frame = ttk.LabelFrame(frame, text="📈 Dashboard", padding=20)
        info_frame.pack(fill='x', padx=15, pady=10)

        self.label_activas = ttk.Label(info_frame, text="💡 Plantas Activas: 0", font=('Arial', 12, 'bold'))
        self.label_activas.pack(pady=5)
        self.label_capacidad = ttk.Label(info_frame, text="⚡ Capacidad Total: 0 MW", font=('Arial', 12, 'bold'))
        self.label_capacidad.pack(pady=5)

        ttk.Button(info_frame, text="🔄 Actualizar Métricas", command=self.calcular_metricas).pack(pady=15)

    def agregar_planta_gui(self):
        try:
            data = {k: v.get() for k, v in self.entries_plantas.items()}
            data.update({
                'extension_ha': float(data.get('extension_planta', 0) or 0),
                'capacidad_mw': float(data.get('capacidad_planta', 0) or 0),
                'inversion': float(data.get('inversion_planta', 0) or 0),
                'vida_util': int(data.get('vida_util_planta', 0) or 0),
                'estado': 'Operativa',
                'fecha_marcha': data.get('fecha_marcha_planta', '2026-01-01'),
                'coordenadas': data.get('coordenadas_planta', '0,0'),
                'ubicacion': data.get('ubicacion_planta', '')
            })

            if agregar_planta(data):
                messagebox.showinfo("✅ ÉXITO", f"Planta {data['nombre']} agregada!")
                self.limpiar_form_plantas()
                self.actualizar_tabla_plantas()
                self.calcular_metricas()
            else:
                messagebox.showerror("❌ ERROR", "¡Código ya existe!")
        except:
            messagebox.showerror("❌ ERROR", "¡Datos incorrectos!")

    def agregar_equipo_gui(self):
        data = {k: v.get() for k, v in self.entries_equipos.items()}
        data.update({'estado': 'Operativo'})
        if agregar_equipo(data):
            messagebox.showinfo("✅ ÉXITO", "Equipo agregado!")
            self.limpiar_form_equipos()
            self.actualizar_tabla_equipos()
        else:
            messagebox.showerror("❌ ERROR", "¡Serie ya existe!")

    def agregar_estacion_gui(self):
        data = {k: v.get() for k, v in self.entries_estaciones.items()}
        data['estado'] = 'Activa'
        if agregar_estacion(data):
            messagebox.showinfo("✅ ÉXITO", "Estación agregada!")
        else:
            messagebox.showerror("❌ ERROR", "¡Código ya existe!")

    def actualizar_tabla_plantas(self):
        for item in self.tabla_plantas.get_children():
            self.tabla_plantas.delete(item)
        for planta in obtener_tabla_plantas():
            self.tabla_plantas.insert('', 'end', values=(
                planta['codigo'], planta['nombre'], planta['tipo'],
                planta['capacidad'], planta['estado']
            ))

    def actualizar_tabla_equipos(self):
        for item in self.tabla_equipos.get_children():
            self.tabla_equipos.delete(item)
        for equipo in obtener_tabla_equipos():
            self.tabla_equipos.insert('', 'end', values=(
                equipo['serie'], equipo['tipo'], equipo['marca'],
                equipo['potencia'], equipo['estado']
            ))

    def calcular_metricas(self):
        total = sum(p.capacidad_mw for p in plantas_db)
        activas = len([p for p in plantas_db if p.estado == 'Operativa'])
        self.label_activas.config(text=f"💡 Plantas Activas: {activas}")
        self.label_capacidad.config(text=f"⚡ Capacidad Total: {total:.1f} MW")

    def limpiar_form_plantas(self):
        for entry in self.entries_plantas.values():
            entry.delete(0, tk.END)

    def limpiar_form_equipos(self):
        for entry in self.entries_equipos.values():
            entry.delete(0, tk.END)

    def limpiar_todo(self):
        from models import plantas_db, equipos_db, estaciones_db, lecturas_db
        plantas_db.clear()
        equipos_db.clear()
        estaciones_db.clear()
        lecturas_db.clear()
        self.actualizar_tabla_plantas()
        self.actualizar_tabla_equipos()
        self.calcular_metricas()
        messagebox.showinfo("🧹 LIMPIO", "¡Datos eliminados!")
