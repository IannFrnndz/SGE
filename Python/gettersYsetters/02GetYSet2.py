class Persona:
    def __init__(self, nombre=""):
        self.nombre = nombre

    def mostrar_nombre(self):
        print(f"Nombre: {self.nombre}")


class Estudiante(Persona):
    def __init__(self, nombre=""):
        super().__init__(nombre)


class Empleado:
    def __init__(self, nombre="", salario=0.0):
        self.__nombre = nombre
        self.__salario = salario

    # Getter y Setter nombre
    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    # Getter y Setter salario
    def get_salario(self):
        return self.__salario

    def set_salario(self, salario):
        self.__salario = salario

    def mostrar(self):
        print(f"Nombre: {self.__nombre}")
        print(f"Salario: {self.__salario}")

    def aumentoSalario(self):
        if self.__salario < 3000:
            self.__salario *= 1.10
        else:
            self.__salario *= 1.05


class Profesor(Persona):
    def __init__(self, nombre="", materia=""):
        super().__init__(nombre)
        self.materia = materia

    def mostrar_datos(self):
        self.mostrar_nombre()   # método heredado
        print(f"Materia: {self.materia}")


nombre = input("Ingrese el nombre del profesor: ")
materia = input("Ingrese la materia que imparte: ")

profesor = Profesor(nombre, materia)
print("\nDatos del profesor:")
profesor.mostrar_datos()
