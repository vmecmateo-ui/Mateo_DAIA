import os
import sys
from typing import List, Dict, Tuple
from recommendations import RecommendationEngine
from vehicles_db import VEHICLES_DATABASE

class AutomobileAdvisorChatbot:
    """
    Chatbot inteligente para asesoría en compra de automóviles
    """
    
    def __init__(self):
        self.engine = RecommendationEngine()
        self.conversation_history = []
        self.stage = 0  # Etapa de la conversación
        self.stages = [
            "greeting",
            "budget",
            "usage",
            "size",
            "efficiency",
            "features",
            "recommendations",
            "details"
        ]
        
    def clear_screen(self):
        """Limpia la pantalla según el sistema operativo"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Imprime el encabezado del chatbot"""
        print("\n" + "="*70)
        print(" "*15 + "🚗 ASESOR DE COMPRA DE AUTOMÓVILES 🚗")
        print("="*70 + "\n")
    
    def print_welcome(self):
        """Mensaje de bienvenida"""
        mensaje = """
¡Hola! Bienvenido al Asesor Inteligente de Compra de Automóviles.

Soy tu asistente virtual y te ayudaré a encontrar el vehículo perfecto basándome
en tus necesidades, presupuesto y preferencias personales.

Contamos con una amplia lista de vehículos de diferentes:
  • Categorías: Sedanes, SUVs, Camiones, Hatchbacks, Deportivos, Eléctricos e Híbridos
  • Marcas: Toyota, Honda, BMW, Mercedes-Benz, Tesla, Nissan, Ford, y muchas más
  • Precios: Desde económicos hasta de lujo

Responde mis preguntas con sinceridad para obtener las mejores recomendaciones.
Puedes escribir 'salir' en cualquier momento para terminar la conversación.
        """
        print(mensaje)
    
    def get_stage_greeting(self) -> str:
        return "¿Cuál es tu nombre?"
    
    def get_stage_budget(self) -> str:
        return """
¿Cuál es tu rango de presupuesto?
  1. Bajo (hasta $25,000)
  2. Medio ($25,000 - $50,000)
  3. Alto ($50,000 - $100,000)
  4. Muy Alto (más de $100,000)
Elige una opción (1-4):"""
    
    def get_stage_usage(self) -> str:
        return """
¿Para qué principalmente usarías el vehículo?
  1. Conducir en ciudad (tráfico, estacionamiento limitado)
  2. Uso familiar (viajes, comodidad)
  3. Aventura/Viajes ((caminos, capacidad)
  4. Trabajo/Carga (llevar cosas, herramientas)
  5. Deportivo (rendimiento, emociones)
  6. Ecológico (bajo impacto ambiental)
Elige una opción (1-6):"""
    
    def get_stage_size(self) -> str:
        return """
¿Qué tamaño de vehículo prefieres?
  1. Compacto (fácil de manejar, estacionar)
  2. Mediano (balance entre espacio y manejabilidad)
  3. Grande (mucho espacio, presencia)
Elige una opción (1-3):"""
    
    def get_stage_efficiency(self) -> str:
        return """
¿Qué tan importante es el consumo de combustible para ti?
  1. No es importante (estoy dispuesto a gastar en combustible)
  2. Poco importante (me importa, pero no es prioritario)
  3. Importante (quiero ahorrar en combustible)
  4. Muy importante (es mi prioridad principal)
Elige una opción (1-4):"""
    
    def get_stage_features(self) -> str:
        return """
¿Cuáles características son importantes para ti?
  1. Lujo (confort, acabados premium)
  2. Tecnología (sistemas avanzados, conectividad)
  3. Ambas características
  4. Ninguna en particular
Elige una opción (1-4):"""
    
    def process_budget(self, respuesta: str) -> bool:
        """Procesa la respuesta del presupuesto"""
        opciones = {
            "1": "bajo",
            "2": "medio",
            "3": "alto",
            "4": "muy_alto"
        }
        if respuesta in opciones:
            self.engine.set_preference("presupuesto", opciones[respuesta])
            print(f"✓ Presupuesto establecido: {opciones[respuesta]}")
            return True
        return False
    
    def process_usage(self, respuesta: str) -> bool:
        """Procesa la respuesta del uso"""
        opciones = {
            "1": "ciudad",
            "2": "familia",
            "3": "aventura",
            "4": "trabajo",
            "5": "deportivo",
            "6": "ecologico"
        }
        if respuesta in opciones:
            self.engine.set_preference("tipo_uso", opciones[respuesta])
            print(f"✓ Tipo de uso establecido: {opciones[respuesta]}")
            return True
        return False
    
    def process_size(self, respuesta: str) -> bool:
        """Procesa la respuesta del tamaño"""
        opciones = {
            "1": "compacto",
            "2": "mediano",
            "3": "grande"
        }
        if respuesta in opciones:
            self.engine.set_preference("tamano", opciones[respuesta])
            print(f"✓ Tamaño establecido: {opciones[respuesta]}")
            return True
        return False
    
    def process_efficiency(self, respuesta: str) -> bool:
        """Procesa la respuesta de eficiencia"""
        opciones = {
            "1": None,
            "2": "bajo",
            "3": "bajo",
            "4": "muy_bajo"
        }
        if respuesta in opciones:
            if opciones[respuesta]:
                self.engine.set_preference("consumo_importante", opciones[respuesta])
                print(f"✓ Eficiencia establecida como prioridad")
            else:
                print(f"✓ Eficiencia de combustible no es prioritaria")
            return True
        return False
    
    def process_features(self, respuesta: str) -> bool:
        """Procesa la respuesta de características"""
        opciones = {
            "1": ("lujo", True),
            "2": ("tecnologia", True),
            "3": ("ambas", True),
            "4": ("ninguna", False)
        }
        if respuesta in opciones:
            feature, value = opciones[respuesta]
            if feature == "lujo":
                self.engine.set_preference("lujo", value)
            elif feature == "tecnologia":
                self.engine.set_preference("tecnologia", value)
            elif feature == "ambas":
                self.engine.set_preference("lujo", value)
                self.engine.set_preference("tecnologia", value)
            print(f"✓ Características establecidas")
            return True
        return False
    
    def show_recommendations(self) -> List[Dict]:
        """Muestra las recomendaciones principales"""
        recommendations = self.engine.get_recommendations(top_n=5)
        
        print("\n" + "="*70)
        print("🎯 VEHÍCULOS RECOMENDADOS PARA TI")
        print("="*70 + "\n")
        
        if not recommendations:
            print("No se encontraron recomendaciones con los criterios especificados.")
            return []
        
        for i, rec in enumerate(recommendations, 1):
            print(f"\n{i}. {rec['nombre']} ({rec['categoria'].upper()})")
            print(f"   Compatibilidad: {rec['score']:.1f}%")
            datos = rec['datos']
            print(f"   Precio: ${datos['precio']}")
            print(f"   Potencia: {datos['potencia']}")
            print(f"   Consumo: {datos['consumo']}")
            print(f"   Pasajeros: {datos['pasajeros']}")
            print(f"   Características: {', '.join(datos['caracteristicas'])}")
        
        return recommendations
    
    def show_vehicle_details(self, vehicle_name: str):
        """Muestra los detalles completos de un vehículo"""
        for categoria, vehiculos in VEHICLES_DATABASE.items():
            if vehicle_name in vehiculos:
                datos = vehiculos[vehicle_name]
                print("\n" + "="*70)
                print(f"DETALLES COMPLETOS - {vehicle_name}")
                print("="*70)
                print(f"Categoría: {categoria}")
                print(f"Marca: {datos['marcas']}")
                print(f"Precio: ${datos['precio']}")
                print(f"Potencia: {datos['potencia']}")
                print(f"Combustible: {datos['tipo_combustible']}")
                print(f"Transmisión: {datos['transmision']}")
                print(f"Consumo: {datos['consumo']}")
                print(f"Tamaño: {datos['tamaño']}")
                print(f"Tracción: {datos['traccion']}")
                print(f"Pasajeros: {datos['pasajeros']}")
                print(f"Espacio de maletero: {datos['maletero']}")
                print(f"Características destacadas:")
                for carac in datos['caracteristicas']:
                    print(f"  • {carac.title()}")
                print("="*70)
                return
        
        print(f"\nNo se encontró información del vehículo: {vehicle_name}")
    
    def run(self):
        """Ejecuta el chatbot interactivo"""
        self.clear_screen()
        self.print_header()
        self.print_welcome()
        
        nombre = input("\n👤 Tu nombre: ").strip()
        if nombre.lower() == "salir":
            return
        
        print(f"\n¡Mucho gusto {nombre}! Comencemos el análisis.\n")
        
        # Etapa 1: Presupuesto
        while True:
            print(self.get_stage_budget())
            respuesta = input("\nTu respuesta: ").strip()
            if respuesta.lower() == "salir":
                return
            if self.process_budget(respuesta):
                break
            print("❌ Respuesta inválida. Por favor, elige 1, 2, 3 o 4.\n")
        
        # Etapa 2: Uso
        while True:
            print(self.get_stage_usage())
            respuesta = input("\nTu respuesta: ").strip()
            if respuesta.lower() == "salir":
                return
            if self.process_usage(respuesta):
                break
            print("❌ Respuesta inválida. Por favor, elige 1-6.\n")
        
        # Etapa 3: Tamaño
        while True:
            print(self.get_stage_size())
            respuesta = input("\nTu respuesta: ").strip()
            if respuesta.lower() == "salir":
                return
            if self.process_size(respuesta):
                break
            print("❌ Respuesta inválida. Por favor, elige 1, 2 o 3.\n")
        
        # Etapa 4: Eficiencia
        while True:
            print(self.get_stage_efficiency())
            respuesta = input("\nTu respuesta: ").strip()
            if respuesta.lower() == "salir":
                return
            if self.process_efficiency(respuesta):
                break
            print("❌ Respuesta inválida. Por favor, elige 1, 2, 3 o 4.\n")
        
        # Etapa 5: Características
        while True:
            print(self.get_stage_features())
            respuesta = input("\nTu respuesta: ").strip()
            if respuesta.lower() == "salir":
                return
            if self.process_features(respuesta):
                break
            print("❌ Respuesta inválida. Por favor, elige 1, 2, 3 o 4.\n")
        
        # Mostrar recomendaciones
        recommendations = self.show_recommendations()
        
        # Opción de ver detalles
        if recommendations:
            print("\n¿Deseas ver los detalles completos de alguno de estos vehículos?")
            print("Escribe el número o el nombre del vehículo (o 'no' para salir):")
            respuesta = input("\nTu respuesta: ").strip()
            
            if respuesta.lower() not in ["no", "salir"]:
                try:
                    idx = int(respuesta) - 1
                    if 0 <= idx < len(recommendations):
                        self.show_vehicle_details(recommendations[idx]['nombre'])
                except ValueError:
                    # Buscar por nombre
                    for rec in recommendations:
                        if rec['nombre'].lower() in respuesta.lower():
                            self.show_vehicle_details(rec['nombre'])
                            break
        
        print("\n¡Gracias por usar nuestro servicio de asesoramiento!")
        print("Esperamos haberte ayudado en tu búsqueda del automóvil perfecto. 🚗")


def main():
    """Función principal"""
    chatbot = AutomobileAdvisorChatbot()
    try:
        chatbot.run()
    except KeyboardInterrupt:
        print("\n\n¡Hasta luego!")
        sys.exit(0)


if __name__ == "__main__":
    main()
