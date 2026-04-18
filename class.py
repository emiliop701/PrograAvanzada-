class Estudiante:
    def __init__(self,nombre,matricula,salon,grupo,escuela):
        self.__nombre=nombre
        self.__matricula=matricula
        self.__salon=salon
        self.__grupo=grupo
        self.__escuela=escuela

    def get_nombre(self):
        return self.__nombre
    def get_matricula(self):
        return self.__matricula
    def get_salon(self):
        return self.__salon
    def get_grupo(self):
        return self.__grupo
    def get_escuela(self):
        return self.__escuela
    