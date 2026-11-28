import pytest # pyright: ignore[reportMissingImports]
from biblioteca import Biblioteca

def test_agrgar_libro():
    b = Biblioteca()
    b.agregar_libro("El Quijote", "Miguel de Cervantes")
    assert b.libros == [("El Quijote", "Miguel de Cervantes")]

def test_prestar_libro_disponible():
    b = Biblioteca()
    b.agregar_libro("L1","Cien años de soledad")
    b.prestar("L1", "Juan")
    assert b.esta_prestado("L1") is True

def test_no_se_puede_prestar_libro_no_disponible():
    b = Biblioteca()
    b.agregar_libro("L1","Cien años de soledad")
    b.prestar("L1", "Juan")
    with pytest.raises(Exception):
        b.prestar("L1", "Pedro")

def test_devolver_libro():
    b= Biblioteca()
    b.agregar_libro("L1","Cien años de soledad")
    b.prestar("L1", "Juan")
    b.devolver("L1")
    assert b.esta_prestado("L1") is False

def test_no_se_puede_devolver_el_libro_no_prestado():
    b = Biblioteca()
    b.agregar_libro("L1","Cien años de soledad")
    with pytest.raises(Exception):
        b.devolver("L1")

def test_listar_prestamos_pendientes():
    b = Biblioteca()
    b.agregar_libro("L1","Cien años de soledad")
    b.agregar_libro("L2","El amor en los tiempos del cólera")
    b.prestar("L1", "Juan")
    assert b.listar_prestamos_pendientes() == [("L1", "Cien años de soledad", "Juan")]


        