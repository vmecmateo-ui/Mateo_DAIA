# servidor_mcp.py — Servidor MCP para Mateo DAIA Car Advisor
# Instalar con: pip install fastmcp
# Ejecutar con: python servidor_mcp.py

from fastmcp import FastMCP
from pathlib import Path
import json

# ─── Inicializar servidor ─────────────────────────────────────────────────────
mcp = FastMCP("mateo-daia-car-advisor")

# ─── Base de datos embebida (espejo de vehicles_db.py) ───────────────────────
VEHICLES_DATABASE = {
    "sedanes": {
        "Toyota Corolla":      {"precio": "20-25k", "consumo": "bajo",     "potencia": "140hp", "pasajeros": 5, "tipo_combustible": "gasolina",      "ciudad": True,  "familia": True},
        "Honda Civic":         {"precio": "22-27k", "consumo": "bajo",     "potencia": "158hp", "pasajeros": 5, "tipo_combustible": "gasolina",      "ciudad": True,  "familia": True},
        "Hyundai Elantra":     {"precio": "18-23k", "consumo": "bajo",     "potencia": "147hp", "pasajeros": 5, "tipo_combustible": "gasolina",      "ciudad": True,  "familia": True},
        "Nissan Altima":       {"precio": "25-32k", "consumo": "bajo",     "potencia": "182hp", "pasajeros": 5, "tipo_combustible": "gasolina",      "ciudad": False, "familia": True},
        "BMW 3 Series":        {"precio": "45-60k", "consumo": "medio",    "potencia": "255hp", "pasajeros": 5, "tipo_combustible": "gasolina/diesel","ciudad": False, "familia": True, "lujo": True},
        "Mercedes-Benz C-Class":{"precio":"50-65k", "consumo": "medio",   "potencia": "255hp", "pasajeros": 5, "tipo_combustible": "gasolina/diesel","ciudad": False, "familia": True, "lujo": True},
    },
    "suv": {
        "Toyota RAV4":    {"precio": "28-35k", "consumo": "medio", "potencia": "203hp", "pasajeros": 5, "tipo_combustible": "gasolina/hibrido", "familia": True, "aventura": True},
        "Honda CR-V":     {"precio": "30-37k", "consumo": "medio", "potencia": "190hp", "pasajeros": 5, "tipo_combustible": "gasolina/hibrido", "ciudad": True, "familia": True, "aventura": True},
        "Hyundai Tucson": {"precio": "25-32k", "consumo": "medio", "potencia": "182hp", "pasajeros": 5, "tipo_combustible": "gasolina",         "ciudad": True, "familia": True, "aventura": True},
        "Jeep Wrangler":  {"precio": "35-50k", "consumo": "alto",  "potencia": "285hp", "pasajeros": 5, "tipo_combustible": "gasolina",         "aventura": True},
        "Ford Escape":    {"precio": "28-35k", "consumo": "medio", "potencia": "250hp", "pasajeros": 5, "tipo_combustible": "gasolina",         "ciudad": True, "familia": True, "aventura": True},
        "BMW X3":         {"precio": "50-70k", "consumo": "medio", "potencia": "255hp", "pasajeros": 5, "tipo_combustible": "gasolina/diesel",  "familia": True, "aventura": True, "lujo": True},
        "Audi Q5":        {"precio": "55-75k", "consumo": "medio", "potencia": "261hp", "pasajeros": 5, "tipo_combustible": "gasolina",         "familia": True, "aventura": True, "lujo": True},
    },
    "camiones": {
        "Ford F-150":           {"precio": "35-55k", "consumo": "alto",      "potencia": "510hp", "pasajeros": 5, "tipo_combustible": "gasolina", "trabajo": True, "aventura": True},
        "Chevrolet Silverado":  {"precio": "32-52k", "consumo": "alto",      "potencia": "420hp", "pasajeros": 5, "tipo_combustible": "gasolina", "trabajo": True, "aventura": True},
        "Toyota Tacoma":        {"precio": "30-45k", "consumo": "medio-alto","potencia": "278hp", "pasajeros": 5, "tipo_combustible": "gasolina", "trabajo": True, "aventura": True},
        "Dodge Ram":            {"precio": "38-58k", "consumo": "alto",      "potencia": "395hp", "pasajeros": 5, "tipo_combustible": "gasolina", "trabajo": True, "aventura": True},
    },
    "hatchback": {
        "Volkswagen Golf": {"precio": "22-28k", "consumo": "bajo", "potencia": "147hp", "pasajeros": 5, "tipo_combustible": "gasolina", "ciudad": True, "familia": True},
        "Mazda 3":         {"precio": "20-25k", "consumo": "bajo", "potencia": "186hp", "pasajeros": 5, "tipo_combustible": "gasolina", "ciudad": True, "familia": True},
        "Ford Focus":      {"precio": "18-24k", "consumo": "bajo", "potencia": "148hp", "pasajeros": 5, "tipo_combustible": "gasolina", "ciudad": True, "familia": True},
        "Hyundai i30":     {"precio": "16-21k", "consumo": "bajo", "potencia": "120hp", "pasajeros": 5, "tipo_combustible": "gasolina", "ciudad": True, "familia": True},
    },
    "deportivos": {
        "Chevrolet Corvette": {"precio": "65-80k",  "consumo": "alto",     "potencia": "495hp", "pasajeros": 2, "tipo_combustible": "gasolina", "deportivo": True, "lujo": True},
        "Dodge Charger":      {"precio": "38-60k",  "consumo": "alto",     "potencia": "370hp", "pasajeros": 5, "tipo_combustible": "gasolina", "deportivo": True},
        "Ford Mustang":       {"precio": "28-50k",  "consumo": "alto",     "potencia": "480hp", "pasajeros": 5, "tipo_combustible": "gasolina", "deportivo": True},
        "BMW M440i":          {"precio": "70-90k",  "consumo": "medio-alto","potencia": "382hp","pasajeros": 5, "tipo_combustible": "gasolina", "deportivo": True, "lujo": True},
        "Porsche 911":        {"precio": "100-150k","consumo": "alto",     "potencia": "370hp", "pasajeros": 4, "tipo_combustible": "gasolina", "deportivo": True, "lujo": True},
    },
    "electricos": {
        "Tesla Model 3":  {"precio": "45-55k", "consumo": "muy_bajo", "potencia": "358hp", "pasajeros": 5, "tipo_combustible": "electrico", "ciudad": True,  "ecologico": True, "tecnologia": True},
        "Tesla Model Y":  {"precio": "55-70k", "consumo": "muy_bajo", "potencia": "384hp", "pasajeros": 5, "tipo_combustible": "electrico", "familia": True, "ecologico": True, "tecnologia": True},
        "Nissan Leaf":    {"precio": "28-35k", "consumo": "muy_bajo", "potencia": "147hp", "pasajeros": 5, "tipo_combustible": "electrico", "ciudad": True,  "ecologico": True},
        "Chevrolet Bolt": {"precio": "26-32k", "consumo": "muy_bajo", "potencia": "200hp", "pasajeros": 5, "tipo_combustible": "electrico", "ciudad": True,  "ecologico": True},
        "Audi e-tron":    {"precio": "70-90k", "consumo": "muy_bajo", "potencia": "355hp", "pasajeros": 5, "tipo_combustible": "electrico", "familia": True, "ecologico": True, "lujo": True},
    },
    "hibridos": {
        "Toyota Prius":          {"precio": "28-35k", "consumo": "muy_bajo", "potencia": "121hp", "pasajeros": 5, "tipo_combustible": "hibrido", "ciudad": True,  "ecologico": True},
        "Honda Accord Hibrido":  {"precio": "32-40k", "consumo": "bajo",     "potencia": "212hp", "pasajeros": 5, "tipo_combustible": "hibrido", "familia": True, "ecologico": True},
        "Lexus RX Hibrido":      {"precio": "50-65k", "consumo": "bajo",     "potencia": "308hp", "pasajeros": 5, "tipo_combustible": "hibrido", "familia": True, "ecologico": True, "lujo": True},
    },
}

