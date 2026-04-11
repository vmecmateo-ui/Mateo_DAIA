"""
Fixtures compartidos para los tests de Mateo DAIA
"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.fixture
def sample_preferences():
    from src.domain.models import Preference
    return Preference(presupuesto="medio", tipo_uso="familia")


@pytest.fixture
def vehicle_repo():
    from src.infrastructure.repositories import VehicleRepository
    from vehicles_db import VEHICLES_DATABASE
    return VehicleRepository(VEHICLES_DATABASE)
