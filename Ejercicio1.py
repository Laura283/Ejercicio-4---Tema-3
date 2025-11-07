class Barco:
    def __init__(self, nombre, posicionX=0, posicionY=0, velocidad=0, rumbo=0, numeroMunicion=10):
        self.nombre = nombre
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.velocidad = velocidad if 0 <= velocidad <= 20 else 0
        self.rumbo = rumbo if 1 <= rumbo <= 359 else 1
        self.numeroMunicion = numeroMunicion

    def __str__(self):
        return (f"Barco: {self.nombre}\n"
                f"Posición: ({self.posicionX}, {self.posicionY})\n"
                f"Velocidad: {self.velocidad} km/h\n"
                f"Rumbo: {self.rumbo}°\n"
                f"Munición: {self.numeroMunicion}\n")

    def disparar(self):
        if self.numeroMunicion > 0:
            self.numeroMunicion -= 1
            print(f"{self.nombre}: El barco ha disparado. Munición restante: {self.numeroMunicion}")
        else:
            print(f"{self.nombre}: ¡Sin munición!")

    def setVelocidad(self, nuevaVelocidad):
        if 0 <= nuevaVelocidad <= 20:
            self.velocidad = nuevaVelocidad
            print(f"{self.nombre}: Velocidad establecida en {self.velocidad} km/h")
        else:
            print(f"{self.nombre}: Velocidad fuera de rango (0–20 km/h)")

    def setRumbo(self, nuevoRumbo):
        if 1 <= nuevoRumbo <= 359:
            self.rumbo = nuevoRumbo
            print(f"{self.nombre}: Rumbo establecido en {self.rumbo}°")
        else:
            print(f"{self.nombre}: Rumbo fuera de rango (1–359°)")


# -----PROGRAMA PRINCIPAL-----
if __name__ == "__main__":

    barco1 = Barco("Titanic", 10, 20, 15, 90, 5)
    barco2 = Barco("Poseidón", 0, 0, 10, 180, 3)
    barco3 = Barco("Nautilus", 50, 50, 5, 270, 8)

    print("=== Estado inicial de los barcos ===")
    print(barco1)
    print(barco2)
    print(barco3)

    print("=== Probando métodos ===")

    barco1.disparar()
    barco1.setVelocidad(18)
    barco1.setRumbo(120)

    barco2.disparar()
    barco2.setVelocidad(25)
    barco2.setRumbo(45)

    barco3.disparar()
    barco3.disparar()
    barco3.setVelocidad(12)
    barco3.setRumbo(300)

    print("\n=== Estado final de los barcos ===")
    print(barco1)
    print(barco2)
    print(barco3)
