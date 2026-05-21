import os

# =========================
# CONFIG GENERALE
# =========================

APP_ENV = os.getenv("APP_ENV", "dev")

# =========================
# NUKI CONFIG (FUTURO)
# =========================

NUKI_SIMULATION = os.getenv("NUKI_SIMULATION", "true") == "true"

NUKI_API_TOKEN = os.getenv("NUKI_API_TOKEN", "")
NUKI_SMARTLOCK_ID = os.getenv("NUKI_SMARTLOCK_ID", "")