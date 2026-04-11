# Asesor de Compra de Automóviles - Chatbot Inteligente

Un chatbot conversacional completo para asesoramiento experto en la compra de automóviles. Diseñado para ayudarte a encontrar el vehículo perfecto basándose en tus necesidades, presupuesto y preferencias personales.

## 🌟 Características Principales

### 1. **Base de Datos Extensa**
- **45+ vehículos** de diferentes marcas y modelos
- **6 categorías principales**: Sedanes, SUVs, Camiones, Hatchbacks, Deportivos, Eléctricos e Híbridos
- **Marcas incluidas**: Toyota, Honda, BMW, Mercedes-Benz, Tesla, Nissan, Ford, Chevrolet, Dodge, Audi, Lexus, Porsche, Volkswagen, Mazda, Hyundai, y más

### 2. **Motor de Recomendaciones Inteligente**
- Análisis multi-criterio basado en:
  - Presupuesto
  - Tipo de uso (ciudad, familia, aventura, trabajo, deportivo, ecológico)
  - Consumo de combustible
  - Tamaño del vehículo
  - Tipo de tracción
  - Capacidad de pasajeros
  - Características de lujo y tecnología
  - Tipo de combustible (gasolina, diesel, eléctrico, híbrido)

### 3. **Interfaz Conversacional**
- Preguntas claras y bien estructuradas
- Múltiples opciones para cada criterio
- Validación de entrada
- Recomendaciones personalizadas con puntajes de compatibilidad
- Detalles completos de cada vehículo

### 4. **Algoritmo de Puntuación Ponderada**
- Cada criterio tiene un peso específico:
  - Presupuesto: 30%
  - Tipo de uso: 25%
  - Consumo de combustible: 15%
  - Tracción: 10%
  - Capacidad de pasajeros: 5%
  - Combustible preferido: 5%
  - Lujo: 5%
  - Tecnología: 5%

## 🚗 Vehículos Disponibles

### Sedanes
- Toyota Corolla, Honda Civic, Hyundai Elantra
- Nissan Altima, BMW 3 Series, Mercedes-Benz C-Class

### SUVs
- Toyota RAV4, Honda CR-V, Hyundai Tucson
- Jeep Wrangler, Ford Escape, BMW X3, Audi Q5

### Camiones
- Ford F-150, Chevrolet Silverado
- Toyota Tacoma, Dodge Ram

### Hatchbacks
- Volkswagen Golf, Mazda 3
- Ford Focus, Hyundai i30

### Deportivos
- Chevrolet Corvette, Dodge Charger
- Ford Mustang, BMW M440i, Porsche 911

### Eléctricos
- Tesla Model 3, Tesla Model Y
- Nissan Leaf, Chevrolet Bolt, Audi e-tron

### Híbridos
- Toyota Prius, Honda Accord Híbrido
- Lexus RX Híbrido

## 🚀 Instalación

### Requisitos
- Python 3.7 o superior
- No requiere dependencias externas (solo librerías estándar)

### Cómo instalar Python 3 (Linux)
1. En Ubuntu / Debian:
```bash
sudo apt update
sudo apt install -y python3 python3-pip
```
2. En Fedora:
```bash
sudo dnf install -y python3 python3-pip
```
3. En CentOS/RHEL:
```bash
sudo yum install -y python3 python3-pip
```
4. En Arch Linux:
```bash
sudo pacman -Syu python python-pip
```

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
```bash
cd Mateo_DAIA
```

2. **Asegúrate de tener Python 3 instalado**
```bash
python3 --version
```

## 📖 Uso

### Ejecutar el Chatbot

```bash
python3 chatbot.py
```

### Flujo de Interacción

1. **Bienvenida**: El chatbot se presenta y explica su propósito
2. **Ingreso de Nombre**: Proporciona tu nombre para una experiencia personalizada
3. **Cuestionario de Preferencias**:
   - Presupuesto disponible
   - Uso principal del vehículo
   - Tamaño preferido
   - Importancia del consumo de combustible
   - Características deseadas (lujo, tecnología)
4. **Recomendaciones**: El chatbot muestra los 5 vehículos más adecuados con puntajes de compatibilidad
5. **Detalles Amplios**: Opción de ver información completa de cualquier vehículo recomendado

### Ejemplo de Sesión

