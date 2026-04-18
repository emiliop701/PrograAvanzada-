class Estudiante:
    def __init__(self,nombre,matricula,salon,grupo,escuela,edad):
        self.__nombre=nombre
        self.__edad=edad
        self.__matricula=matricula
        self.__salon=salon
        self.__grupo=grupo
        self.__escuela=escuela

    def get_nombre(self):
        return self.__nombre
    def get_edad(self):
        return self.__edad
    def get_matricula(self):
        return self.__matricula
    def get_salon(self):
        return self.__salon
    def get_grupo(self):
        return self.__grupo
    def get_escuela(self):
        return self.__escuela
    
    def set_nombre(self,nuevo):
        self.__nombre=nuevo
    def set_edad(self,nuevo):
        self.__edad=nuevo
    def set_matricula(self,nuevo):
        self.__matricula=nuevo
    def set_salon(self,nuevo):
        self.__salon=nuevo
    def set_grupo(self,nuevo):
        self.__grupo=nuevo
    def set_escuela(self,nuevo):
        self.__escuela=nuevo
    
    def info(self):
        print("Nombre del alumno: ",self.__nombre)
        print("Edad: ",self.__edad)
        print("Matricula: ",self.__matricula)
        print("Salon: ",self.__salon)
        print("Grupo: ",self.__grupo)
        print("Escuela: ",self.__escuela)
    
    def cumpleaños(self):
        self.__edad+=1
        print(f"Feliz Cumpleaños {self.__nombre}¡, acabas de cumplir {self.__edad}")

alumno=Estudiante("Emilio","2099253","1126","23","FACPYA",20)

print(alumno.get_salon())
alumno.set_salon(1125)
print(alumno.get_salon())

alumno.info()

alumno.cumpleaños()