import random

# Cantidad de datos simulados
n = 20

# Generar datos climáticos simulados
temperatura = [random.uniform(20, 35) for _ in range(n)]   # °C
viento = [random.uniform(2, 15) for _ in range(n)]         # m/s
radiacion = [random.uniform(200, 1000) for _ in range(n)]  # W/m2

# Funciones para calcular promedio y máximo
def promedio(lista):
    return sum(lista) / len(lista)

def maximo(lista):
    return max(lista)

# Análisis por tecnología
# Solar depende principalmente de radiación y temperatura
solar_prom_rad = promedio(radiacion)
solar_max_rad = maximo(radiacion)

solar_prom_temp = promedio(temperatura)
solar_max_temp = maximo(temperatura)

# Eólica depende del viento
eolica_prom_viento = promedio(viento)
eolica_max_viento = maximo(viento)

# Reporte
print("===== REPORTE CLIMÁTICO =====\n")

print("🔆 Tecnología Solar:")
print(f"Promedio Radiación: {solar_prom_rad:.2f} W/m2")
print(f"Máxima Radiación: {solar_max_rad:.2f} W/m2")
print(f"Promedio Temperatura: {solar_prom_temp:.2f} °C")
print(f"Máxima Temperatura: {solar_max_temp:.2f} °C\n")

print("🌬️ Tecnología Eólica:")
print(f"Promedio Velocidad del Viento: {eolica_prom_viento:.2f} m/s")
print(f"Máxima Velocidad del Viento: {eolica_max_viento:.2f} m/s\n")

print("===== FIN DEL REPORTE =====")


diccionaro = {
    "Solar": {
    "Radiacion" : {"Promedio": solar_prom_rad, 
                 "Maximos": solar_max_rad },
    "Temperatura": {"Pomedio": solar_prom_temp,
                    "Maximos":solar_max_temp}},
    "Eolica": {
        "velocidad": {
            "promedio": eolica_prom_viento,
            "Maximo": eolica_max_viento
        }
    }
}
#tomamos las keys
#print(tuple(diccionaro))

#le asignamos a una variable nuestras keys
imprimir = str(tuple(diccionaro))              
imprimir1= str(tuple(diccionaro["Solar"]))
imprimir2= str(tuple(diccionaro["Eolica"]))
suma = imprimir1 + f"{"":~^5}" + imprimir2
print(suma)

def txt_upperr(*texts):
    for _ in texts:
        print(f"{_:~^40}")

def txt_upper(*texts):
    for _ in texts:
        print(f"{_:~^100}")

txt_upper("| Energias |")
txt_upper(imprimir)
txt_upper(suma)