## agregas f antes de cada comilla
#print(f "Mi coche es {color_coche} y de matricula {matricula}")
###-----------------------------------------
x = 10
y = 5
print("mis numeros son {} y {}".format(x,y))
#####----------------------------------------
x = 10
y = 5
print("La suma de {} y {} es igual a {}".format(x,y,x+y))

###---------------------------------Esta es la mejor manera###
color = "negro"
matricula = 541926
print(f"El coche es {color} y su matricula es {matricula}")
###-----------------------------

####ejercicio
nombre_asociado = "Jesse Pinkman"
numero_asociado = 399058
print(f"Estimado/a {nombre_asociado} , su número de asociado es: {numero_asociado}")
###---------------------
###---------------------
puntos_nuevos = 350
puntos_totales = 1225
print(f"Has ganado {puntos_nuevos} puntos! En total acumulas {puntos_totales} puntos")
###----------------------
puntos_anteriores = 875
puntos_nuevos = 350
puntos_totales = 875 + 350
print(f"Has ganado {puntos_nuevos} puntos! En total, acumulas {puntos_totales} puntos")
###--------------------