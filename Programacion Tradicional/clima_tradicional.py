# Programa para calcular el promedio semanal de temperaturas usando programación tradicional
# Utilizamos funciones y listas simples
def ingresar_temperaturas():
    """
    Esta función pide al usuario las temperaturas diarias de la semana.
    Retornamos una lista con 7 temperaturas (float).
    """
    dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    temperaturas = []
    print("Ingresa las temperaturas diarias de la semana (en °C):")
    for dia in dias:
        while True:
            try:
                temp = float(input(f"Temperatura del {dia}: "))
                temperaturas.append(temp)
                break
            except ValueError:
                print("Por favor, ingresa un número válido.")
    return temperaturas
def calcular_promedio(temperaturas):
    """
    Esta Función calcula el promedio de una lista de temperaturas.
    Recibe: lista de floats
    Retorna: promedio (float)
    """
    if len(temperaturas) == 0:
        return 0
    return sum(temperaturas) / len(temperaturas)
def mostrar_resultado(temperaturas, promedio):
    """
    Esta función muestra las temperaturas ingresadas y el promedio semanal.
    """
    print("\n--- Resumen semanal ---")
    dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    for i, temp in enumerate(temperaturas):
        print(f"{dias[i]}: {temp}°C")
    print(f"\nPromedio semanal: {promedio:.2f}°C")

# Programa principal (lógica funcional)

def main():
    print("Cálculo de promedio semanal del clima - Versión Tradicional\n")
    temps = ingresar_temperaturas()
    prom = calcular_promedio(temps)
    mostrar_resultado(temps, prom)

# Ejecutar el programa
if __name__ == "__main__":
    main()    