# Programa para calcular el promedio semanal de temperaturas usando POO
# Se define una clase ClimaSemanal que encapsula datos y comportamiento
class ClimaSemanal:
    """
    Esta clase representa el clima de una semana.
    Los atributos son: temperaturas (lista de 7 floats)
    Los métodos son: ingresar datos, calcular promedio, mostrar resumen
    """
    def __init__(self):
        """El constructor: inicializa la lista de temperaturas vacía"""
        self.temperaturas = []
        self.dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    def ingresar_temperaturas(self):
            """Este método es para ingresar las 7 temperaturas diarias"""
            print("Ingresa las temperaturas diarias de la semana (en °C):")
            self.temperaturas = []
            for dia in self.dias:
                while True:
                  try:
                    temp = float(input(f"Temperatura del {dia}: "))
                    self.temperaturas.append(temp)
                    break
                  except ValueError:
                    print("Por favor, ingresa un número válido.")

    def calcular_promedio(self): 
        """Este método va calcular y retornar el promedio semanal"""
        if len(self.temperaturas) == 0:
            return 0.0
        return sum(self.temperaturas) / len(self.temperaturas)
    def mostrar_resumen(self):
        """Este método muestra las temperaturas y el promedio"""
        promedio = self.calcular_promedio()
        print("\n--- Resumen semanal (POO) ---")
        for i, temp in enumerate(self.temperaturas):
            print(f"{self.dias[i]}: {temp}°C")
        print(f"\nPromedio semanal: {promedio:.2f}°C")

 # Uso de la clase (programa principal)    
def main():
    print("Cálculo de promedio semanal del clima - Versión Orientada a Objetos\n")

    # Creamos una instancia (objeto) de la clase
    semana = ClimaSemanal()
    # Usamos los métodos del objeto
    semana.ingresar_temperaturas()
    semana.mostrar_resumen()
if __name__ == "__main__":
    main()                          

