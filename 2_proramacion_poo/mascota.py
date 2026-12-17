"""
Módulo que define la clase Mascota bajo el paradigma de Programación Orientada a Objetos.
"""


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """Inicializa los atributos principales de la mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola los datos de la mascota."""
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self) -> str:
        """Devuelve un sonido característico según la especie de la mascota."""
        especie_normalizada = self.especie.strip().lower()

        sonidos = {
            "perro": "¡Guau, guau!",
            "gato": "¡Miau, miau!",
            "ave": "¡Pío, pío!",
            "pájaro": "¡Pío, pío!",
            "vaca": "¡Muuu!",
            "cerdo": "¡Oink, oink!",
        }

        return sonidos.get(especie_normalizada, f"({self.nombre} emite un sonido característico)")