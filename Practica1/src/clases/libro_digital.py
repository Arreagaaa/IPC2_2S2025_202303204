from clases.material_biblioteca import MaterialBiblioteca


class LibroDigital(MaterialBiblioteca):
    def __init__(self, titulo, autor, tamano_archivo):
        super().__init__(titulo, autor)
        self.__tamano_archivo = tamano_archivo  # en MB
        self.__dias_maximo = 3

    def get_tamano_archivo(self):
        return self.__tamano_archivo

    def mostrar_info(self):
        estado = "Prestado" if self.is_prestado() else "Disponible"
        print(
            f"Libro Digital - Título: {self.get_titulo()}, Autor: {self.get_autor()}, Tamaño de Archivo: {self.get_tamano_archivo()} MB, Código: {self.get_codigo()}, Estado: {estado}")
