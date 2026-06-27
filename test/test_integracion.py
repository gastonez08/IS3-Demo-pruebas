import pytest

# Simulación de un circuito operativo básico: Gestión de Préstamos de Libros
class Biblioteca:
    def __init__(self):
        self.libros_disponibles = ["Ingeniería de Software III", "Bases de Datos"]
        self.prestamos = []

    def registrar_prestamo(self, libro, estudiante):
        if libro in self.libros_disponibles:
            self.libros_disponibles.remove(libro)
            self.prestamos.append({"libro": libro, "estudiante": estudiante})
            return True
        return False

# Prueba de integración que evalúa el circuito completo del estado del sistema
def test_circuito_prestamo_exitoso():
    biblioteca = Biblioteca()
    
    # Se ejecuta la interacción entre componentes
    resultado = biblioteca.registrar_prestamo("Bases de Datos", "Gastón Romero")
    
    # Se verifica el impacto integrado
    assert resultado is True
    assert "Bases de Datos" not in biblioteca.libros_disponibles
    assert len(biblioteca.prestamos) == 1