```
============================================================================
               🚗 ASESOR DE COMPRA DE AUTOMÓVILES 🚗
============================================================================

¡Hola! Bienvenido al Asesor Inteligente de Compra de Automóviles.

👤 Tu nombre: Juan

¿Cuál es tu rango de presupuesto?
  1. Bajo (hasta $25,000)
  2. Medio ($25,000 - $50,000)
  3. Alto ($50,000 - $100,000)
  4. Muy Alto (más de $100,000)
Elige una opción (1-4): 2

✓ Presupuesto establecido: medio

¿Para qué principalmente usarías el vehículo?
  1. Conducir en ciudad
  2. Uso familiar
  3. Aventura/Viajes
  4. Trabajo/Carga
  5. Deportivo
  6. Ecológico
Elige una opción (1-6): 2

✓ Tipo de uso establecido: familia

[... continúa con más preguntas ...]

======================================================================
🎯 VEHÍCULOS RECOMENDADOS PARA TI
======================================================================

1. Honda CR-V (SUV)
   Compatibilidad: 92.3%
   Precio: $30-37k
   Potencia: 190hp
   Consumo: medio
   Pasajeros: 5
   Características: espacioso, confiable, buena maniobrabilidad

2. Toyota RAV4 (SUV)
   Compatibilidad: 91.8%
   Precio: $28-35k
   ...
```

## 🔧 Estructura del Proyecto

```
Mateo_DAIA/
│
├── chatbot.py              # Archivo principal - Interfaz del chatbot
├── vehicles_db.py          # Base de datos de vehículos
├── recommendations.py      # Motor de recomendaciones
├── requirements.txt        # Dependencias (vacío - solo Python estándar)
└── README.md              # Este archivo
```

### Descripción de Archivos

#### `chatbot.py`
- Clase principal: `AutomobileAdvisorChatbot`
- Maneja la interfaz conversacional
- Coordina el flujo de preguntas
- Procesa respuestas del usuario
- Muestra recomendaciones

#### `vehicles_db.py`
- Base de datos completa de vehículos
- Información detallada de cada modelo:
  - Precio, potencia, consumo
  - Tipo de tracción, combustible, transmisión
  - Capacidades y características
  - Flags de categorización (ciudad, familia, aventura, etc.)
- Diccionarios de rangos de presupuesto
- Ponderación de consumo

#### `recommendations.py`
- Clase: `RecommendationEngine`
- Métodos principales:
  - `calculate_match_score()`: Calcula compatibilidad con algoritmo ponderado
  - `get_recommendations()`: Retorna top N vehículos
  - `set_preference()`: Establece preferencias del cliente
  - `get_all_suggestions()`: Obtiene todos los vehículos ordenados

## 💡 Algoritmo de Recomendación

### Puntuación Ponderada Inteligente

Cada vehículo recibe un puntaje (0-100) basado en:

1. **Presupuesto (30%)**
   - Coincidencia exacta = 30 puntos
   - Coincidencia parcial = puntos proporcionales
   - Ajuste por proximidad a rango

2. **Tipo de Uso (25%)**
   - Coincidencia directa = 25 puntos
   - Coincidencia parcial según afinidad = 15 puntos

3. **Consumo de Combustible (15%)**
   - Mayor o igual a preferencia = 15 puntos
   - Comparación proporcional si es menor

4. **Criterios Adicionales**
   - Cada uno tiene peso específico
   - Se incluyen si el usuario los especifica
   - Puntuación proporcional a importancia

### Ejemplo de Cálculo

Para un cliente que busca:
- Presupuesto: Medio ($25-50k) ✓
- Uso: Familia ✓
- Consumo: Bajo ✓
- Tamaño: Mediano ✓
- Tracción: Total ✓

Un Honda CR-V podría obtener:
- Presupuesto: 28/30 puntos (está en rango)
- Uso: 25/25 puntos (perfectamente familiar)
- Consumo: 12/15 puntos (medio, aceptable)
- Tracción: 10/10 puntos (tiene total)
- **Total: 92.3%**

## 🎯 Casos de Uso

### 1. Cliente de Ciudad
- Presupuesto: Bajo
- Uso: Ciudad
- El chatbot recomendará: Toyota Corolla, Hyundai i30, Ford Focus

### 2. Familia que Viaja
- Presupuesto: Medio-Alto
- Uso: Familia
- El chatbot recomendará: Honda CR-V, Toyota RAV4, Nissan Altima

