class ShizukuMurasaki:
    def __init__(self):
        self.nombre = "Shizuku Murasaki"
        self.afiliacion = "Brigada Fantasma"
        self.tipo_nen = "Conjuradora"
        self.apariencia = "Baja, piel clara, cabello corto y negro."
        self.vestuario = (
            "ropa casual que consiste en un suéter de cuello de tortuga negro y un par de jeans." 
            "siempre se le ve usando anteojos negros con marco y un collar"
            "anduna cruz invertida que tiene un diseño similar a la insignia detrás de gabardina de Chrollo." 
            "Lleva un par de pulseras sobre sus mangas,uno en cada una de sus muñecas"
        )
        self.personalidad = (
            "Tranquila y algo distraída, pero en combate se vuelve fría y muy precisa."
        )
        self.habilidades = [
            "Deme-chan: una aspiradora Nen que puede absorber casi cualquier cosa no viva.",
            "Buena puntería y movimientos rápidos.",
            "Pelea sin mostrar muchas emociones."
        ]
        self.historia = (
            "Shizuku es parte de la Brigada Fantasma. Aunque parece ingenua, es muy peligrosa. "
            "Tiene una forma de ser curiosa y un poco torpe, pero es leal a su grupo."
        )

    def describir(self):
        print(f"Hola, soy {self.nombre}, que fastidio.\n")
        print("Nombre:", self.nombre)
        print("Afiliación:", self.afiliacion)
        print("Tipo de Nen:", self.tipo_nen)
        print("Apariencia:", self.apariencia)
        print("Vestuario:", self.vestuario)
        print("Personalidad:", self.personalidad)
        print("Habilidades:")
        for h in self.habilidades:
            print("-", h)
        print("Historia:", self.historia)

shizuku = ShizukuMurasaki()
shizuku.describir()


class ChrolloLucilfer:
    def __init__(self):
        print(" CHROLLO LUCILFER")
        self.nombre = "Chrollo Lucilfer"
        self.afiliacion = "Líder de la Brigada Fantasma"
        self.tipo_nen = "Especialista"
        self.apariencia = "Cabello oscuro, mirada tranquila pero seria, con un aire misterioso."
        self.vestuario = (
            "Suele vestir un abrigo morado oscuro con cuello y puños de piel blanca"
            "desabrochado para dejar al descubierto su musculatura."
            "El abrigo lleva estampada en la espalda una cruz de San Pedro dorada con dos cuernos."
        )
        self.personalidad = "Inteligente, calmado y muy seguro de sí mismo. Siempre parece estar un paso adelante."
        self.habilidades = [
            "Skill Hunter: puede robar habilidades Nen de otros usando su libro.",
            "Gran estratega y muy observador.",
            "Combate cuerpo a cuerpo con buena técnica."
        ]
        self.historia = (
            "Es el fundador y líder de la Brigada Fantasma. "
            "Tiene un gran control sobre su grupo y rara vez muestra sus emociones. "
            "Aunque parece tranquilo, es capaz de hacer cosas muy frías si es necesario."
        )

    def describir(self):
        print(f"Hola, soy {self.nombre}, y el arte del robo es elegancia.\n")
        print(f"Afiliación: {self.afiliacion}")
        print(f"Tipo de Nen: {self.tipo_nen}")
        print(f"Apariencia: {self.apariencia}")
        print(f"Vestuario: {self.vestuario}")
        print(f"Personalidad: {self.personalidad}")
        print("Habilidades:")
        for h in self.habilidades:
            print(" -", h)
        print("Historia:", self.historia)

chrollo = ChrolloLucilfer()
chrollo.describir()