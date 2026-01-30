# Desarrolla un programa que permite introduciir alumnos y sus notas hasta que el usuario decida
# lista de 3 notas
# calcular la nota media, indicar si el alumno ha aprobado o no (media >=5) y mostrar el alumno con la nota media mas alta
class Alumno:
    def __init__(self, nombre, notas):
        self._nombre = nombre
        self._notas = notas

    def calcular_media(self):
        return sum(self._notas) / len(self._notas)

    def ha_aprobado(self):
        return self.calcular_media() >= 5

    def mostrar_datos(self):
        estado = "Aprobado" if self.ha_aprobado() else "No Aprobado"
        return {
            "Nombre": self._nombre,
            "Notas": self._notas,
            "Media": self.calcular_media(),
            "Estado": estado
        }
    
alumnos = []
while True:
    nombre = input("Ingrese el nombre del alumno (salir= terminar): ")
    if nombre.lower() == 'salir':
        break
    notas = []
    for i in range(3):
        nota = float(input(f"Ingrese la nota {i+1} del alumno {nombre}: "))
        notas.append(nota)
    alumno = Alumno(nombre, notas)
    alumnos.append(alumno)
    

promedio_mas_alto = 0
    for alumno in alumnos:
        while calcular_media := alumno.calcular_media():
            if calcular_media > promedio_mas_alto:
                promedio_mas_alto = calcular_media
                alumno_mejor = alumno
    print("Alumno con la nota media más alta:")
    print(alumno_mejor.mostrar_datos())


