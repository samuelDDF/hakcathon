

datos_meteorologicos = {"dato1": #diccionario con los datos del excel
    {                                                           
        "fecha": "2024-06-01",
        "departamento": "La Guajira",
        "radiacion_solar_kw": 6.1,
        "velocidad_viento_m": 7.2,
        "temperatura": 33.2
    },
    "dato2":
    {
        "fecha": "2024-06-02",
        "departamento": "Atlántico",
        "radiacion_solar_kw": 5.4,
        "velocidad_viento_m": 5.6,
        "temperatura": 30.1
    },
    "dato3":
    {
        "fecha": "2024-06-03",
        "departamento": "Cesar",
        "radiacion_solar_kw": 4.7,
        "velocidad_viento_m": 6.3,
        "temperatura": 31.5
    },
    "dato4":
    {
        "fecha": "2024-06-04",
        "departamento": "Magdalena",
        "radiacion_solar_kw": 5.8,
        "velocidad_viento_m": 6.9,
        "temperatura": 32.0
    },
    "dato5":
    {
        "fecha": "2024-06-05",
        "departamento": "Cesar",
        "radiacion_solar_kw": 4.9,
        "velocidad_viento_m": 5.1,
        "temperatura": 30.8
    }
}



#listas
readiacion_solar = [6.1, 5.4, 4.7, 5.8, 4.9]
viento= [7.2, 5.6, 6.3, 6.9, 5.1]
temperatura = [33.2, 30.1, 31.5, 32, 30.8]

def promedio(lista):
    return sum(lista) / len(lista)

def maximo(lista):
    return max(lista)

promedio_radiacion_solar = promedio(readiacion_solar)
maximo_radiacion_solar = maximo(readiacion_solar)
promedio_viento = promedio(viento)
maximo_viento = maximo(viento)
promedio_temperatura = promedio(temperatura)
maximo_temperatura = maximo(temperatura)

