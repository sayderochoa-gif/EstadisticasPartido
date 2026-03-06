#numero de partidos que tiene la liga
#por cada partido preguntar cual fue el resultado, 
#mostrar estadisticas de los partidos

print("LIGA DIMAYOR")
print("JUNIOR - BUCARAMANGA")

partidos_jugados = int(input("Digita el numero de partidos jugados en el torneo: "))

partidos_ganados = 0
partidos_empatados = 0 
partidos_perdidos = 0
goles_a_favor = 0
goles_en_contra = 0

for partidos in range(partidos_jugados):
    goles_juju = int(input("¿Cuántos goles marcó Junior?: "))
    goles_buca = int(input("¿Cuántos goles marcó Bucaramanga?: "))

    goles_a_favor = goles_a_favor + goles_juju
    goles_en_contra = goles_en_contra + goles_buca

    if goles_juju > goles_buca:
        partidos_ganados = partidos_ganados +1
    elif goles_juju == goles_buca: 
        partidos_empatados = partidos_empatados +1 
    else:
        partidos_perdidos = partidos_perdidos +1 

clasificacion = partidos_ganados *3 + partidos_empatados
diferencia = goles_a_favor - goles_en_contra

print("Partidos jugados: ", partidos_jugados)
print("Partidos ganados: ", partidos_ganados)
print("Partidos empatados: ", partidos_empatados)
print("Partidos perdidos: ", partidos_perdidos)
print("Goles a favor: ", goles_a_favor)
print("Goles en contra: ", goles_en_contra)
print("Clasificacion: ", clasificacion)
print("Diferencia de goles: ", diferencia)
