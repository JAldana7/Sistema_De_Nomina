"""
Autor: Johan Aldana
Fecha: 10/04/2026
Fuente: Autoria propia
"""

#importacion importante como las clases principales y las hijas para correcto funcionamiento de controller_nomina
from utils.json_utils import guardar_empleados, cargar_empleados
from models.empleado import EmpleadoTiempoCompleto, EmpleadoPorHoras, EmpleadoComision, EmpleadoTiempoCompletoBonificado

#Clase controlador del empleado
class EmpleadoController:
    #atributos de la clase
    def __init__(self):
        self.empleados = [] #lista de empleados
        self.ruta = "empleados.json" #cargar el archivo JSON

        #cargar los datos en la lista empleados
        self.empleados = cargar_empleados(self.ruta, {
            "tc": EmpleadoTiempoCompleto,
            "ph": EmpleadoPorHoras,
            "com": EmpleadoComision,
            "tcb": EmpleadoTiempoCompletoBonificado
        })
    
    #funcion para agregar nuevos empleados
    def agregar_empleado(self, emp):
        self.empleados.append(emp) #lista para almacenar datos

        try:
            print("Intentando guardar JSON...")  # comprobacion por consola
            guardar_empleados(self.ruta, self.empleados)
            print("Guardado exitoso")  #confirmacion de guardado
        except Exception as e:
            print("Error guardando:", e) #alerta de error al momento de guardar

    #funcion para eliminar empleado(NO EN USO)
    """
    def eliminar_empleado(self, index):
        if 0 <= index < len(self.empleados):
            self.empleados.pop(index)
    """
    #funcion para obtener los empleados
    def obtener_empleados(self):
        return self.empleados

    #funcion para calcular la nomina total
    def calcular_nomina_total(self):
        return sum(emp.calcular_salario() for emp in self.empleados)