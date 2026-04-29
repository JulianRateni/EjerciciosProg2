class Main():
    
    def __init__(self):
        self.start()
        
    def start(self):
        ejercicio = ""
        while ejercicio != "salir":
            ejercicio = input("Ingrese el numero del ejercicio a ejecutar (1 o 2) o 'salir' para terminar: ")

            if ejercicio == "1":
                self.__ejercicio1()
            elif ejercicio == "2":
                self.__ejercicio2()
            elif ejercicio == "salir":
                print("Saliendo del programa...")
                break
            else:
                print("Opcion no valida, intente nuevamente. D:")
            
    def __ejercicio1(self):
        ingreso = ""
        while ingreso != "0":
            ingreso = input('''
            ----------------------------------------------------------
            Ingrese el numero de la accion a realizar:
            1. Registrar libro (o agregar copias a un libro existente)
            2. Registrar miembro
            3. Tomar libro
            4. Devolver libro
            5. Mostrar libros prestados por cada miembro
            6. Mostrar informacion de cada libro
            0. Salir
            ----------------------------------------------------------
            ingreso: ''')
            if ingreso == "1":
                isbn = input("Ingrese el ISBN del libro: ")
                stock = int(input("Ingrese la cantidad de copias a agregar: "))
                libroExistente = next((libro for libro in LibrosDisponibles if libro.isbn == isbn), None)
                if libroExistente:
                    libroExistente.agregarStock(stock)
                    print(f"Se han agregado {stock} copias al libro existente.")
                else:
                    print("Nuevo ISBN registrado, proporcione informacion adicional.")
                    titulo = input("Ingrese el titulo del libro: ")
                    autor = input("Ingrese el autor del libro: ")
                    Libro(titulo, autor, isbn, stock)
                    print("Libro registrado exitosamente.")
            elif ingreso == "2":
                nombre = input("Ingrese el nombre del miembro: ")
                Miembro(nombre)
                print("Miembro registrado exitosamente.")
            elif ingreso == "3":
                idMiembro = int(input("Ingrese el ID del miembro: "))
                isbnLibro = input("Ingrese el ISBN del libro: ")
                cantidad = int(input("Ingrese la cantidad de libros a tomar: "))
                miembro = next((m for m in MiembrosRegistrados if m.id == idMiembro), None)
                libro = next((l for l in LibrosDisponibles if l.isbn == isbnLibro), None)
                if miembro and libro:
                    miembro.tomarLibro(libro, cantidad)
                else:
                    print("Miembro o libro no encontrado.")
            elif ingreso == "4":
                idMiembro = int(input("Ingrese el ID del miembro: "))
                isbnLibro = input("Ingrese el ISBN del libro: ")
                cantidad = int(input("Ingrese la cantidad de libros a devolver: "))
                miembro = next((m for m in MiembrosRegistrados if m.id == idMiembro), None)
                libro = next((l for l in LibrosDisponibles if l.isbn == isbnLibro), None)
                if miembro and libro:
                    miembro.devolverLibro(libro, cantidad)
                    print("Libro devuelto exitosamente.")
                else:
                    print("Miembro o libro no encontrado.")
            elif ingreso == "5":
                for miembro in MiembrosRegistrados:
                    miembro.mostrarLibrosPrestados()
            elif ingreso == "6":
                for libro in LibrosDisponibles:
                    libro.mostrarInfo()
            elif ingreso == "0":
                print("Saliendo del ejercicio 1...")
                break

    def __ejercicio2(self):
        ingreso = ""
        while ingreso != "0":
            ingreso = input('''
            ----------------------------------------------------------
            Ingrese el numero de la accion a realizar:
            1. Registrar estudiante
            2. Registrar curso
            3. Inscribir estudiante en curso
            4. Dar de baja estudiante de curso
            5. Mostrar cursos disponibles
            6. Mostrar cursos de cada estudiante
            0. Salir
            ----------------------------------------------------------
            ingreso: ''')
            if ingreso == "1":
                nombre = input("Ingrese el nombre del estudiante: ")
                apellido = input("Ingrese el apellido del estudiante: ")
                carrera = input("Ingrese la carrera del estudiante: ")
                Estudiante(nombre, apellido, carrera)
                print("Estudiante registrado exitosamente.")
            elif ingreso == "2":
                nombre = input("Ingrese el nombre del curso: ")
                profesor = input("Ingrese el nombre del profesor: ")
                cupos = int(input("Ingrese la cantidad de cupos disponibles: "))
                Curso(nombre, profesor, cupos)
                print("Curso registrado exitosamente.")
            elif ingreso == "3":
                idEstudiante = int(input("Ingrese la matricula del estudiante: "))
                codigoCurso = int(input("Ingrese el codigo del curso: "))
                estudiante = next((e for e in EstudiantesRegistrados if e.matricula == idEstudiante), None)
                curso = next((c for c in CursosDisponibles if c.codigoCurso == codigoCurso), None)
                if estudiante and curso:
                    estudiante.InscribirseCurso(curso)
                else:
                    print("Estudiante o curso no encontrado.")
            elif ingreso == "4":
                idEstudiante = int(input("Ingrese la matricula del estudiante: "))
                codigoCurso = int(input("Ingrese el codigo del curso: "))
                estudiante = next((e for e in EstudiantesRegistrados if e.matricula == idEstudiante), None)
                curso = next((c for c in CursosDisponibles if c.codigoCurso == codigoCurso), None)
                if estudiante and curso:
                    estudiante.DarBajaCurso(curso)
                else:
                    print("Estudiante o curso no encontrado.")
            elif ingreso == "5":
                for curso in CursosDisponibles:
                    curso.mostrarInfo()
            elif ingreso == "6":
                for estudiante in EstudiantesRegistrados:
                    estudiante.MostrarCursos()
            elif ingreso == "0":
                print("Saliendo del ejercicio 2...")
                break
    

