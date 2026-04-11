"""
Prefect Flow para monitorear y desplegar Mateo DAIA en Vercel
"""

from prefect import flow, task, get_run_logger
from datetime import datetime
import os
from typing import Optional

# Variables de entorno
VERCEL_TOKEN = os.getenv("VERCEL_TOKEN", "")
VERCEL_PROJECT_ID = os.getenv("VERCEL_PROJECT_ID", "")
VERCEL_ORG_ID = os.getenv("VERCEL_ORG_ID", "")
GITHUB_REPO = "vmecmateo-ui/Mateo_DAIA"
VERCEL_URL = "https://mateo-daia-car-advisor.vercel.app"


@task(name="check-vercel-health")
def check_vercel_health() -> bool:
    """Verifica que Vercel esté respondiendo correctamente"""
    logger = get_run_logger()
    try:
        import requests
        response = requests.get(f"{VERCEL_URL}/health", timeout=10)
        if response.status_code == 200:
            logger.info(f"✅ Vercel respondiendo: {response.json()}")
            return True
        else:
            logger.error(f"❌ Vercel retornó status {response.status_code}")
            return False
    except Exception as e:
        logger.error(f"❌ Error al verificar Vercel: {e}")
        return False


@task(name="test-chat-api")
def test_chat_api() -> bool:
    """Prueba el endpoint /api/chat"""
    logger = get_run_logger()
    try:
        import requests
        response = requests.post(
            f"{VERCEL_URL}/api/chat",
            json={"message": "Hola", "session_id": "test_prefect"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            logger.info(f"✅ Chat API respondiendo: {data.get('response', 'Sin respuesta')[:50]}...")
            return True
        else:
            logger.error(f"❌ Chat API retornó status {response.status_code}")
            return False
    except Exception as e:
        logger.error(f"❌ Error al probar Chat API: {e}")
        return False


@task(name="test-vehicles-api")
def test_vehicles_api() -> bool:
    """Prueba el endpoint /api/vehicles"""
    logger = get_run_logger()
    try:
        import requests
        response = requests.get(
            f"{VERCEL_URL}/api/vehicles",
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            total_vehicles = data.get("total", 0)
            logger.info(f"✅ Vehicles API respondiendo: {total_vehicles} vehículos disponibles")
            return True
        else:
            logger.error(f"❌ Vehicles API retornó status {response.status_code}")
            return False
    except Exception as e:
        logger.error(f"❌ Error al probar Vehicles API: {e}")
        return False


@task(name="log-status")
def log_status(health: bool, chat: bool, vehicles: bool) -> None:
    """Registra el estado general de la aplicación"""
    logger = get_run_logger()
    
    status = {
        "health": "✅" if health else "❌",
        "chat_api": "✅" if chat else "❌",
        "vehicles_api": "✅" if vehicles else "❌",
        "timestamp": datetime.now().isoformat(),
        "url": VERCEL_URL
    }
    
    logger.info("=" * 60)
    logger.info("ESTADO DE MATEO DAIA")
    logger.info("=" * 60)
    logger.info(f"Health Check: {status['health']}")
    logger.info(f"Chat API: {status['chat_api']}")
    logger.info(f"Vehicles API: {status['vehicles_api']}")
    logger.info(f"URL: {status['url']}")
    logger.info(f"Timestamp: {status['timestamp']}")
    logger.info("=" * 60)


@flow(name="mateo-daia-vercel-monitor", description="Monitorea la app en Vercel")
def monitor_vercel_deployment() -> None:
    """
    Flujo principal que monitorea la aplicación en Vercel
    - Verifica health del servidor
    - Prueba endpoints principales
    - Registra el estado
    """
    logger = get_run_logger()
    logger.info(f"🚀 Iniciando monitoreo de Mateo DAIA en Vercel...")
    logger.info(f"📍 URL: {VERCEL_URL}")
    logger.info(f"📦 Repositorio: {GITHUB_REPO}")
    
    # Ejecutar pruebas
    health_ok = check_vercel_health()
    chat_ok = test_chat_api()
    vehicles_ok = test_vehicles_api()
    
    # Registrar estado
    log_status(health_ok, chat_ok, vehicles_ok)
    
    # Determinar resultado general
    all_ok = health_ok and chat_ok and vehicles_ok
    if all_ok:
        logger.info("✅ TODAS LAS PRUEBAS PASARON")
    else:
        logger.warning("⚠️ ALGUNAS PRUEBAS FALLARON")


if __name__ == "__main__":
    # Ejecutar flujo localmente para pruebas
    monitor_vercel_deployment()
    
    # Para ejecutar continuamente en Prefect Cloud:
    # monitor_vercel_deployment.serve(cron="*/5 * * * *")  # Cada 5 minutos
