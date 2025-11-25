class Vehiculo:
    def __init__(self, marca, modelo, color, velocidad):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad
        self.velocidad_actual = 0 

    
    def mostrar_info(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Velocidad: {self.velocidad} km/h")
        print(f"Velocidad actual: {self.velocidad_actual} km/h")

    def acelerar(self, cantidad):
        if self.velocidad_actual + cantidad <= self.velocidad:
            self.velocidad_actual += cantidad
        else:
            self.velocidad_actual = self.velocidad
        print(f"El vehículo aceleró a {self.velocidad_actual} km/h")

   
    def frenar(self, cantidad):
        if self.velocidad_actual - cantidad >= 0:
            self.velocidad_actual -= cantidad
        else:
            self.velocidad_actual = 0
        print(f"El vehículo frenó a {self.velocidad_actual} km/h")


mi_auto = Vehiculo("Lamborghini", "Gallardo", "verde", 90)

mi_auto.mostrar_info()
mi_auto.acelerar(100)
mi_auto.acelerar(150)
mi_auto.frenar(60)


