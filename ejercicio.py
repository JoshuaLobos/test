print ("Hola mundo")
notas = []
suma = 0
for i in range(5):
    while True:
        try:
            nota = float(input(f"Ingrese la nota: {i+1}: "))

        except ValueError:
            print("La nota debe ser un numero")
        else:
            if nota >=1 and nota <=7:
                suma  += nota
                notas.append(nota)
                print("Nota registrada con exito")
                break
            else:
                print("La nota dene estar en entre registrada 1 y 7")
promedio = suma/len(notas)
print(f"Promedio : {promedio}")