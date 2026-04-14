#Retroalimentacion GA2
#Analisis de sistemas
#ODALR

cantidad = float(input("¿Cantidad a invertir? "))
interes = float(input("¿Interés porcentual anual? "))
años = int(input("¿Años?"))
print("Capitan final: "+ str(round(cantidad * (interes / 100 + 1) ** años, 2)))