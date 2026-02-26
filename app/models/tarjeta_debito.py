class Debito:
    contador_tarjetas_debito=0
    def __init__(self, nombre, saldo_actual):
        Debito.contador_tarjetas_debito+=1
        self.id=Debito.contador_tarjetas_debito
        self.nombre=nombre
        self.saldo_actual=saldo_actual
        
    def __str__(self):
        return f''' ID: {self.id}, Nombre: {self.nombre}, Saldo Actual: {self.saldo_actual}'''