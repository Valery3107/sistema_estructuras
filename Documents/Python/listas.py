print("Listas en Python")

#conjunto de elementos

nombres =["Karla", "Juan", "Laura"]
print(f"Lista de nombres: {nombres}")

#Lista heterogenea (multiples tipos de datos)
lista_heterogenea =[100, True, "Ivonne"]
#print(f"Lista heterogenea :{lista_heterogenea}")

#como recorrer cada uno de los elementos de la lista
for nombre in nombres:
    print(nombre, end=" ") # con end para que se imprima en la misma linea

#lista de numeros leer o acceder a los elementos de una lista
numeros =[100, 200, 300, 400, 500]
#recuperar los elementos indicando el indice respectivo 

print(f"Para el indice 0, el valor recuperado es: {numeros[0]}")
print(f"Para el indice 3, el valor recuperado es: {numeros[3]}")

#Modificar los elementos de una lista
numeros[0] = 1000
print(f"Lista modificada: {numeros[0]}")

#preguntar si un valor existe en la lista

numero_a_buscar = 300
if numero_a_buscar in numeros:
    print(f"Si existe el {numero_a_buscar} en la lista")
else:
    print(f"No existe {numero_a_buscar} en la lista")

#Recuperar el indice de cierto elemento 
indice = numeros.index(numero_a_buscar)
print(f"El indice del nnumero {numero_a_buscar} es: {indice} ")

#Redefinir la lista
numeros = [100, 200, 300, 400, 500]

#Recuperar una sublista. lista[indice_inicio:indice_final - 1]
valores_recuperados = numeros[0:3] #recuperando el valor del 0,1,2
print(valores_recuperados)

#Recuperar una sublista indicando indice final 
valores_recuperados = numeros[:2]
print(valores_recuperados)

#Recuperar una sublista indicando el indice de inicio
valores_recuperados = numeros[3:]
print(valores_recuperados)
 
 #Realizar una copia de la lista original
lista_copiada = numeros[:]
numeros[0] = 1000
print(f"Lista original: {numeros}") #modifico el valor en la lista original mas no en la copia
#en memoria son listas distintas, ya que los cambios no le afectan a la copia
print(f"Lista copiada: {lista_copiada}")