from datetime import datetime
import hashlib

class SistemaLicencias:
    """Sistema de licencias y activación"""
    
    def __init__(self):
        self.__licencias_activas = []
    
    def generar_activacion(self, usuario: str, codigo_producto: str) -> str:
        clave = hashlib.md5(f"{usuario}{codigo_producto}{datetime.now()}".encode()).hexdigest()[:12]
        
        self.__licencias_activas.append({
            'usuario': usuario,
            'clave': clave,
            'producto': codigo_producto,
            'fecha': datetime.now().strftime("%Y-%m-%d")
        })
        
        return f" Licencia activada para {usuario} - Clave: {clave}"
    
    def verificar_licencia(self, usuario: str) -> bool:
        return any(l['usuario'] == usuario for l in self.__licencias_activas)
    
    def listar_licencias(self) -> str:
        if not self.__licencias_activas:
            return " Sin licencias activas"
        
        resultado = " LICENCIAS ACTIVAS:\n"
        for l in self.__licencias_activas:
            resultado += f"   {l['usuario']} - {l['producto']}\n"
        return resultado