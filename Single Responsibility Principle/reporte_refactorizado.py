from fuente_datos.fuente_datos import FuenteDatos
from procesador_datos.procesador_datos import ProcesadorDatos
from generador_salida.generador_reporte import GeneradorReporte
from entrega_almacenamiento.guardador_reporte import GuardadorReporte


class ReporteApp:
    def __init__(self):
        self.fuente = FuenteDatos()
        self.procesador = ProcesadorDatos()
        self.generador = GeneradorReporte()
        self.guardador = GuardadorReporte()

    def ejecutar(self):
        datos = self.fuente.obtener()
        promedio = self.procesador.calcular_promedio(datos)
        salida = self.generador.generar(promedio, formato="json")
        self.guardador.guardar(salida, "reporte.json")
        print("Reporte generado y guardado.")


if __name__ == "__main__":
    app = ReporteApp()
    app.ejecutar()
