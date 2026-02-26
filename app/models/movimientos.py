class Movimientos:
    contador_movimientos = 0
    def __init__(self, id_tarjeta, tipo: str, monto, fecha):
        contador_movimientos+=1
        id_movimiento=Movimientos.contador_movimientos
        self.id_tarjeta=id_tarjeta
        self.tipo=tipo
        self.monto=monto
        self.fecha=fecha
    
        