BUDGET_RANGES = {
    "bajo":     (0,      25000),
    "medio":    (25000,  50000),
    "alto":     (50000,  100000),
    "muy_alto": (100000, float("inf")),
}

CONSUMO_PRIORIDAD = {
    "muy_bajo": 5, "bajo": 4, "medio": 3, "medio-alto": 2, "alto": 1
}


# ─── Helpers internos ─────────────────────────────────────────────────────────

def _todos_los_vehiculos() -> list[dict]:
    """Aplana el diccionario anidado en una lista de vehículos."""
    resultado = []
    for categoria, vehiculos in VEHICLES_DATABASE.items():
        for nombre, datos in vehiculos.items():
            resultado.append({"nombre": nombre, "categoria": categoria, **datos})
    return resultado


def _precio_a_numero(precio_str: str) -> int:
    """Convierte '28-35k' → 28000 (toma el valor mínimo)."""
    try:
        parte = precio_str.split("-")[0].replace("k", "").strip()
        return int(parte) * 1000
    except Exception:
        return 0


def _calcular_score(vehiculo: dict, presupuesto: str, tipo_uso: str,
                    consumo_importante: bool, lujo: bool, tecnologia: bool) -> float:
    score, max_score = 0, 0

    if presupuesto:
        max_score += 30
        rango = BUDGET_RANGES.get(presupuesto, (0, 0))
        precio = _precio_a_numero(vehiculo.get("precio", "0"))
        if rango[0] <= precio <= rango[1]:
            score += 30
        elif precio > rango[1]:
            score += max(0, 30 - (precio - rango[1]) / 1000)
        else:
            score += max(0, 30 - (rango[0] - precio) / 1000)

    if tipo_uso:
        max_score += 25
        score += 25 if vehiculo.get(tipo_uso, False) else 15

    if consumo_importante:
        max_score += 15
        prio_v = CONSUMO_PRIORIDAD.get(vehiculo.get("consumo", "alto"), 0)
        prio_p = CONSUMO_PRIORIDAD.get("bajo", 4)
        score += 15 if prio_v >= prio_p else max(0, 15 * prio_v / prio_p)

    if lujo:
        max_score += 5
        score += 5 if vehiculo.get("lujo", False) else 0

    if tecnologia:
        max_score += 5
        score += 5 if vehiculo.get("tecnologia", False) else 0

    return round((score / max_score) * 100, 1) if max_score > 0 else 0.0


