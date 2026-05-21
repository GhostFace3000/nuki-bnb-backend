import datetime
from config import NUKI_SIMULATION

class NukiClient:

    def open_door(self):
        """
        Simula o apre davvero la porta.
        """

        # =========================
        # MODALITÀ SIMULAZIONE
        # =========================
        if NUKI_SIMULATION:
            return {
                "status": "SIMULATED_OPEN",
                "message": "Portone aperto (simulazione)",
                "timestamp": str(datetime.datetime.now())
            }

        # =========================
        # FUTURO: CHIAMATA VERA NUKI
        # =========================
        # Qui inseriremo API reale Nuki
        # per ora placeholder

        return {
            "status": "NOT_IMPLEMENTED",
            "message": "Nuki reale non ancora configurato"
        }