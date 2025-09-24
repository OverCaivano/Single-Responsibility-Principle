import json

class Reporte:
    def ejecutar(self):
        datos = self.obtener_datos()
        promedio = self.calcular_promedio(datos)
        salida = self.generar_salida(promedio, formato="json")
        self.guardar(salida, "reporte.json")
        print("Reporte generado y guardado.")

    def obtener_datos(self):
        # Simula obtener datos de una lista fija
        return [10, 20, 30, 40, 50]

    def calcular_promedio(self, datos):
        return sum(datos) / len(datos)

    def generar_salida(self, resultado, formato="texto"):
        if formato == "texto":
            return f"El promedio es: {resultado}"
        elif formato == "json":
            return json.dumps({"promedio": resultado})
        else:
            return "Formato no soportado."

    def guardar(self, contenido, archivo="reporte.txt"):
        with open(archivo, "w") as f:
            f.write(contenido)

if __name__ == "__main__":
    reporte = Reporte()
    reporte.ejecutar()