# ─── HERRAMIENTAS MCP ─────────────────────────────────────────────────────────

@mcp.tool()
def buscar_vehiculo(nombre: str) -> str:
    """
    Busca un vehículo específico por nombre en la base de datos del asesor.
    Retorna precio, potencia, consumo, combustible y número de pasajeros.

    Ejemplo: buscar_vehiculo("Tesla Model 3")
    """
    nombre_lower = nombre.lower().strip()
    for categoria, vehiculos in VEHICLES_DATABASE.items():
        for v_nombre, datos in vehiculos.items():
            if nombre_lower in v_nombre.lower():
                flags = [k for k in ["ciudad", "familia", "aventura", "trabajo",
                                     "deportivo", "ecologico", "lujo", "tecnologia"]
                         if datos.get(k)]
                return (
                    f"🚗 {v_nombre} ({categoria.upper()})\n"
                    f"   Precio:      ${datos['precio']}\n"
                    f"   Potencia:    {datos['potencia']}\n"
                    f"   Consumo:     {datos['consumo']}\n"
                    f"   Combustible: {datos['tipo_combustible']}\n"
                    f"   Pasajeros:   {datos['pasajeros']}\n"
                    f"   Apto para:   {', '.join(flags) if flags else 'uso general'}"
                )
    return f"❌ No se encontró ningún vehículo con el nombre '{nombre}'."


@mcp.tool()
def listar_categorias() -> str:
    """
    Lista todas las categorías de vehículos disponibles con el conteo de modelos por categoría.
    Útil para orientar la búsqueda del usuario.
    """
    lineas = ["📋 Categorías disponibles en Mateo DAIA:\n"]
    for categoria, vehiculos in VEHICLES_DATABASE.items():
        lineas.append(f"  • {categoria.upper():<12} — {len(vehiculos)} modelos")
    lineas.append(f"\n  Total: {sum(len(v) for v in VEHICLES_DATABASE.values())} vehículos")
    return "\n".join(lineas)


@mcp.tool()
def listar_por_categoria(categoria: str) -> str:
    """
    Lista todos los vehículos de una categoría específica.
    Categorías válidas: sedanes, suv, camiones, hatchback, deportivos, electricos, hibridos.

    Ejemplo: listar_por_categoria("electricos")
    """
    cat_lower = categoria.lower().strip()
    if cat_lower not in VEHICLES_DATABASE:
        disponibles = ", ".join(VEHICLES_DATABASE.keys())
        return f"❌ Categoría '{categoria}' no existe.\nDisponibles: {disponibles}"

    vehiculos = VEHICLES_DATABASE[cat_lower]
    lineas = [f"🏷️  {cat_lower.upper()} — {len(vehiculos)} modelos:\n"]
    for nombre, datos in vehiculos.items():
        lineas.append(f"  • {nombre:<28} | ${datos['precio']:<10} | {datos['potencia']}")
    return "\n".join(lineas)


