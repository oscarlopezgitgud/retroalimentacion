#Retroalimentacion GA2
#Analisis de sistemas
#ODALR

peso = input("¿Cuál es tu peso en kg? ")
estatura = input("¿Cuál es tu estatura en metros")
imc = round(float(peso)/float(estatura)**2,2)
print("Tu indice de masa corporal es " + str(imc))