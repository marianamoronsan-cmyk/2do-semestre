class Yo:
    def __init__(self, nombre, edad, estatura, ocupacion, estudiante):
       self.nombre = nombre
       self.edad = edad
       self.estatura = estatura
       self.ocupacion = ocupacion
       self.estudiante = estudiante
        

    def hablar(self):
        print(f"Hola soy {self.nombre}, Tengo {self.edad}, mido {self.estatura}, Soy {self.ocupacion} De {self.estudiante}")
     
       

  
Yo = Yo ("Mariana", " 17 años", "1,54", "estudiante", "Ing.informatica")


print(f"Mi nombre es : {Yo.nombre}")
print(f"Mi edad es : {Yo.edad}")
print(f"Mi estatura es : {Yo.estatura}")
print(f"Mi ocupacion es : {Yo.ocupacion}")
print(f"estudiante de: {Yo.estudiante}")

Yo.hablar()