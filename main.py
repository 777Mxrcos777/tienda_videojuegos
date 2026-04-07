from videojuego import Videojuego

if __name__ == "__main__":
    print("=" * 60)
    print(" TIENDA DE VIDEOJUEGOS - DEMOSTRACIÓN POO")
    print("=" * 60)

    print("\n CREANDO 3 VIDEOJUEGOS:\n")
    
    juego1 = Videojuego("CyberQuest", 249.99, "CQ-001", "RPG", "PC")
    juego2 = Videojuego("Mario Galaxy", 189.99, "MG-002", "Aventura", "Nintendo Switch")
    juego3 = Videojuego("FIFA 2025", 159.99, "FIFA-003", "Deportes", "PlayStation")

    print("\n POLIMORFISMO (métodos heredados):\n")
    for juego in [juego1, juego2, juego3]:
        print(juego)                     # __str__
        print(f"   {juego.mostrar_info()}")  # mostrar_info()
        print()

    print("\n ENCAPSULAMIENTO (getters/setters con validación):\n")
    
    print(f" Género actual de CyberQuest: {juego1.genero}")
    print(" Cambiando género a 'Acción'...")
    juego1.genero = "Acción"
    print(f"   Nuevo género: {juego1.genero}")
    
    print("\n Intentando género inválido 'Musical':")
    try:
        juego1.genero = "Musical"
    except ValueError as e:
        print(f"   Error: {e}")
    
    print(f"\n Plataforma actual: {juego1.plataforma}")
    print(" Cambiando plataforma a 'Xbox'...")
    juego1.plataforma = "Xbox"
    print(f"   Nueva plataforma: {juego1.plataforma}")

    print("\n ATRIBUTO PRIVADO (descargas):")
    try:
        print(juego1.__descargas)
    except AttributeError:
        print("    No se puede acceder directamente a '__descargas'")
    print(f"    Acceso vía getter: {juego1.descargas} descargas")

    print("\n SISTEMA DE RESEÑAS:")
    print(juego1.agregar_reseña("GamerPro", "Excelente juego!", 5))
    print(juego1.agregar_reseña("Juan", "Muy bueno", 4))
    print(f" Promedio: {juego1.obtener_promedio():.1f}/5")
    print(juego1.mostrar_reseñas())
    
    print("\n SISTEMA DE LICENCIAS:")
    print(juego1.descargar("CarlosGamer"))
    print(juego1.descargar("AnaGamer"))
    print(juego1.listar_licencias())
    
    print("\n" + "=" * 60)
    print(" DEMOSTRACIÓN COMPLETADA")