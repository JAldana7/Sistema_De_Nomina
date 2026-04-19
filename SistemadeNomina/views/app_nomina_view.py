"""
Autor: Johan Aldana
Fecha: 10/04/2026
Fuente: Autoria propia
"""
#importacion fundamentales para la interfaz principal, como tkiter para la ventana y interfaz, clases padre e hijas,
# controllers para el buen flujo y funciones auxiliares para centrar la ventana.
import tkinter as tk
from tkinter import ttk, messagebox
import ctypes
from models.empleado import ( EmpleadoTiempoCompleto, EmpleadoPorHoras,
    EmpleadoComision, EmpleadoTiempoCompletoBonificado)
from controllers.nomina_controller import EmpleadoController
from utils.helpers import centrar_ventana

class AppNominaView:
    #constructor de la interfaz grafica del sistema principal
    def __init__(self): 
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1) #mejorar la resolucion
        except:
            pass
        
        self.bonos_sesion = [] #lista de bonos
        self.controller = EmpleadoController() 
        
        #configuracion de la ventana
        self.root = tk.Tk()
        self.root.title("Payroll System")
        centrar_ventana(self.root, 1100, 700)
        self.root.resizable(0,0)
        self.root.configure(bg="#f4f6f7")

        self.crear_widgets() #interfaz grafica
        self.cb_tipo.bind("<<ComboboxSelected>>", self.gestionar_estados_gui) #combobox para la elecion del tipo
        self.cargar_empleados_en_tabla()

        self.root.mainloop()

    #interfaz principal del sistema
    def crear_widgets(self):
        #titulo principal
        tk.Label(self.root, text="Payroll System", 
                 font=("Segoe UI", 24, "bold"),
                 fg="#c0392b", bg="#f4f6f7").pack(pady=10)

        #contenedor principal
        container = tk.Frame(self.root, bg="#f4f6f7")
        container.pack(fill="both", expand=True, padx=20) 
        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=2)
        container.grid_rowconfigure(0, weight=1)   

        # --------Menu IZQUIERDA --------
        left = tk.Frame(container, bg="#f4f6f7")
        left.grid(row=0, column=0, sticky="nsew", padx=(0,10))

        # Datos empleado
        f_emp = tk.LabelFrame(left, text="Employee data", bg="white", padx=10, pady=10)
        f_emp.pack(fill="both",expand=True, pady=5)

        #ingresar identificacion
        tk.Label(f_emp, text="ID:", bg="white").grid(row=0, column=0, sticky="w")
        self.ent_id = tk.Entry(f_emp); self.ent_id.grid(row=0, column=1, pady=5)

        #ingresar nombre
        tk.Label(f_emp, text="Name:", bg="white").grid(row=1, column=0, sticky="w")
        self.ent_nom = tk.Entry(f_emp); self.ent_nom.grid(row=1, column=1, pady=5)

        #seleccionar tipo de empleado
        tk.Label(f_emp, text="Type:", bg="white").grid(row=2, column=0)
        self.cb_tipo = ttk.Combobox(f_emp,
            values=["Full time", "Hourly employee", "Commission employee"],
            state="readonly")
        self.cb_tipo.current(0)
        self.cb_tipo.grid(row=2, column=1, pady=5)

        # Datos pago
        self.f_pago = tk.LabelFrame(left, text="Datos de pago", bg="white", padx=10, pady=10)
        self.f_pago.pack(fill="both",expand=True, pady=5)

        # Tiempo completo
        tk.Label(self.f_pago, text="Full Time:", bg="white").grid(row=0, column=0, sticky="w")

        tk.Label(self.f_pago, text="Base salary:", bg="white").grid(row=1, column=0) 
        self.ent_base_tc = tk.Entry(self.f_pago); self.ent_base_tc.grid(row=1, column=1) #get de valor del salario base

        tk.Label(self.f_pago, text="Bonusable:", bg="white").grid(row=1, column=2) 
        self.var_bono = tk.StringVar(value="No")

        #radiobutton para indicar si el empleador es bonificable
        self.rb_si = tk.Radiobutton(self.f_pago, text="Yes", variable=self.var_bono,
                                   value="Yes", bg="white", command=self.gestionar_estados_gui)
        self.rb_no = tk.Radiobutton(self.f_pago, text="No", variable=self.var_bono,
                                   value="No", bg="white", command=self.gestionar_estados_gui)
        self.rb_si.grid(row=1, column=3)
        self.rb_no.grid(row=1, column=4)

        tk.Label(self.f_pago, text="Fixed bonus:", bg="white").grid(row=2, column=0)
        self.ent_bono_fijo = tk.Entry(self.f_pago); self.ent_bono_fijo.grid(row=2, column=1) #get de valor del bono por desempeño

        self.btn_gestionar = tk.Button(self.f_pago, text="Manage bonds", #button para agregar bonos
                                       state="disabled", command=self.ventana_bonos)
        self.btn_gestionar.grid(row=2, column=2, columnspan=3)

        self.lbl_bonos = tk.Label(self.f_pago, text="Bonuses: 0 | Total: $0", #indicador de bonos
                                  bg="white", fg="gray")
        self.lbl_bonos.grid(row=3, column=0, columnspan=4, sticky="w")

        # Horas
        tk.Label(self.f_pago, text="Hourly employee:", bg="white").grid(row=4, column=0, pady=(10,0))
        tk.Label(self.f_pago, text="Hours:", bg="white").grid(row=5, column=0)
        self.ent_horas = tk.Entry(self.f_pago, state="disabled"); self.ent_horas.grid(row=5, column=1) #get de numero de las horas

        tk.Label(self.f_pago, text="Hour value:", bg="white").grid(row=6, column=0)
        self.ent_val_h = tk.Entry(self.f_pago, state="disabled"); self.ent_val_h.grid(row=6, column=1) #get de valor de la hora

        # Comisión
        tk.Label(self.f_pago, text="Commission employee:", bg="white").grid(row=7, column=0, pady=(10,0))
        tk.Label(self.f_pago, text="Base salary:", bg="white").grid(row=8, column=0) 
        self.ent_salario_com = tk.Entry(self.f_pago, state="disabled") #get del salario base
        self.ent_salario_com.grid(row=8, column=1)

        tk.Label(self.f_pago, text="Sales:", bg="white").grid(row=9, column=0)
        self.ent_ventas = tk.Entry(self.f_pago, state="disabled") #get del numero de ventas
        self.ent_ventas.grid(row=9, column=1)

        # Botones
        f_btn = tk.Frame(left, bg="#f4f6f7")
        f_btn.pack(pady=10)

        tk.Button(f_btn, text="Add", bg="#2ecc71", fg="white",
                  command=self.agregar).pack(side="left", padx=5)  #button para agregar los empleados 
        tk.Button(f_btn, text="Clean", bg="#3498db", fg="white",
                  command=self.limpiar_campos).pack(side="left", padx=5) #button para limpiar campos
        tk.Button(f_btn, text="Calculate", bg="#f1c40f",
                  command=self.calcular_totales).pack(side="left", padx=5) #button para calcular la nomina y mostrar el numero de empleador activos
        
        # -------- DERECHA --------
        right = tk.Frame(container, bg="#f4f6f7")
        right.grid(row=0, column=1, padx=20)

        self.tabla = ttk.Treeview(right,
            columns=("ID", "Name", "Type", "Total salary"),
            show="headings", height=15)

        for col in ("ID", "Name", "Type", "Total salary"):
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=120)

        self.tabla.pack() #tabla

        tk.Button(right, text="See details",
                  command=self.ver_detalles).pack(anchor="e", pady=5) #button para ver los detalles o informacion del empleado

        self.lbl_total = tk.Label(right, text="Total payroll: $0",
                                 font=("Segoe UI", 11, "bold"),
                                 bg="#f4f6f7") 
        self.lbl_total.pack(anchor="w", pady=10) #indicar del valor de la nomina
    
    #estados de los inputs
    def gestionar_estados_gui(self, event=None):
        tipo = self.cb_tipo.get()

        for e in [self.ent_base_tc, self.ent_bono_fijo,
                  self.ent_horas, self.ent_val_h, self.ent_ventas, self.ent_salario_com]:
            e.config(state="disabled")

        self.rb_si.config(state="disabled")
        self.rb_no.config(state="disabled")

        if tipo == "Full time":
            self.ent_base_tc.config(state="normal")
            self.ent_bono_fijo.config(state="normal")
            self.rb_si.config(state="normal")
            self.rb_no.config(state="normal")

            if self.var_bono.get() == "Yes":
                self.btn_gestionar.config(state="normal")
            else:
                self.btn_gestionar.config(state="disabled")
         
        elif tipo == "Hourly employee":
            self.ent_horas.config(state="normal")
            self.ent_val_h.config(state="normal")
            self.btn_gestionar.config(state="disabled")

        else:
            self.ent_ventas.config(state="normal")
            self.ent_salario_com.config(state="normal")
            self.btn_gestionar.config(state="disabled")

    #funcion para la ventana de gestion de bonos
    def ventana_bonos(self):
        v = tk.Toplevel(self.root)
        v.title("Bonuses")
        centrar_ventana(v, 300, 370)
        v.resizable(0,0)

        tk.Label(v, text="Amount:").pack(pady=5)

        ent = tk.Entry(v)
        ent.pack(pady=5)

        lista = tk.Listbox(v)
        lista.pack(fill="both", expand=True, pady=5)

        def actualizar():
            lista.delete(0, tk.END)
            for b in self.bonos_sesion:
                lista.insert(tk.END, f"${b:.2f}")

            self.lbl_bonos.config(
                text=f"Bonuses: {len(self.bonos_sesion)} | Total: ${sum(self.bonos_sesion):.2f}"
            )

        def agregar():
            try:
                m = float(ent.get())
                self.bonos_sesion.append(m)
                ent.delete(0, tk.END)
                actualizar()
            except:
                messagebox.showerror("Error", "Invalid number")

        def eliminar():
            sel = lista.curselection()
            if sel:
                self.bonos_sesion.pop(sel[0])
                actualizar()

        tk.Button(v, text="Add", command=agregar).pack(pady=2)
        tk.Button(v, text="Delete", command=eliminar).pack(pady=2)

        actualizar()
    
    #funcion para agregar los empleados 
    def agregar(self):
        try:
            tipo = self.cb_tipo.get()
            nombre = self.ent_nom.get()
            ide = self.ent_id.get() 


            # VALIDAR CAMPOS BÁSICOS
            if not nombre.strip() or not ide.strip():
                messagebox.showwarning("Attention", "Name and identification are required")
                return

        # VALIDAR ID NUMÉRICO
            if not ide.isdigit():
                messagebox.showerror("Error", "The identification must be numerical")
                return

            ide = int(ide)

            if tipo == "Full time":
                salario_base = self.ent_base_tc.get()
                bonificacion = self.ent_bono_fijo.get()

                if not salario_base or not bonificacion:
                    messagebox.showerror("Error", "You must enter base salary and bonus")
                    return

                try:
                    salario_base = float(salario_base)
                    bonificacion = float(bonificacion)
                except:
                    messagebox.showerror("Error", "Invalid data regarding salary or bonus")
                    return
                
                if self.var_bono.get() == "Yes":
                    obj = EmpleadoTiempoCompletoBonificado(
                        nombre, ide,
                        self.ent_bono_fijo.get(),
                        self.ent_base_tc.get()
                    )
                    for b in self.bonos_sesion:
                        obj.agregarbonificacion(b)
                else:
                    obj = EmpleadoTiempoCompleto(
                        nombre, ide,
                        self.ent_bono_fijo.get(),
                        self.ent_base_tc.get()
                    )

            elif tipo == "Hourly employee":
                horas = self.ent_horas.get()
                valor_h = self.ent_val_h.get()

                if not horas or not valor_h:
                    messagebox.showerror("Error", "You must enter hours and hourly rate.")
                    return

                try:
                    horas = float(horas)
                    valor_h = float(valor_h)
                except:
                    messagebox.showerror("Error", "Hours and value must be numbers")
                    return

                obj = EmpleadoPorHoras(nombre, ide, horas, valor_h)

            else:
                salario = self.ent_salario_com.get()
                ventas = self.ent_ventas.get()

                if not salario or not ventas:
                    messagebox.showerror("Error", "You must enter salary and sales.")
                    return

                try:
                    salario = float(salario)
                    ventas = float(ventas)
                except:
                    messagebox.showerror("Error", "Invalid data")
                    return

                obj = EmpleadoComision(nombre, ide, ventas, salario)

            #guardar empleado
            self.controller.agregar_empleado(obj)

            self.tabla.insert("", "end", values=(
                obj.identificacion,
                obj.nombre,
                tipo,
                f"${obj.calcular_salario():.2f}"
            ))

            messagebox.showinfo("Success", "Employee added successfully")
            self.calcular_totales()
            self.limpiar_campos()
            
        except Exception as e:
            messagebox.showerror("Error", f"{e}")
        except Exception as e:
            messagebox.showerror("Unexpected error", str(e))

    #funcion para limpiar los inputs
    def limpiar_campos(self):
        for e in [self.ent_id, self.ent_nom, self.ent_base_tc,
                  self.ent_bono_fijo, self.ent_horas,
                  self.ent_val_h, self.ent_ventas, 
                  self.ent_salario_com]:
            e.config(state="normal")
            e.delete(0, tk.END)

        self.cb_tipo.current(0)
        self.var_bono.set("No")
        self.bonos_sesion = []
        self.lbl_bonos.config(text="Bonuses: 0 | Total: $0")
        self.gestionar_estados_gui()

    #funcion para ver la informacion completa del empleado selecionado
    def ver_detalles(self):
        item = self.tabla.selection()
        if not item:
            return messagebox.showwarning("Attention", "Select an employee")

        idx = self.tabla.index(item[0])
        emp = self.controller.obtener_empleados()[idx]

        messagebox.showinfo("Details", emp.mostrar_informacion())

    #funcion para calcular la nomina y mostrar resumen
    def calcular_totales(self):
        total = sum(e.calcular_salario() for e in self.controller.obtener_empleados())
        self.lbl_total.config(text=f"Total payroll: ${total:.2f}")

        empleados = self.controller.obtener_empleados()

        total_nomina = sum(emp.calcular_salario() for emp in empleados)
        total_empleados = len(empleados)

        messagebox.showinfo(
            "Payroll Summary",
            f"Total employees: {total_empleados}\nTotal payroll: ${total_nomina:.2f}"
        )

    #funcion para cargar los datos del empleado en la tabla
    def cargar_empleados_en_tabla(self):
        empleados = self.controller.obtener_empleados()

        for emp in empleados:
            tipo = type(emp).__name__

            if tipo == "EmpleadoTiempoCompleto":
                tipo_txt = "Tiempo completo"

            elif tipo == "EmpleadoTiempoCompletoBonificado":
                tipo_txt = "Tiempo completo bonificado"

            elif tipo == "EmpleadoPorHoras":
                tipo_txt = "Empleado por horas"
                
            else:
                tipo_txt = "Empleado por comisión"

            self.tabla.insert("", "end", values=(
                emp._identificacion,
                emp._nombre,
                tipo_txt,
                f"${emp.calcular_salario():.2f}"
            ))