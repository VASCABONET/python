temperatura=float(input("Ingresa el numero que deseas convertir "))

#print("Variable temperatura"),print(type(temperatura))
#print("variable temp"),print(type(tem))
selecctor=input("C (celcius) o F (Fharenheit)").lower()

if selecctor =="c":
    celcius=(temperatura-32)*5/9
    print(celcius)
elif selecctor == "f":
    far=temperatura*1.8+32
    print(far)
else:
    print("Error de seleccion")
    