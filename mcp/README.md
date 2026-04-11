# MCP — Model Context Protocol

Servidor MCP para integrar Mateo DAIA con Claude Desktop, VS Code y Cursor.

## Instalar y ejecutar

```bash
pip install fastmcp
python mcp/servidormcp.py
```

## Conectar a Claude Desktop

Edita `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "mateo-daia": {
      "command": "python",
      "args": ["/ruta/absoluta/al/proyecto/mcp/servidormcp.py"]
    }
  }
}
```

## Herramientas disponibles

- `buscar_vehiculo(nombre)` — specs de un modelo
- `listar_categorias()` — categorías disponibles
- `listar_por_categoria(cat)` — modelos por categoría
- `recomendar_vehiculos(...)` — motor de recomendación
- `comparar_vehiculos(a, b)` — comparación lado a lado
- `filtrar_por_combustible(tipo)` — filtro por combustible
- `filtrar_electricos_e_hibridos()` — opciones ecológicas
- `buscar_vehiculos_para_familia(n)` — familiares por presupuesto
- `estadisticas_base_datos()` — estadísticas del catálogo
- `endpoint_salud()` — health check del servidor
