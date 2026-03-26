#una cola es una estructura de datos que sigue la regla FIFO :First in, First out 
#el primero en entrar, el primero en salir 

#diferencia entre pila y cola
#una pila sigue la regla LIFO, y una cola sigue la regla FIFO

#Implementacion 

cola = []

cola.append("A")
cola.append("B")
cola.append("C") #añadir elemento 

print("Cola Actual: ", cola)

primero = cola.pop(0) #eliminar
print("Elemento atendido: ", primero)
print("cola despues: ", cola)

