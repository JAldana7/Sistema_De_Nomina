"""
Autor: Johan Aldana 
Fecha: 10/04/2026
Fuente: Autoria propia
"""

#importacion importante para el buen funcionamiento del controller login, usando el modelo o clase usuario y tkinter para el uso de alertas
from models.usuario import Usuario
from tkinter import messagebox
from views.app_nomina_view import AppNominaView

#clase login
class LoginController:
    #atributos de la clase
    def __init__(self, view):
        self.view = view
        self.usuario = Usuario()

    #funcion para validar y avisar al usuario si los datos ingresados con correcto o incorrectos
    def validar(self, user, password):
        if self.usuario.validar_usuario(user, password):
            messagebox.showinfo("Success", "Correct login")
            self.view.ventana.destroy()
            AppNominaView()
        else:
            messagebox.showerror("Error", "Incorrect data")