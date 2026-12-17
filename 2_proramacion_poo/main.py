"""Programación Orientada a Objetos Crea al menos dos instancias de la clase Mascota y ejecuta sus métodos."""

from mascota import Mascota


def main() -> None:
    """Crea objetos de la clase Mascota, muestra su información y ejecuta hacer_sonido()."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Se crean al menos dos objetos de la clase Mascota con sus atributos (nombre, especie, edad)
    mascota_1 = Mascota(nombre="Max", especie="Perro", edad=1)
    mascota_2 = Mascota(nombre="Luna", especie="Gato", edad=3)

    mascotas = [mascota_1, mascota_2]

    # Se ejecuta mostrar_informacion() y hacer_sonido() en cada objeto
    for indice, mascota in enumerate(mascotas, start=1):
        print(f"Mascota #{indice}:")
        mascota.mostrar_informacion()
        print("Sonido:", mascota.hacer_sonido())
        print()


if __name__ == "__main__":
    main()