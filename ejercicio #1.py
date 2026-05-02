class Mueble:
    def __init__(self, tipo, material):
        self.tipo = tipo
        self.material = material

class Habitacion:
    def __init__(self, nombre, tam):
        self.nombre = nombre
        self.tamanio = tam
        self.cantMuebles = 0
        self.muebles = []
    def agregarMueble(self, m):
        if self.cantMuebles < 100:
            self.muebles.append(m)
            self.cantMuebles = self.cantMuebles + 1

class Departamento:
    def __init__(self, nroPuerta, nroPiso):
        self.nroPuerta = nroPuerta
        self.nroPiso = nroPiso
        self.nroHab = 0
        self.hab = []
    def agregarHabitacion(self, h):
        if self.nroHab < 100:
            self.hab.append(h)
            self.nroHab = self.nroHab + 1
    def totalMuebles(self):
        s = 0
        for h in self.hab:
            s = s + h.cantMuebles
        return s

class Parqueo:
    def __init__(self, capacidad, precio):
        self.capacidad = capacidad
        self.precioH = precio
        self.cantAuto = 0
        self.parqueo = []
    def agregarAuto(self, placa):
        if self.cantAuto < self.capacidad:
            self.parqueo.append(placa)
            self.cantAuto = self.cantAuto + 1
            print("Auto agregado:", placa)
        else:
            print("No hay capacidad")

class Edificio:
    def __init__(self, nombre, superficie):
        self.nombre = nombre
        self.superficie = superficie
        self.cantDep = 0
        self.deps = []
        self.parqueo = None
    def agregarDepartamento(self, d):
        if self.cantDep < 100:
            self.deps.append(d)
            self.cantDep = self.cantDep + 1
    def agregarParqueo(self, p):
        self.parqueo = p

    def masHabitaciones(self, piso):
        mayor = -1
        res = None
        for d in self.deps:
            if d.nroPiso == piso:
                if d.nroHab > mayor:
                    mayor = d.nroHab
                    res = d
        if res != None:
            print("Depto:", res.nroPuerta, "Habitaciones:", mayor)

    def agregarMueble(self, puerta, piso, nombreHab, m):
        for d in self.deps:
            if d.nroPuerta == puerta and d.nroPiso == piso:
                for h in d.hab:
                    if h.nombre == nombreHab:
                        h.agregarMueble(m)

    def masMuebles(self):
        mayor = -1
        for d in self.deps:
            if d.totalMuebles() > mayor:
                mayor = d.totalMuebles()

        for d in self.deps:
            if d.totalMuebles() == mayor:
                print("Depto:", d.nroPuerta, "Muebles:", mayor)

    def habitacionMasMuebles(self, piso):
        mayor = -1
        nombre = ""
        for d in self.deps:
            if d.nroPiso == piso:
                for h in d.hab:
                    if h.cantMuebles > mayor:
                        mayor = h.cantMuebles
                        nombre = h.nombre
        print("Habitacion:", nombre)

    def eliminarPrimos(self):
        nueva = []
        for d in self.deps:
            if not esPrimo(d.nroHab):
                nueva.append(d)
            else:
                print("Eliminado:", d.nroPuerta)
        self.deps = nueva

def esPrimo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
    
e = Edificio("Torres", 500)
p = Parqueo(2, 10)
e.agregarParqueo(p)
d1 = Departamento(101, 1)
d2 = Departamento(102, 1)
h1 = Habitacion("Sala", 20)
h2 = Habitacion("Dorm", 15)
h3 = Habitacion("Cocina", 10)
d1.agregarHabitacion(h1)
d1.agregarHabitacion(h2)
d2.agregarHabitacion(h3)
e.agregarDepartamento(d1)
e.agregarDepartamento(d2)
h1.agregarMueble(Mueble("Mesa", "Madera"))
h1.agregarMueble(Mueble("Silla", "Plastico"))
print("\nMas habitaciones:")
e.masHabitaciones(1)
print("\nAgregar mueble:")
e.agregarMueble(101, 1, "Sala", Mueble("Cama", "Metal"))
print("\nDepto con mas muebles:")
e.masMuebles()
print("\nHabitacion con mas muebles:")
e.habitacionMasMuebles(1)
print("\nEliminar primos:")
e.eliminarPrimos()
print("\nParqueo:")
p.agregarAuto("123")
p.agregarAuto("456")
p.agregarAuto("789")




















