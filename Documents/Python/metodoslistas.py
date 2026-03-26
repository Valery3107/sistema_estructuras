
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

#Metodos de listas
largo_lista = len(numeros)
print(f"El largo de la lista es: {largo_lista}")

#Metodo para agregar un nuevo elemento. append. Agrega el nuevo elemento al final 

numeros.append(680)
print(f"Lista con el nuevo valor: {numeros}")

#Insertar nuevos elementos, en el indice deseado 

numeros.insert(2, 50)
print(f"Lista con el nuevo valor: {numeros}")

#como eliminar el valor de una lista
numeros.remove(680)
print(f"Lista con elemento eliminado: {numeros}")

#Concatenar listas
nueva_lista = numeros + lista_copiada
print(f"Lista concatenada: {nueva_lista}")

#Eliminar un elemento por indice
del numeros[3] #removemos por indice el valor 
print(f"Lista sin el valor del indice 3: {numeros}")

#Eliminar la lista completa
numeros[:] = []
print(f"Lista numeros vacia: {numeros}")

#Eliminar por completo la variable

del numeros
#print(numeros)

#ordenar una lista de elementos
lista_ordenada = [2,8,-5,0,65,-3]
lista_ordenada.sort()

print(lista_ordenada)