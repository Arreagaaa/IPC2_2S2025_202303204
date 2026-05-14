from clases.material_biblioteca import MaterialBiblioteca


class LibroFisico(MaterialBiblioteca):
    def __init__(self, titulo, autor, numero_ejemplar):
        super().__init__(titulo, autor)
        self.__numero_ejemplar = numero_ejemplar
        self.__dias_maximo = 7

    def get_numero_ejemplar(self):
        return self.__numero_ejemplar

    def mostrar_info(self):
        estado = "Prestado" if self.is_prestado() else "Disponible"
        print(
            f"Libro Físico - Título: {self.get_titulo()}, Autor: {self.get_autor()}, Número de Ejemplar: {self.get_numero_ejemplar()}, Código: {self.get_codigo()}, Estado: {estado}")
