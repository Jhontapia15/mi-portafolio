
#creando una lista ( se puede modificar)
lista = ["Lucas Dalto","Soy Dalto",True,1.85]

#creando una tupla (No se puede modificar)
tupla = ("Lucas Dalto","Soy Dalto",True,1.85)

#esto es válido
lista[3] = "Maquinola"

#Esto No
#tupla[3] = "Maquinola"

#creando un conjunto (set)

#creando un conjunto (set) ( no se accede a elementos por indice, no almacena datos duplicados)
conjunto = {"Lucas Dalto","Soy Dalto",True,1.85}
#solo se accede por bucle
#print(conjunto[3]) -> no puede acceder al elemento


#creando un diccionario (dict) (la estructura es key : value y separamos con comas)
diccionario = {
    'nombre' : "Lucas Dalto",
    'canal' : "Soy Dalto",
    'esta_emocionado' : True,
    'altura' : 1.85,
    'dato_duplicado' : "Soy Dalto"    
}

print(diccionario["altura"] + 2) 

print(lista[3])
print(conjunto)
    
    