@mcp.tool()
def recomendar_vehiculos(
    presupuesto: str = "",
    tipo_uso: str = "",
    consumo_importante: bool = False,
    lujo: bool = False,
    tecnologia: bool = False,
    top_n: int = 5
) -> str:
    """
    Recomienda los mejores vehículos según las preferencias del usuario.

    Parámetros:
    - presupuesto: "bajo" (<$25k), "medio" ($25-50k), "alto" ($50-100k), "muy_alto" (>$100k)
    - tipo_uso: "ciudad", "familia", "aventura", "trabajo", "deportivo", "ecologico"
    - consumo_importante: True si el usuario quiere ahorrar combustible
    - lujo: True si busca acabados premium
    - tecnologia: True si valora tecnología avanzada
    - top_n: cuántas recomendaciones retornar (default 5)

    Ejemplo: recomendar_vehiculos(presupuesto="medio", tipo_uso="familia", consumo_importante=True)
    """
    if not any([presupuesto, tipo_uso, consumo_importante, lujo, tecnologia]):
        return "⚠️  Proporciona al menos un criterio para generar recomendaciones."

    todos = _todos_los_vehiculos()
    scored = []
    for v in todos:
        score = _calcular_score(v, presupuesto, tipo_uso, consumo_importante, lujo, tecnologia)
        if score > 0:
            scored.append((score, v))

    scored.sort(key=lambda x: x[0], reverse=True)
    top = scored[:top_n]

    if not top:
        return "❌ No se encontraron vehículos con esos criterios."

    lineas = [f"🎯 Top {len(top)} recomendaciones:\n"]
    for i, (score, v) in enumerate(top, 1):
        lineas.append(
            f"  {i}. {v['nombre']:<28} | {score:>5.1f}% compat. | ${v['precio']:<10} | {v['potencia']}"
        )
    return "\n".join(lineas)


@mcp.tool()
def comparar_vehiculos(nombre1: str, nombre2: str) -> str:
    """
    Compara dos vehículos lado a lado mostrando sus especificaciones.

    Ejemplo: comparar_vehiculos("Toyota Corolla", "Honda Civic")
    """
    def _buscar(nombre: str) -> dict | None:
        nombre_lower = nombre.lower()
        for cat, vehiculos in VEHICLES_DATABASE.items():
            for v_nombre, datos in vehiculos.items():
                if nombre_lower in v_nombre.lower():
                    return {"nombre": v_nombre, "categoria": cat, **datos}
        return None

    v1 = _buscar(nombre1)
    v2 = _buscar(nombre2)

    if not v1:
        return f"❌ No encontré '{nombre1}'."
    if not v2:
        return f"❌ No encontré '{nombre2}'."

    campos = ["categoria", "precio", "potencia", "consumo", "tipo_combustible", "pasajeros"]
    lineas = [
        f"⚖️  COMPARACIÓN\n",
        f"  {'Campo':<18} {'':>2} {v1['nombre']:<26} {v2['nombre']:<26}",
        f"  {'-'*80}",
    ]
    for campo in campos:
        val1 = str(v1.get(campo, "—"))
        val2 = str(v2.get(campo, "—"))
        igual = "=" if val1 == val2 else " "
        lineas.append(f"  {campo.capitalize():<18} {igual:>2} {val1:<26} {val2:<26}")
    return "\n".join(lineas)


@mcp.tool()
def filtrar_por_combustible(tipo_combustible: str) -> str:
    """
    Filtra todos los vehículos por tipo de combustible.
    Tipos válidos: gasolina, diesel, electrico, hibrido.

    Ejemplo: filtrar_por_combustible("electrico")
    """
    tipo_lower = tipo_combustible.lower().strip()
    encontrados = []
    for categoria, vehiculos in VEHICLES_DATABASE.items():
        for nombre, datos in vehiculos.items():
            if tipo_lower in datos.get("tipo_combustible", "").lower():
                encontrados.append((categoria, nombre, datos))

    if not encontrados:
        return f"❌ No hay vehículos con combustible '{tipo_combustible}'."

    lineas = [f"⛽ Vehículos con combustible '{tipo_combustible}' ({len(encontrados)} resultados):\n"]
    for cat, nombre, datos in encontrados:
        lineas.append(f"  • [{cat.upper():<12}] {nombre:<28} — ${datos['precio']}")
    return "\n".join(lineas)


