
from impresiones import declarar_comida_favorita


personas_comidas = [
    ("Pablo", "pollo frito"),
    ("Pedro", "canelones"),
    ("Juan", "pizza")
]

for nombre, comida in personas_comidas:
    declarar_comida_favorita(nombre, comida)
