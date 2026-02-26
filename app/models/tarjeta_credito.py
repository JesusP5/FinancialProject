class Credito:
    contador_tarjetas_credito=0
    def __init__(self, nombre, saldo_total, saldo_usado, fecha_corte, fecha_pago):
        Credito.contador_tarjetas_credito+=1
        self.id=Credito.contador_tarjetas_credito
        self.nombre=nombre
        self.fecha_corte=fecha_corte
        self.saldo_total=saldo_total
        self.saldo_disponible=saldo_total-saldo_usado
        self.saldo_usado=saldo_usado
        self.saldo_a_pagar=saldo_usado #Iniciado con el saldo usado se puede modificar
        self.fecha_pago=fecha_pago
    def __str__(self):
        return f'''ID: {self.id}, Nombre: {self.nombre}, Fecha corte: {self.fecha_corte},
    Saldo Disponible: {self.saldo_disponible}, Saldo usado: {self.saldo_usado},
    Saldo a pagar: {self.saldo_a_pagar},Saldo total: {self.saldo_total} Fecha Pago: {self.fecha_pago}'''