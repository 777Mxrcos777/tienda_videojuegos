from abc import ABC, abstractmethod

class ProductoDigital(ABC):
  
    def __init__(self, nombre: str, precio: float, codigo: str):
        self.nombre = nombre
        self.precio = precio
        self.codigo = codigo
    
    @abstractmethod
    def mostrar_info(self) -> str:
        pass
    
    @abstractmethod
    def __str__(self):
        pass