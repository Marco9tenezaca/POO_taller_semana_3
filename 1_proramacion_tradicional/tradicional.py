
"""Programación Tradicional."""
"""Sistema básico de registro y visualización de mascotas usando variables y funciones."""
def registrar_mascota() -> dict:
    """Solicita por teclado los datos básicos de una mascota y los retorna en un diccionario."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato, Ave): ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número entero para la edad.")

    # Se almacenan los datos
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }
    return mascota


def mostrar_mascota(mascota: dict) -> None:
    """Muestra de forma organizada la información registrada de una mascota."""
    print("\n--- Información de la Mascota (Enfoque Tradicional) ---")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} {'año' if mascota['edad'] == 1 else 'años'}")
    print("------------------------------------------------------")


def main() -> None: 
    """Coordina el flujo principal del programa tradicional."""
    print("=== Registro de Mascotas - Programación Tradicional ===")
    mascotas = []

    while True:
        nueva_mascota = registrar_mascota()
        mascotas.append(nueva_mascota)

        continuar = input("\n¿Desea registrar otra mascota? (s/n): ").strip().lower()
        if continuar != "s":
            break

    print("\n=== Resumen de Mascotas Registradas ===")
    for idx, mascota in enumerate(mascotas, start=1):
        print(f"\nRegistro #{idx}")
        mostrar_mascota(mascota)


if __name__ == "__main__":
    main()