# Ejercicio 1: Biblioteca
LibrosDisponibles = []
MiembrosRegistrados = []

class Libro:
    def __init__(self, titulo, autor, isbn, stock = 1):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.stock = stock
        self.prestadoA = {}
        self.disponible = self.stock > 0
        LibrosDisponibles.append(self)

    def agregarStock(self,cant):
        if cant < 0:
            print("No se puede agregar una cantidad negativa de stock.")
            return
        self.stock += cant
        self.disponible = self.stock > 0

    def quitarStock(self,cant):
        if cant < 0:
            print("No se puede quitar una cantidad negativa de stock.")
            return False
        elif cant > self.stock:
            print("No hay suficiente stock para quitar.")
            return False
        else:
            self.stock -= cant
            self.disponible = self.stock > 0
            return True
    
    def mostrarInfo(self):
        print(f'{self.titulo} de {self.autor} (ISBN:{self.isbn}), Disponible: {self.disponible}')
        if self.prestadoA.items():
            print("Prestado a:")
            for id, cant in self.prestadoA.items():
                    print(f'ID: {id}, Cantidad: {cant}')
        else:
            print("No está prestado a ningún miembro.")



class Miembro:
    def __init__(self,nombre):
        self.nombre = nombre
        self.id = len(MiembrosRegistrados) + 1
        self.librosPrestados = {}
        MiembrosRegistrados.append(self)
        print(len(MiembrosRegistrados))
        

    def tomarLibro(self, libro, cant):
        EsPosible = libro.quitarStock(cant)
        if EsPosible:
            self.librosPrestados[libro.isbn] = self.librosPrestados.get(libro.isbn, 0) + cant
            libro.prestadoA[self.id] = libro.prestadoA.get(self.id, 0) + cant
            print("Libro tomado exitosamente.")
        else:
            print("No se pudo tomar el libro.")

    def devolverLibro(self, libro, cant):
        if libro.isbn not in self.librosPrestados or self.librosPrestados[libro.isbn] < cant:
            print("No se puede devolver más libros de los que se han prestado.")
            return
        else:
            libro.agregarStock(cant)
            self.librosPrestados[libro.isbn] -= cant
            libro.prestadoA[self.id] -= cant
            if self.librosPrestados[libro.isbn] == 0:
                del self.librosPrestados[libro.isbn]
            if libro.prestadoA[self.id] == 0:
                del libro.prestadoA[self.id]
    
    def mostrarLibrosPrestados(self):
        if not self.librosPrestados:
            print(f"{self.nombre} (id: {self.id}) no tiene libros prestados.")
        else:
            print(f"Libros prestados por {self.nombre}:")
            for isbn, cant in self.librosPrestados.items():
                print(f"ISBN: {isbn}, Cantidad: {cant}")

# Ejercicio 2: Cursos

EstudiantesRegistrados = []
CursosDisponibles = []

class Estudiante:
    def __init__(self, nombre, apellido, carrera):
        self.nombre = nombre
        self.apellido = apellido
        self.matricula = len(EstudiantesRegistrados) + 1
        self.carrera = carrera
        self.cursos = []
        EstudiantesRegistrados.append(self)

    def MostrarCursos(self):
        if not self.cursos:
            print(f"{self.nombre} {self.apellido} (Matricula: {self.matricula}) no está inscrito en ningún curso.")
        else:
            print(f"Cursos inscritos por {self.nombre} {self.apellido} (Matricula: {self.matricula}):")
            for curso in self.cursos:
                print(f"Curso: {curso.nombre}, Profesor: {curso.profesor}")

    def InscribirseCurso(self, curso):
        if curso.cuposDisponibles > 0:
            self.cursos.append(curso)
            curso.estudiantes.append(self)
            curso.cuposDisponibles -= 1
            print(f"{self.nombre} {self.apellido} se ha inscrito en el curso {curso.nombre}.")
        else:
            print(f"No hay cupos disponibles para el curso {curso.nombre}.")
    
    def BajarCurso(self, curso):
        if curso in self.cursos:
            self.cursos.remove(curso)
            curso.estudiantes.remove(self)
            curso.cuposDisponibles += 1
            print(f"{self.nombre} {self.apellido} se ha dado de baja del curso {curso.nombre}.")
        else:
            print(f"{self.nombre} {self.apellido} no está inscrito en el curso {curso.nombre}.")

class Curso:
    def __init__(self, nombre, profesor, cuposDisponibles):
        self.nombre = nombre
        self.codigoCurso = len(CursosDisponibles) + 1
        self.profesor = profesor
        self.cuposDisponibles = cuposDisponibles
        self.estudiantes = []
        CursosDisponibles.append(self)

    def MostrarEstudiantes(self):
        if not self.estudiantes:
            print(f"No hay estudiantes inscritos en el curso {self.nombre} (Codigo: {self.codigoCurso}).")
        else:
            print(f"Estudiantes inscritos en el curso {self.nombre} (Codigo: {self.codigoCurso}): {len(self.estudiantes)}/{self.cuposDisponibles}")
    



main = Main()