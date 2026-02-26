from app.models.tarjeta_credito import Credito
from app.models.tarjeta_debito import Debito
from logs.logging_base import logger
from datetime import datetime, date

class TarjetasService:
    
    tarjetas_debito=[]
    tarjetas_credito=[]
    
    def crear_tarjeta_credito(self):
        print("Ingresa la siguiente información: ")
        nombre=input('Nombre de la tarjeta: ')
        fecha_corte=pedir_fecha('Introduce la fecha de corte (YYYY-MM-DD): ')
        saldo_total = float(input('Ingresa el monto disponible total de tu credito: '))
        saldo_usado = float(input('Ingresa cuanto debes este mes: '))
        fecha_pago = pedir_fecha('Introduce la fecha de pago (YYYY-MM-DD): ')
        tarjeta_credito=Credito(nombre, saldo_total, saldo_usado, fecha_corte, fecha_pago)
        logger.debug(f'Tarjeta de credito creada:{tarjeta_credito} ')
        TarjetasService.tarjetas_credito.append(tarjeta_credito)
        return 
    def crear_tarjeta_debito(self):
        print("Ingresa la siguiente información: ")
        nombre=input('Nombre de la tarjeta: ')
        saldo_actual = input('Ingresa el saldo actual en tu tarjeta: ')
        tarjeta_debito=Debito(nombre=nombre, saldo_actual=saldo_actual) 
        logger.debug(f'Tarjeta debito {tarjeta_debito}')
        TarjetasService.tarjetas_debito.append(tarjeta_debito)    
        return 
    def mostrar_tarjetas():
        tarjetas=TarjetasService.tarjetas_debito+TarjetasService.tarjetas_credito
        for tarjeta in tarjetas:
            print(tarjeta)
        return tarjetas
            

        
def pedir_fecha(mensaje: str):
        while True:
            texto = input(mensaje).strip()
            try:
                return datetime.strptime(texto, "%Y-%m-%d").date()
            except ValueError:
                print("Fecha inválida. Usa formato YYYY-MM-DD (ej: 2026-02-22).")


        
if __name__ == '__main__':
    pass
    
    