class GastoFijo:
    contador_gasto_fijo = 0
    def __init__(self, nombre, monto, fecha_pago, cantidad_pagos):
        GastoFijo.contador_gasto_fijo+=1
        id_gasto_fijo=GastoFijo.contador_gasto_fijo
        self.nombre=nombre
        self.monto=monto
        self.fecha_pago=fecha_pago
        self.cantidad_pagos=cantidad_pagos

