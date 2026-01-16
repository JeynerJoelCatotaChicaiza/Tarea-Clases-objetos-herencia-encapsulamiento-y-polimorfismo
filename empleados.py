# Clase base
class Empleado:
    def __init__(self, nombre, salario):
        # Atributo público
        self.nombre = nombre
        # Atributo privado (encapsulación)
        self.__salario = salario

    # Método getter
    def get_salario(self):
        return self.__salario

    # Método setter
    def set_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.__salario = nuevo_salario
        else:
            print("El salario debe ser mayor que cero.")

    # Método que será sobrescrito (polimorfismo)
    def calcular_bono(self):
        return self.__salario * 0.10


# Clase derivada (herencia)
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario, horas_extra):
        super().__init__(nombre, salario)
        self.horas_extra = horas_extra

    # Polimorfismo: sobrescritura del método
    def calcular_bono(self):
        return super().get_salario() * 0.15 + self.horas_extra * 5


# clase derivada
class EmpleadoMedioTiempo(Empleado):
    def __init__(self, nombre, salario, horas_trabajadas):
        super().__init__(nombre, salario)
        self.horas_trabajadas = horas_trabajadas

    # Polimorfismo: mismo método, diferente comportamiento
    def calcular_bono(self):
        return super().get_salario() * 0.05


# Programa principal
if __name__ == "__main__":
    # Creación de objetos
    emp1 = Empleado("Ana", 1000)
    emp2 = EmpleadoTiempoCompleto("Carlos", 2000, 10)
    emp3 = EmpleadoMedioTiempo("Lucía", 800, 20)

    # Demostración de encapsulación
    print(f"Salario de Ana: {emp1.get_salario()}")
    emp1.set_salario(1200)
    print(f"Nuevo salario de Ana: {emp1.get_salario()}")

    # Demostración de polimorfismo
    empleados = [emp1, emp2, emp3]
    for emp in empleados:
        print(f"Bono de {emp.nombre}: {emp.calcular_bono()}")