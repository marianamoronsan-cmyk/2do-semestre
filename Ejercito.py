
class Militar:
    def __init__(self, nombre, rango, id, peloton):
        self.nombre = nombre
        self.rango = rango
        self.id = id
        self.peloton = peloton

    def mostrar_informacion(self):
        print(f"ID: {self.id}")
        print(f"Nombre: {self.nombre}")
        print(f"Rango: {self.rango}")
        print(f"Pelotón: {self.peloton}")


class SoldadoRaso(Militar):
    def __init__(self, nombre, rango, id, peloton, alias, tiempo_servicio_prestar):
        super().__init__(nombre, rango, id, peloton)
        self.alias = alias
        self.tiempo_servicio_prestar = tiempo_servicio_prestar

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Alias: {self.alias}")
        print(f"Tiempo de servicio a prestar: {self.tiempo_servicio_prestar}")
        print("-" * 40)

class Cabo(Militar):
    def __init__(self, nombre, rango, id, peloton, tiempo_servicio_prestado):
        super().__init__(nombre, rango, id, peloton)
        self.tiempo_servicio_prestado = tiempo_servicio_prestado

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Tiempo de servicio prestado: {self.tiempo_servicio_prestado}")
        print("-" * 40)

class Sargento(Militar):
    def __init__(self, nombre, rango, id, peloton, peloton_a_cargo):
        super().__init__(nombre, rango, id, peloton)
        self.peloton_a_cargo = peloton_a_cargo

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Pelotón a cargo: {self.peloton_a_cargo}")
        print("-" * 40)

class Teniente(Militar):
    def __init__(self, nombre, rango, id, peloton, num_oficiales_cargo):
        super().__init__(nombre, rango, id, peloton)
        self.num_oficiales_cargo = num_oficiales_cargo

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Número de oficiales a cargo: {self.num_oficiales_cargo}")
        print("-" * 40)

class General(Militar):
    def __init__(self, nombre, rango, id, peloton, batallon_a_cargo):
        super().__init__(nombre, rango, id, peloton)
        self.batallon_a_cargo = batallon_a_cargo

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Batallón a cargo: {self.batallon_a_cargo}")
        print("-" * 40)

soldado = SoldadoRaso("Juan Pérez", "Soldado Raso", 1111, "Pelotón Alfa", "El Fuerte", "2 años")
cabo = Cabo("Luis Gómez", "Cabo", 1752, "Pelotón Bravo", "3 años")
sargento = Sargento("Carlos Ruiz", "Sargento", 1063, "Pelotón Charlie", "Pelotón Delta")
teniente = Teniente("Ana Torres", "Teniente", 1849, "Pelotón Élite", 5)
general = General("Marcos Díaz", "General", 1105, "Pelotón Comando", "Batallón Águila")

soldado.mostrar_informacion()
cabo.mostrar_informacion()
sargento.mostrar_informacion()
teniente.mostrar_informacion()
general.mostrar_informacion()


