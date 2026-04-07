from datetime import datetime

class SistemaResenas:

    def __init__(self):
        self.__reseñas = []
        self.__promedio = 0.0
    
    def agregar_reseña(self, usuario: str, comentario: str, calificacion: int) -> str:
        if calificacion < 1 or calificacion > 5:
            return " Calificación debe ser entre 1 y 5"
        
        self.__reseñas.append({
            'usuario': usuario,
            'comentario': comentario,
            'calificacion': calificacion,
            'fecha': datetime.now().strftime("%Y-%m-%d")
        })
        
        total = sum(r['calificacion'] for r in self.__reseñas)
        self.__promedio = total / len(self.__reseñas)
        return f" Reseña de {usuario} agregada ({calificacion}/5)"
    
    def obtener_promedio(self) -> float:
        return self.__promedio
    
    def mostrar_reseñas(self) -> str:
        if not self.__reseñas:
            return " Sin reseñas"
        
        resultado = " RESEÑAS:\n"
        for r in self.__reseñas:
            estrellas = "" * r['calificacion']
            resultado += f"   {r['usuario']}: {estrellas} - '{r['comentario']}'\n"
        return resultado