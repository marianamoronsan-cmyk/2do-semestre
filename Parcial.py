class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.velocidad_actual = 0

    def acelerar(self, cantidad):
        self.velocidad_actual += cantidad
        print(f"{self.marca} {self.modelo} aceleró. Velocidad actual: {self.velocidad_actual} km/h")

    def frenar(self, cantidad):
        self.velocidad_actual = max(0, self.velocidad_actual - cantidad)
        print(f"{self.marca} {self.modelo} frenó. Velocidad actual: {self.velocidad_actual} km/h")

    def mostrar_info(self):
        print(f"Vehículo: {self.marca} {self.modelo} ({self.año})")
        print(f"Velocidad actual: {self.velocidad_actual} km/h")

class Carro(Vehiculo):
    def __init__(self, marca, modelo, año, num_puertas):
        super().__init__(marca, modelo, año)
        self.num_puertas = num_puertas

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Número de puertas: {self.num_puertas}")
        

class Moto(Vehiculo):
    def __init__(self, marca, modelo, año, cilindraje):
        super().__init__(marca, modelo, año)
        self.cilindraje = cilindraje

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Cilindraje: {self.cilindraje} cc")
     


class Bicicleta(Vehiculo):
    def __init__(self, marca, modelo, año, tipo):
        super().__init__(marca, modelo, año)
        self.tipo = tipo

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tipo de bicicleta: {self.tipo}")
       

carro1 = Carro("Toyota", "Corolla", 2020, 4)
carro2 = Carro("Mazda", "3", 2022, 5)

moto1 = Moto("Yamaha", "FZ", 2019, 150)
moto2 = Moto("Honda", "CBR", 2021, 300)

bici1 = Bicicleta("GW", "All Terrain", 2018, "Montaña")
bici2 = Bicicleta("Trek", "FX 3", 2023, "Urbana")


vehiculos = [carro1, carro2, moto1, moto2, bici1, bici2]


print(" INFORMACIÓN DE VEHÍCULOS ")
for v in vehiculos:
    v.mostrar_info()

print("\n SIMULACIÓN DE ACCIONES ")
carro1.acelerar(20)
carro1.frenar(5)

moto1.acelerar(30)
moto1.frenar(10)

bici1.acelerar(5)
bici1.frenar(2)