@mcp.tool()
def filtrar_electricos_e_hibridos() -> str:
    """
    Lista todos los vehículos eléctricos e híbridos disponibles.
    Útil para usuarios que buscan opciones ecológicas o de bajo consumo.
    """
    lineas = ["🌿 Vehículos eléctricos e híbridos:\n"]
    for cat in ["electricos", "hibridos"]:
        lineas.append(f"  ── {cat.upper()} ──")
        for nombre, datos in VEHICLES_DATABASE[cat].items():
            lineas.append(
                f"  • {nombre:<28} | ${datos['precio']:<10} | {datos['potencia']:<8} | consumo: {datos['consumo']}"
            )
        lineas.append("")
    return "\n".join(lineas)


@mcp.tool()
def buscar_vehiculos_para_familia(presupuesto_max_k: int = 50) -> str:
    """
    Busca vehículos aptos para uso familiar dentro de un presupuesto máximo.

    Parámetro:
    - presupuesto_max_k: presupuesto máximo en miles de dólares (ej: 35 = $35.000)

    Ejemplo: buscar_vehiculos_para_familia(35)
    """
    limite = presupuesto_max_k * 1000
    encontrados = []
    for categoria, vehiculos in VEHICLES_DATABASE.items():
        for nombre, datos in vehiculos.items():
            if datos.get("familia", False):
                precio = _precio_a_numero(datos.get("precio", "0"))
                if precio <= limite:
                    encontrados.append((precio, categoria, nombre, datos))

    encontrados.sort(key=lambda x: x[0])

    if not encontrados:
        return f"❌ No hay vehículos familiares con presupuesto ≤ ${presupuesto_max_k}k."

    lineas = [f"👨‍👩‍👧 Vehículos familiares hasta ${presupuesto_max_k}k ({len(encontrados)} opciones):\n"]
    for _, cat, nombre, datos in encontrados:
        lineas.append(f"  • [{cat.upper():<12}] {nombre:<28} — ${datos['precio']}")
    return "\n".join(lineas)


@mcp.tool()
def estadisticas_base_datos() -> str:
    """
    Retorna estadísticas generales de la base de datos de vehículos del asesor:
    total de modelos, distribución por categoría y rango de precios.
    """
    todos = _todos_los_vehiculos()
    total = len(todos)

    por_cat = {}
    precios = []
    for v in todos:
        cat = v["categoria"]
        por_cat[cat] = por_cat.get(cat, 0) + 1
        precio = _precio_a_numero(v.get("precio", "0"))
        if precio > 0:
            precios.append(precio)

    precio_min = min(precios) // 1000 if precios else 0
    precio_max = max(precios) // 1000 if precios else 0

    lineas = [
        f"📊 Estadísticas — Mateo DAIA Car Advisor\n",
        f"  Total de vehículos: {total}",
        f"  Rango de precios:   ${precio_min}k – ${precio_max}k\n",
        f"  Por categoría:",
    ]
    for cat, count in sorted(por_cat.items(), key=lambda x: -x[1]):
        barra = "█" * count
        lineas.append(f"    {cat:<14} {barra:<10} {count} modelos")
    return "\n".join(lineas)


@mcp.tool()
def endpoint_salud() -> str:
    """
    Verifica el estado del servidor MCP de Mateo DAIA.
    Retorna versión, número de herramientas disponibles y total de vehículos.
    """
    total = sum(len(v) for v in VEHICLES_DATABASE.values())
    return (
        "✅ Servidor MCP — Mateo DAIA Car Advisor\n"
        f"   Versión:              2.0 (Clean Architecture)\n"
        f"   Total de vehículos:   {total}\n"
        f"   Categorías:           {len(VEHICLES_DATABASE)}\n"
        f"   Herramientas MCP:     10\n"
        f"   Estado:               OK"
    )


# ─── Punto de entrada ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    mcp.run()