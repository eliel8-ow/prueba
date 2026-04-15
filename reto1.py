class Dataset:
    pass
class Analista:
    pass

ds_ventas=Dataset()
usuario=Dataset()

usuario.nombre ="eliel"
usuario.rol ="OW"
ds_ventas.nombre ="Ventas_Mensuales"
ds_ventas.datos =[5,10,55,40,20]

print("PROMEDIO DE",ds_ventas)
ds_ventas.promedio= sum(ds_ventas.datos) / len(ds_ventas.datos) 


print("REPORTE FINAL")
print("EL nombre del analista es:",usuario.nombre)
print("El dataset analizado fue:",ds_ventas.nombre)
print("el promedio fue:",ds_ventas.promedio)






