from producto_digital import ProductoDigital
from sistema_resenas import SistemaResenas
from sistema_licencias import SistemaLicencias

class Videojuego(ProductoDigital, SistemaResenas, SistemaLicencias):
    
    def __init__(self, nombre: str, precio: float, codigo: str, genero: str, plataforma: str):
        ProductoDigital.__init__(self, nombre, precio, codigo)
        SistemaResenas.__init__(self)
        SistemaLicencias.__init__(self)

        self.__genero = genero
        self.__plataforma = plataforma
        self.__descargas = 0

    def mostrar_info(self) -> str:
        return f" {self.nombre} | {self.__genero} | {self.__plataforma} | ${self.precio:,.2f} | 📥 {self.__descargas} descargas"
    
    def __str__(self):
        return f" {self.nombre} - {self.__genero} (${self.precio:,.2f})"

    def descargar(self, usuario: str) -> str:
        self.__descargas += 1
        return f" {usuario} descargó {self.nombre}\n   {self.generar_activacion(usuario, self.codigo)}"

    @property
    def genero(self):
        return self.__genero
    
    @genero.setter
    def genero(self, valor):
        generos_validos = ["Acción", "Aventura", "RPG", "Deportes", "Estrategia"]
        if valor not in generos_validos:
            raise ValueError(f"Género inválido. Opciones: {generos_validos}")
        self.__genero = valor
    
    @property
    def plataforma(self):
        return self.__plataforma
    
    @plataforma.setter
    def plataforma(self, valor):
        plataformas_validas = ["PC", "PlayStation", "Xbox", "Nintendo Switch"]
        if valor not in plataformas_validas:
            raise ValueError(f"Plataforma inválida. Opciones: {plataformas_validas}")
        self.__plataforma = valor
    
    @property
    def descargas(self):
        return self.__descargas