class Jugador:
    def __init__(self, nombre, dorsal, rol):
        self.nombre = nombre
        self.dorsal = dorsal
        self.rol = rol
        self.goles = 0

    
        self.goles_tapados = 0
        self.bloqueos = 0
        self.jugadas = 0
        self.tiros_arco = 0

    def poner_goles(self, cantidad):
        self.goles += cantidad  

    def poner_estadisticas(self):
       
        if self.rol == "Arquero":
            self.goles_tapados = int(input(f"¿Cuántos goles tapó {self.nombre}? "))
        elif self.rol == "Lateral":
            self.bloqueos = int(input(f"¿Cuántos jugadores bloqueó {self.nombre}? "))
        elif self.rol == "Armador":
            self.jugadas = int(input(f"¿Cuántas jugadas/parés realizó {self.nombre}? "))
        elif self.rol == "Delantero":
            self.tiros_arco = int(input(f"¿Cuántos tiros al arco hizo {self.nombre}? "))

    def mostrar_info(self):
        print(f"{self.nombre} #{self.dorsal} - Rol: {self.rol}, Goles: {self.goles}")

     
        if self.rol == "Arquero":
            print(f"   Goles tapados: {self.goles_tapados}")
        elif self.rol == "Lateral":
            print(f"   Bloqueos: {self.bloqueos}")
        elif self.rol == "Armador":
            print(f"   Jugadas realizadas: {self.jugadas}")
        elif self.rol == "Delantero":
            print(f"   Tiros al arco: {self.tiros_arco}")


portugal = [
    Jugador("Rui Patricio", 1, "Arquero"),
    Jugador("Cancelo", 2, "Lateral"),
    Jugador("Guerreiro", 3, "Lateral"),
    Jugador("Bruno Fernandes", 8, "Armador"),
    Jugador("Cristiano Ronaldo", 7, "Delantero")
]

brasil = [
    Jugador("Alisson", 1, "Arquero"),
    Jugador("Danilo", 2, "Lateral"),
    Jugador("Alex Sandro", 3, "Lateral"),
    Jugador("Paquetá", 8, "Armador"),
    Jugador("Neymar Jr", 10, "Delantero")
]


print(" PARTIDO: PORTUGAL vs BRASIL\n")

tiempo = 1

while tiempo <= 2:   
    print(f"\n TIEMPO {tiempo} \n")

    print(" GOLES DEL EQUIPO PORTUGAL:\n")
    for j in portugal:
        while True:
            try:
                goles = int(input(f"¿Cuántos goles hizo {j.nombre} en este tiempo? "))
                if goles < 0:
                    print("No puede ser negativo.")
                else:
                    j.poner_goles(goles)
                    break
            except:
                print("Ingrese un número válido.")

    print("\n ESTADÍSTICAS ADICIONALES PORTUGAL:")
    for j in portugal:
        j.poner_estadisticas()

    print("\n GOLES DEL EQUIPO BRASIL:\n")
    for j in brasil:
        while True:
            try:
                goles = int(input(f"¿Cuántos goles hizo {j.nombre} en este tiempo? "))
                if goles < 0:
                    print("No puede ser negativo.")
                else:
                    j.poner_goles(goles)
                    break
            except:
                print("Ingrese un número válido.")

    print("\n ESTADÍSTICAS ADICIONALES BRASIL:")
    for j in brasil:
        j.poner_estadisticas()

    
    seguir = input("\n¿El partido continúa? (0 = NO, 1 = SÍ): ")

    if seguir == "0":
        break
    else:
        tiempo += 1

goles_portugal = sum(j.goles for j in portugal)
goles_brasil = sum(j.goles for j in brasil)

print("\n MARCADOR FINAL ")
print(f"Portugal {goles_portugal}  -  {goles_brasil} Brasil")


print("\n PORTUGAL ")
for j in portugal:
    j.mostrar_info()

print("\n BRASIL ")
for j in brasil:
    j.mostrar_info()

print("\nFin del partido.\n")
