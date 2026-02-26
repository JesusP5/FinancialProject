from app import create_app
from app.services.financial_system import SistemaFinanciero
from app.services.movimientos_service import ServicioMovimientos
from app.services.tarjetas_service import TarjetasService


app = create_app()

if __name__ == "__main__":
    tarjeta1=TarjetasService()
    tarjeta1.crear_tarjeta_credito()
    TarjetasService.mostrar_tarjetas()
    ServicioMovimientos.crear_ingreso()
