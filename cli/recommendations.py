# Motor de recomendaciones basado en necesidades del cliente
from vehicles_db import VEHICLES_DATABASE, BUDGET_RANGES, CONSUMO_PRIORIDAD

class RecommendationEngine:
    def __init__(self):
        self.preferences = {
            "presupuesto": None,
            "tipo_uso": None,  # ciudad, familia, aventura, trabajo, deportivo, ecologico
            "consumo_importante": None,
            "tamano": None,  # compacto, mediano, grande
            "traccion": None,  # delantera, trasera, total
            "pasajeros": None,
            "maletero_capacidad": None,  # pequeño, mediano, grande, muy_grande
            "combustible": None,  # gasolina, diesel, electrico, hibrido
            "lujo": False,
            "tecnologia": False,
        }

    def calculate_match_score(self, vehicle_data):
        """
        Calcula un puntaje de compatibilidad (0-100) basado en las preferencias del cliente
        """
        score = 0
        max_score = 0

        # Presupuesto (peso: 30%)
        if self.preferences["presupuesto"]:
            max_score += 30
            precio_min, precio_max = BUDGET_RANGES[self.preferences["presupuesto"]]
            try:
                # Extraer el primer valor numérico del string de precio
                precio_vehicle = int(vehicle_data["precio"].split("-")[0].replace("k", "").strip())
                if precio_min <= precio_vehicle <= precio_max:
                    score += 30
                else:
                    # Dar puntos parciales si está cerca
                    if precio_vehicle > precio_max:
                        score += max(0, 30 - ((precio_vehicle - precio_max) / 1000))
                    else:
                        score += max(0, 30 - ((precio_min - precio_vehicle) / 1000))
            except:
                pass

        # Tipo de uso (peso: 25%)
        if self.preferences["tipo_uso"]:
            max_score += 25
            if self.preferences["tipo_uso"] in vehicle_data:
                score += 25
            else:
                # Dar puntos parciales según afinidad
                if self.preferences["tipo_uso"] == "ciudad" and vehicle_data["ciudad"]:
                    score += 15
                elif self.preferences["tipo_uso"] == "familia" and vehicle_data.get("familia", False):
                    score += 15
                elif self.preferences["tipo_uso"] == "aventura" and vehicle_data.get("aventura", False):
                    score += 15
                elif self.preferences["tipo_uso"] == "trabajo" and vehicle_data.get("trabajo", False):
                    score += 15
                elif self.preferences["tipo_uso"] == "deportivo" and vehicle_data.get("deportivo", False):
                    score += 15
                elif self.preferences["tipo_uso"] == "ecologico" and vehicle_data.get("ecologico", False):
                    score += 15

        # Consumo de combustible (peso: 15%)
        if self.preferences["consumo_importante"]:
            max_score += 15
            consumo_prefijo = CONSUMO_PRIORIDAD.get(vehicle_data["consumo"], 0)
            consumo_pref = CONSUMO_PRIORIDAD.get(self.preferences["consumo_importante"], 0)
            if consumo_prefijo >= consumo_pref:
                score += 15
            else:
                score += max(0, 15 * (consumo_prefijo / consumo_pref))

        # Tracción (peso: 10%)
        if self.preferences["traccion"]:
            max_score += 10
            if self.preferences["traccion"] in vehicle_data["traccion"]:
                score += 10

        # Capacidad de pasajeros (peso: 5%)
        if self.preferences["pasajeros"]:
            max_score += 5
            if vehicle_data["pasajeros"] >= self.preferences["pasajeros"]:
                score += 5

        # Combustible preferido (peso: 5%)
        if self.preferences["combustible"]:
            max_score += 5
            if self.preferences["combustible"] in vehicle_data["tipo_combustible"].lower():
                score += 5

        # Lujo (peso: 5%)
        if self.preferences["lujo"]:
            max_score += 5
            if vehicle_data.get("lujo", False):
                score += 5

        # Tecnologia (peso: 5%)
        if self.preferences["tecnologia"]:
            max_score += 5
            if vehicle_data.get("tecnologia", False):
                score += 5

        # Calcular porcentaje
        if max_score > 0:
            return (score / max_score) * 100
        return 0

    def get_recommendations(self, top_n=5):
        """
        Retorna las mejores recomendaciones ordenadas por puntaje
        """
        recommendations = []

        for categoria, vehiculos in VEHICLES_DATABASE.items():
            for nombre, datos in vehiculos.items():
                score = self.calculate_match_score(datos)
                if score > 0:  # Solo incluir si hay algún match
                    recommendations.append({
                        "nombre": nombre,
                        "categoria": categoria,
                        "score": score,
                        "datos": datos
                    })

        # Ordenar por puntaje descendente
        recommendations.sort(key=lambda x: x["score"], reverse=True)

        return recommendations[:top_n]

    def set_preference(self, key, value):
        """Establece una preferencia del cliente"""
        if key in self.preferences:
            self.preferences[key] = value

    def get_all_suggestions(self):
        """Retorna todos los vehículos recomendados con sus puntajes"""
        recommendations = self.get_recommendations(top_n=len(VEHICLES_DATABASE) * 10)
        return recommendations
