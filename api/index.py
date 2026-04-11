import os
import sys
from pathlib import Path

# Agregar el directorio raíz al PATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from flask import Flask
from api import app as main_app

# Exportar para Vercel
app = main_app

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
