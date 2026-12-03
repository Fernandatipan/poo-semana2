"""
Tarea Semana 2 - Programación Orientada a Objetos
Tema: Clases y objetos en Python
Objeto del mundo real: Cuenta bancaria
"""

class CuentaBancaria:
    """Representa una cuenta bancaria (abstracción: solo lo esencial)."""

    def __init__(self, titular, numero_cuenta, tipo, saldo_inicial=0):
        # Atributos de la clase (mínimo 3 requeridos)
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.tipo = tipo
        self.__saldo = saldo_inicial  # atributo privado (encapsulación)

    # Método 1: depositar dinero
    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto
            print(f"Depósito de ${monto:.2f} realizado. Nuevo saldo: ${self.__saldo:.2f}")
        else:
            print("Error: el monto a depositar debe ser mayor a 0.")

    # Método 2: retirar dinero
    def retirar(self, monto):
        if monto <= 0:
            print("Error: el monto a retirar debe ser mayor a 0.")
        elif monto > self.__saldo:
            print("Error: fondos insuficientes.")
        else:
            self.__saldo -= monto
            print(f"Retiro de ${monto:.2f} realizado. Nuevo saldo: ${self.__saldo:.2f}")

    # Método 3: consultar el saldo
    def obtener_saldo(self):
        return self.__saldo

    # Método 4: mostrar la información de la cuenta
    def mostrar_info(self):
        print("-" * 35)
        print(f"Titular:        {self.titular}")
        print(f"N° de cuenta:   {self.numero_cuenta}")
        print(f"Tipo de cuenta: {self.tipo}")
        print(f"Saldo actual:   ${self.__saldo:.2f}")
        print("-" * 35)


# ---------------- Programa principal ----------------
if __name__ == "__main__":
    # Objeto 1
    cuenta1 = CuentaBancaria("María López", "001-234", "Ahorros", 500)
    # Objeto 2
    cuenta2 = CuentaBancaria("Carlos Pérez", "001-567", "Corriente", 1200)

    print("=== Cuenta 1 ===")
    cuenta1.mostrar_info()
    cuenta1.depositar(250)
    cuenta1.retirar(100)
    cuenta1.retirar(5000)  # prueba de fondos insuficientes
    cuenta1.mostrar_info()

    print("\n=== Cuenta 2 ===")
    cuenta2.mostrar_info()
    cuenta2.depositar(300)
    cuenta2.retirar(700)
    cuenta2.mostrar_info()