import tkinter as tk
from tkinter import ttk, messagebox
import math
import pygame
import threading
import time

# --------------------------
# Clase del ejercicio anterior
# --------------------------
class Barco:
    def __init__(self, nombre, posicionX=0, posicionY=0, velocidad=0, rumbo=0, numeroMunicion=10):
        self.nombre = nombre
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.velocidad = velocidad if 0 <= velocidad <= 20 else 0
        self.rumbo = rumbo if 1 <= rumbo <= 359 else 1
        self.numeroMunicion = numeroMunicion

    def __str__(self):
        return (f"{self.nombre} | Pos:({self.posicionX:.1f}, {self.posicionY:.1f}) "
                f"Vel:{self.velocidad} Rumbo:{self.rumbo}° Munición:{self.numeroMunicion}")

    def disparar(self):
        if self.numeroMunicion > 0:
            self.numeroMunicion -= 1
            print(f"{self.nombre} ha disparado. Munición restante: {self.numeroMunicion}")
            return True
        else:
            print(f"{self.nombre}: ¡Sin munición!")
            return False

    def setVelocidad(self, nuevaVelocidad):
        if 0 <= nuevaVelocidad <= 20:
            self.velocidad = nuevaVelocidad

    def setRumbo(self, nuevoRumbo):
        if 1 <= nuevoRumbo <= 359:
            self.rumbo = nuevoRumbo

    def mover(self):
        # Movimiento simple basado en velocidad y rumbo
        rad = math.radians(self.rumbo)
        self.posicionX += math.cos(rad) * (self.velocidad / 5)
        self.posicionY += math.sin(rad) * (self.velocidad / 5)


# --------------------------
# Interfaz gráfica
# --------------------------
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Barcos")
        self.root.geometry("800x600")

        # Inicializar pygame para sonido
        pygame.mixer.init()
        try:
            pygame.mixer.music.load("fondo.mp3")  # Música de fondo
            pygame.mixer.music.play(-1)
        except:
            print("⚠️ No se encontró 'fondo.mp3' para el sonido de fondo.")

        try:
            self.sonido_disparo = pygame.mixer.Sound("disparo.mp3")
        except:
            self.sonido_disparo = None
            print("⚠️ No se encontró 'disparo.mp3' para el sonido de disparo.")

        # Lista de barcos
        self.barcos = []
        self.barco_activo = None

        # Canvas para mostrar barcos
        self.canvas = tk.Canvas(self.root, bg="lightblue")
        self.canvas.pack(fill="both", expand=True)

        # Cargar imagen de barco
        try:
            self.img_barco = tk.PhotoImage(file="barco.png")
        except:
            self.img_barco = None
            print("⚠️ No se encontró 'barco.png', se usará un rectángulo.")

        # Panel de control
        frame = tk.Frame(self.root)
        frame.pack(side="bottom", fill="x")

        ttk.Button(frame, text="Crear Barco", command=self.crear_barco).pack(side="left", padx=5)
        ttk.Label(frame, text="Seleccionar barco:").pack(side="left")
        self.combo_barcos = ttk.Combobox(frame, state="readonly")
        self.combo_barcos.pack(side="left")
        self.combo_barcos.bind("<<ComboboxSelected>>", self.seleccionar_barco)

        ttk.Button(frame, text="↑ Aumentar Velocidad", command=self.aumentar_velocidad).pack(side="left", padx=5)
        ttk.Button(frame, text="↓ Disminuir Velocidad", command=self.disminuir_velocidad).pack(side="left", padx=5)
        ttk.Button(frame, text="↻ Cambiar Rumbo", command=self.cambiar_rumbo).pack(side="left", padx=5)
        ttk.Button(frame, text="🔥 Disparar", command=self.disparar).pack(side="left", padx=5)

        # Iniciar hilo de movimiento
        self.running = True
        threading.Thread(target=self.actualizar_posiciones, daemon=True).start()

    # --------------------------
    # Métodos de interfaz
    # --------------------------
    def crear_barco(self):
        win = tk.Toplevel(self.root)
        win.title("Nuevo Barco")

        tk.Label(win, text="Nombre:").grid(row=0, column=0)
        nombre = tk.Entry(win)
        nombre.grid(row=0, column=1)

        tk.Label(win, text="Velocidad (0–20):").grid(row=1, column=0)
        velocidad = tk.Entry(win)
        velocidad.grid(row=1, column=1)

        tk.Label(win, text="Rumbo (1–359):").grid(row=2, column=0)
        rumbo = tk.Entry(win)
        rumbo.grid(row=2, column=1)

        tk.Label(win, text="Munición:").grid(row=3, column=0)
        municion = tk.Entry(win)
        municion.grid(row=3, column=1)

        def guardar():
            try:
                b = Barco(
                    nombre.get(),
                    posicionX=400, posicionY=300,
                    velocidad=float(velocidad.get()),
                    rumbo=int(rumbo.get()),
                    numeroMunicion=int(municion.get())
                )
                self.barcos.append(b)
                self.actualizar_lista_barcos()
                win.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Datos inválidos: {e}")

        ttk.Button(win, text="Guardar", command=guardar).grid(row=4, column=0, columnspan=2, pady=10)

    def actualizar_lista_barcos(self):
        nombres = [b.nombre for b in self.barcos]
        self.combo_barcos['values'] = nombres
        if nombres:
            self.combo_barcos.current(0)
            self.barco_activo = self.barcos[0]

    def seleccionar_barco(self, event):
        nombre = self.combo_barcos.get()
        for b in self.barcos:
            if b.nombre == nombre:
                self.barco_activo = b
                break

    def aumentar_velocidad(self):
        if self.barco_activo:
            self.barco_activo.setVelocidad(self.barco_activo.velocidad + 2)

    def disminuir_velocidad(self):
        if self.barco_activo:
            self.barco_activo.setVelocidad(self.barco_activo.velocidad - 2)

    def cambiar_rumbo(self):
        if self.barco_activo:
            nuevo = (self.barco_activo.rumbo + 45) % 360
            if nuevo == 0:
                nuevo = 1
            self.barco_activo.setRumbo(nuevo)

    def disparar(self):
        if self.barco_activo:
            if self.barco_activo.disparar():
                if self.sonido_disparo:
                    self.sonido_disparo.play()

    # --------------------------
    # Actualización visual
    # --------------------------
    def actualizar_posiciones(self):
        while self.running:
            self.canvas.delete("all")
            for barco in self.barcos:
                barco.mover()
                x, y = barco.posicionX, barco.posicionY
                if self.img_barco:
                    self.canvas.create_image(x, y, image=self.img_barco)
                else:
                    self.canvas.create_rectangle(x-10, y-10, x+10, y+10, fill="gray")
                self.canvas.create_text(x, y+30, text=barco.nombre, font=("Arial", 8, "bold"))
            time.sleep(0.1)

    def cerrar(self):
        self.running = False
        pygame.mixer.music.stop()
        self.root.destroy()


# --------------------------
# Programa principal
# --------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.protocol("WM_DELETE_WINDOW", app.cerrar)
    root.mainloop()
