"""
Autor: Johan Aldana 
Fecha: 10/04/2026
Fuente: Autoria propia
"""

#Archivo para hacer uso del archivo JSON

import json

#funcion para guardar los datos de los empleados
def guardar_empleados(ruta, empleados):
    data = []

    for emp in empleados:
        tipo = type(emp).__name__

        #Almacenar datos del empleado tiempo completo
        if tipo == "EmpleadoTiempoCompleto":
            data.append({
                "tipo": tipo,
                "nombre": emp._nombre,
                "id": emp._identificacion,
                "salario_base": emp._salario
            })

        #Almacenar datos del empleado tiempo completo bonificado
        elif tipo == "EmpleadoTiempoCompletoBonificado":
            data.append({
            "tipo": tipo,
            "nombre": emp._nombre,
            "id": emp._identificacion,
            "salario": emp._salario,
            "bonificaciones": getattr(emp, "bonificaciones", 0),
            "bonos_extras": getattr(emp, "bonos_extras", [])
            })

        #Almacenar datos del empleado por horas
        elif tipo == "EmpleadoPorHoras":
            data.append({
                "tipo": tipo,
                "nombre": emp._nombre,
                "id": emp._identificacion,
                "horas": emp._horas,
                "tarifa": emp._tarifa
            })

        #Almacenar datos del empleado comision
        elif tipo == "EmpleadoComision":
            data.append({
                "tipo": tipo,
                "nombre": emp._nombre,
                "id": emp._identificacion,
                "salario": emp._salario,
                "ventas": emp._ventas
            })

    with open(ruta, "w") as f:
        json.dump(data, f, indent=4)

#funcion para cargar los datos guardados en el archivo JSON
def cargar_empleados(ruta, clases):
    empleados = []

    try:
        with open(ruta, "r") as f:
            data = json.load(f)

        for e in data:
            tipo = e["tipo"]

            if tipo == "EmpleadoTiempoCompleto":
                obj = clases["tc"](e["nombre"], e["id"], e["salario_base"])

            elif tipo == "EmpleadoTiempoCompletoBonificado":
                obj = clases["tcb"](
                    e["nombre"],
                    e["id"],
                    e["bonificaciones"],
                    e["salario"]
                )

                for b in e.get("bonos_extras", []):
                    obj.agregarbonificacion(b)

            elif tipo == "EmpleadoPorHoras":
                obj = clases["ph"](e["nombre"], e["id"], e["horas"], e["tarifa"])

            elif tipo == "EmpleadoComision":
                obj = clases["com"](e["nombre"], e["id"], e["salario"], e["ventas"])

            empleados.append(obj)

    except Exception as e:
        print("Error cargando JSON:", e)

    return empleados