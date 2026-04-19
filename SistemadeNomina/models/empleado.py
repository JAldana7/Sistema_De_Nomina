"""
Autor: Johan Aldana
Fecha: 10/04/2026
Fuente: Autoria propia
"""

from abc import ABC, abstractmethod #implementar metodos abstractos

#clase padre del programa
class Empleado(ABC):
    #atributos de la clase
    def __init__(self, nombre, identificacion, salario):
        self._nombre = nombre
        self._identificacion = identificacion
        self._salario = float(salario) if salario else 0.0

    #metodo abstacto de la clase
    @abstractmethod
    def calcular_salario(self):
        pass

    #metodo para mostrar la informacion del empleado
    def mostrar_informacion(self):
        return f"ID: {self._identificacion}\nName: {self._nombre}"
    
    #metodos getters y setters 
    @property
    def nombre(self):
        return self._nombre

    @property
    def identificacion(self):
        return self._identificacion

    @property
    def salario(self):
        return self._salario

#clases hijas con herencia de la clase padre(empleado)
class EmpleadoTiempoCompleto(Empleado):
    #atributos de la clase
    def __init__(self, nombre, identificacion, bonificaciones, salario=1000):
        super().__init__(nombre, identificacion, salario)
        self._bonificaciones = float(bonificaciones) if bonificaciones else 0.0

    def calcular_salario(self):
        return self._salario + self._bonificaciones
    
    def mostrar_informacion(self):
        return (
            super().mostrar_informacion() +
            f"\nType: Full time"
            f"\nBase salary: {self._salario}"
            f"\nFixed bonus: {self._bonificaciones}"
            f"\nTotal Salary: {self.calcular_salario()}"
        )

#clases hijas con herencia de la clase padre(empleado)
class EmpleadoPorHoras(Empleado):
    #atributos de la clase
    def __init__(self, nombre, identificacion, horas_trabajadas, valorhora):
        super().__init__(nombre, identificacion, 0)
        self._horas = float(horas_trabajadas) if horas_trabajadas else 0.0
        self._tarifa = float(valorhora) if valorhora else 0.0

    def calcular_salario(self):
        return self._horas * self._tarifa
    
    def mostrar_informacion(self):
        return (
            super().mostrar_informacion() +
            f"\nType: Hourly"
            f"\nHours worked: {self._horas}"
            f"\nHour value: {self._tarifa}"
            f"\nTotal Salary:{self.calcular_salario()}"
        )

#clases hijas con herencia de la clase padre(empleado)
class EmpleadoComision(Empleado):
    #atributos de la clase
    def __init__(self, nombre, identificacion, ventas, salario):
        super().__init__(nombre, identificacion, salario)
        self._ventas = float(ventas) if ventas else 0.0

    def calcular_salario(self):
        return self.salario + ((self.salario * 0.10) * self._ventas)
    
    def mostrar_informacion(self):
        return (
            super().mostrar_informacion() +
            f"\nType: Commission"
            f"\nBase salary: {self._salario}"
            f"\nSales: {self._ventas}"
            f"\nTotal Salary: {self.calcular_salario()}"
        )

#comportamiento si el empleado es bonificable
class Bonificable:
    #atributos de la clase
    def __init__(self):
        self.bonos_extras = [] #listas para agregar y almacenar bonos al empleado

    #funcion para agregar bonos en la lista
    def agregarbonificacion(self, monto):
        self.bonos_extras.append(float(monto)) 

    #funcion para obtener la sumatoria de la lista   
    def obtenerbonificaciones(self):
        return sum(self.bonos_extras)

#clases hijas con herencia de la clase empleadotiempocompleto y bonificable
class EmpleadoTiempoCompletoBonificado(EmpleadoTiempoCompleto, Bonificable):
    #atributos de la clase
    def __init__(self, nombre, identificacion, bonificaciones, salario=1000):
        EmpleadoTiempoCompleto.__init__(self, nombre, identificacion, bonificaciones, salario)
        Bonificable.__init__(self)

    def calcular_salario(self):
        return super().calcular_salario() + self.obtenerbonificaciones()
    
    def mostrar_informacion(self):
        return (super().mostrar_informacion() +
            f"\nPerformance bonus: {self.obtenerbonificaciones()}"
            #f"\nTotal Salary: {self.calcular_salario()}"
        )

        