### 3. Entusiasta Ambiental
- Presupuesto: Alto
- Uso: Ecológico
- El chatbot recomendará: Tesla Model 3, Nissan Leaf, Toyota Prius

### 4. Profesional de Lujo
- Presupuesto: Muy Alto
- Características: Lujo y Tecnología
- El chatbot recomendará: BMW 3 Series, Mercedes-Benz C-Class, Audi Q5

### 5. Trabajador Independiente
- Presupuesto: Medio
- Uso: Trabajo/Carga
- El chatbot recomendará: Ford F-150, Toyota Tacoma, Dodge Ram

## 🛠️ Personalización

### Agregar Nuevos Vehículos

Edita `vehicles_db.py` y agrega un nuevo vehículo a la categoría correspondiente:

```python
"VEHICLES_DATABASE": {
    "sedanes": {
        "Nuevo Modelo": {
            "precio": "XX-XXk",
            "consumo": "low/medium/high",
            "tamaño": "compacto/mediano/grande",
            "pasajeros": 5,
            "maletero": "pequeño/mediano/grande/muy_grande",
            "traccion": "delantera/trasera/total",
            "potencia": "XXhp",
            "tipo_combustible": "gasolina/diesel/electrico/hibrido",
            "transmision": "manual/automatica",
            "marcas": "Marca",
            "caracteristicas": ["caracteristica1", "caracteristica2"],
            "ciudad": True/False,
            "familia": True/False,
            "aventura": True/False,
            "trabajo": True/False,
            "deportivo": True/False,
            "ecologico": True/False,
            "lujo": True/False,
            "tecnologia": True/False
        }
    }
}
```

### Ajustar Pesos de Criterios

En `recommendations.py`, modifica los porcentajes en el método `calculate_match_score()`:

```python
# Presupuesto (cambiar de 30% a otro valor)
if self.preferences["presupuesto"]:
    max_score += 30  # Cambiar este valor
```

## 🧪 Pruebas Sugeridas

1. **Test de Presupuestos**
   - Probar el chatbot con cada rango de presupuesto
   - Verificar que recomienda vehículos apropiados

2. **Test de Tipos de Uso**
   - Probar con cada tipo de uso disponible
   - Validar recomendaciones específicas

3. **Test de Combinaciones**
   - Combinar múltiples criterios
   - Verificar que el algoritmo maneja todos correctamente

4. **Test de Validación**
   - Ingresar respuestas inválidas
   - Verificar que el chatbot solicita reintentos

## 📊 Estadísticas

- **Total de Vehículos**: 45+
- **Categorías**: 7
- **Marcas Principales**: 15+
- **Rango de Precios**: $16k - $150k
- **Tipos de Combustible**: 4 (gasolina, diesel, eléctrico, híbrido)
- **Criterios de Evaluación**: 8

## 🚀 Mejoras Futuras

Posibles enhancements:

1. **Integración Web**
   - Interface con Flask/Django
   - API REST para consultas
   - Base de datos persistente (PostgreSQL, MongoDB)

2. **Inteligencia Artificial**
   - Machine Learning para mejorar recomendaciones
   - NLP para procesamiento de lenguaje natural
   - Historial de preferencias del usuario

3. **Datos en Tiempo Real**
   - Precios actualizados
   - Disponibilidad de modelos
   - Ofertas especiales de dealers

4. **Características Adicionales**
   - Comparacion lado a lado de vehículos
   - Simulador de financiamiento
   - Análisis de consumo a largo plazo
   - Valoración de vehículos usados

5. **Análisis Avanzado**
   - Gráficos comparativos
   - Exportar reportes en PDF
   - Integración con sistemas de inventario

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👥 Contribuciones

Las contribuciones son bienvenidas. Para colaborar:

1. Fork el proyecto
2. Crea una rama con tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 💬 Soporte

Si encuentras problemas o tienes preguntas:

1. Revisa la documentación
2. Revisa los ejemplos de sesión
3. Prueba con diferentes combinaciones de preferencias

## 🎓 Aprendizajes

Este proyecto demuestra:

- Programación orientada a objetos en Python
- Algoritmos de recomendación ponderados
- Validación de entrada y manejo de excepciones
- Diseño de interfaces conversacionales
- Estructuras de datos complejas
- Lógica de toma de decisiones

---

**Creado con ❤️ para ayudarte a encontrar tu automóvil perfecto**

¡Que disfrutes tu experiencia de compra! 🚗