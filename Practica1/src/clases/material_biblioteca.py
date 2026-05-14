# Clase Abstracta: MaterialBiblioteca
import random
import string
from abc import ABC, abstractmethod


class MaterialBiblioteca(ABC):
    def __init__(self, titulo, autor):
        self.__titulo = titulo
        self.__autor = autor
        self.__codigo = self.__generar_codigo()
        self.__prestado = False  # Disponible

    # Encapsulamiento Getters y Setters
    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor

    def get_codigo(self):
        return self.__codigo

    def is_prestado(self):
        return self.__prestado

    def set_prestado(self, prestado):
        self.__prestado = prestado

    def __generar_codigo(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

    # Metodos comunes
    def prestar(self):
        if self.__prestado:  # == True
            pass
        else:
            self.__prestado = True

    def devolver(self):
        if not self.__prestado:  # == False
            pass
        else:
            self.__prestado = False

    def mostrar_info(self):
        # pass para no romper con el polimorfismo
        pass
