import logging

# Configuración del logger
logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    filename='app.log',
                    filemode='w')

class Calculadora:
    """
    Clase que realiza operaciones matemáticas básicas.
    """
    
    def suma(self, a: float, b: float) -> float:
        """Realiza la suma de dos números."""
        resultado = a + b
        logging.info(f"Suma: {a} + {b} = {resultado}")
        return resultado

    def resta(self, a: float, b: float) -> float:
        """Realiza la resta de dos números."""
        resultado = a - b
        logging.info(f"Resta: {a} - {b} = {resultado}")
        return resultado

    def multiplicacion(self, a: float, b: float) -> float:
        """Realiza la multiplicación de dos números."""
        resultado = a * b
        logging.info(f"Multiplicación: {a} * {b} = {resultado}")
        return resultado

    def division(self, a: float, b: float) -> float:
        """Realiza la división de dos números, validando que el divisor no sea cero."""
        if b == 0:
            logging.error("Error: División por cero no permitida")
            raise ValueError("No se puede dividir entre cero")
        resultado = a / b
        logging.info(f"División: {a} / {b} = {resultado}")
        return resultado

# Pruebas unitarias
import unittest

class TestCalculadora(unittest.TestCase):
    def setUp(self):
        self.calc = Calculadora()

    def test_suma(self):
        self.assertEqual(self.calc.suma(3, 2), 5)
    
    def test_resta(self):
        self.assertEqual(self.calc.resta(5, 3), 2)
    
    def test_multiplicacion(self):
        self.assertEqual(self.calc.multiplicacion(4, 3), 12)
    
    def test_division(self):
        self.assertEqual(self.calc.division(10, 2), 5)
    
    def test_division_por_cero(self):
        with self.assertRaises(ValueError):
            self.calc.division(5, 0)

if __name__ == "__main__":
    unittest.main()
