import math

# ==========================================
# HERÈNCIA
# ==========================================
print("\n--- HERÈNCIA ---\n")

# Exercici 1: Animals
print("Exercici 1: Animals")
from Herencia.Animal import Animal as AnimalH
from Herencia.Gos import Gos
from Herencia.Gat import Gat as GatH

g = Gos()
g.parlar()

cat = GatH()
cat.parlar()
print("-" * 20)

# Exercici 2: Vehicles
print("Exercici 2: Vehicles")
from Herencia.Vehicle import Vehicle as VehicleH
from Herencia.Cotxe import Cotxe as CotxeH

c = CotxeH("Toyota")
c.arrencar()
c.tocar_claxon()
print("-" * 20)

# Exercici 3: Persones i treballadors
print("Exercici 3: Persones i treballadors")
from Herencia.Treballador import Treballador

t = Treballador("Diego", 25, "Programador")
t.saludar()
t.mostrar_feina()
print("-" * 20)

# Exercici 4: Figura geomètrica
print("Exercici 4: Figura geomètrica")
from Herencia.Quadrat import Quadrat as QuadratH
from Herencia.Cercle import Cercle as CercleH

q = QuadratH(4)
print(f"Àrea del quadrat: {q.area()}")

cerc = CercleH(3)
print(f"Àrea del cercle: {cerc.area():.2f}")
print("-" * 20)

# Exercici 5: Biblioteca
print("Exercici 5: Biblioteca")
from Herencia.LlibrePaper import LlibrePaper
from Herencia.LlibreDigital import LlibreDigital

lp = LlibrePaper("El Quijote", "Cervantes", 800)
lp.mostrar_info()

ld = LlibreDigital("Python Avançat", "Guido", "PDF")
ld.mostrar_info()
print("=" * 40)


# ==========================================
# POLIMORFISME
# ==========================================
print("\n--- POLIMORFISME ---\n")

# Exercici 1: Sons d’animals
print("Exercici 1: Sons d’animals")
from Polimorfisme.Gat import Gat as GatP
from Polimorfisme.Vaca import Vaca

def reproduir_soroll(animal):
    print(animal.fer_soroll())

animals_poli = [GatP(), Vaca()]
for a in animals_poli:
    reproduir_soroll(a)
print("-" * 20)

# Exercici 2: Dibuixar figures
print("Exercici 2: Dibuixar figures")
from Polimorfisme.Cercle import Cercle as CercleP
from Polimorfisme.Quadrat import Quadrat as QuadratP
from Polimorfisme.Triangle import Triangle

figures = [CercleP(), QuadratP(), Triangle()]
for f in figures:
    f.dibuixar()
print("-" * 20)

# Exercici 3: Empleats i sous
print("Exercici 3: Empleats i sous")
from Polimorfisme.Fixe import Fixe
from Polimorfisme.Autonom import Autonom

def mostrar_sous(llista_empleats):
    for empleat in llista_empleats:
        print(f"Sou: {empleat.calcular_sou()}")

empleats = [Fixe(1500, 200), Autonom(160, 20)]
mostrar_sous(empleats)
print("-" * 20)

# Exercici 4: Missatgeria
print("Exercici 4: Missatgeria")
from Polimorfisme.Email import Email
from Polimorfisme.SMS import SMS as SMS_Class
from Polimorfisme.WhatsApp import WhatsApp

def enviar_missatges(missatgers, missatge):
    for m in missatgers:
        m.enviar(missatge)

llista_missatgers = [Email(), SMS_Class(), WhatsApp()]
enviar_missatges(llista_missatgers, "Hola món!")
print("-" * 20)

# Exercici 5: Transport
print("Exercici 5: Transport")
from Polimorfisme.Cotxe import Cotxe as CotxeP
from Polimorfisme.Bicicleta import Bicicleta
from Polimorfisme.Barca import Barca

def moure_vehicles(vehicles):
    for v in vehicles:
        v.moure()

transports = [CotxeP(), Bicicleta(), Barca()]
moure_vehicles(transports)
print("=" * 40)
