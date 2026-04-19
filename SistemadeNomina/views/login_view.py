"""
Autor: Johan Aldana 
Fecha: 10/04/2026
Fuente: Autoria propia
"""

#Importacion importantes como controllador del login, tkinter para la interfaz grafica y funcion importante
#para el funcionamiento correcto del inicio de session
from controllers.login_controller import LoginController
import tkinter as tk
import ctypes
from utils.helpers import centrar_ventana

class LoginView:
    def __init__(self):
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except:
            pass
        #Iniciar la ventana del inicio de session
        self.controller = LoginController(self)
        self.ventana = tk.Tk()
        self.ventana.title("Login")
        centrar_ventana(self.ventana, 485, 300)
        self.ventana.configure(bg="#f0f0ff")

        self.crear_ui()
        self.ventana.mainloop()

    #Interfaz grafica del inicio de session
    def crear_ui(self):
        self.main_frame = tk.Frame(self.ventana, bg="white", padx=20, pady=20)
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Título "Login"
        self.title_label = tk.Label(self.main_frame, text="Login", font=("Arial", 24), bg="white")
        self.title_label.pack(pady=(0, 5))

        # Línea divisoria (Separador)
        self.separator = tk.Frame(self.main_frame, height=2, bd=1, relief="sunken", bg="#e0e0e0")
        self.separator.pack(fill="x", pady=(0, 20))

        # Contenedor para los campos (usando grid para alinear etiquetas y cajas)
        self.fields_frame = tk.Frame(self.main_frame, bg="white")
        self.fields_frame.pack()

        # Campo: Usuario
        self.lbl_user = tk.Label(self.fields_frame, text="Usser:", font=("Arial", 16), bg="white")
        self.lbl_user.grid(row=0, column=0, sticky="e", padx=10, pady=10)

        self.entry_user = tk.Entry(self.fields_frame, font=("Arial", 14), bd=1, relief="solid")
        self.entry_user.grid(row=0, column=1, pady=10)

        # Campo: Password
        self.lbl_pass = tk.Label(self.fields_frame, text="Password:", font=("Arial", 16), bg="white")
        self.lbl_pass.grid(row=1, column=0, sticky="e", padx=10, pady=10)

        self.entry_pass = tk.Entry(self.fields_frame, font=("Arial", 14), show="*", bd=1, relief="solid")
        self.entry_pass.grid(row=1, column=1, pady=10)

        # Botón Login
        btn_login = tk.Button(
            self.main_frame, 
            text="Login", 
            command=self.login,
            bg="#32CD32",    
            fg="white",        
            font=("Arial", 14),
            padx=20,
            relief="flat",
            cursor="hand2"
        )
        btn_login.pack(pady=(20, 0))

    #funcion para validar datos
    def login(self):
        self.controller.validar(
            self.entry_user.get(),
            self.entry_pass.get()
        )