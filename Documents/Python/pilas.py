#STACK -> PILAS
#estructura de datos que sigue el principio LIFO
#LAST IN , FIRST OUT
#el ultimo dato en entrar es el primero en salir 

class Node:
    def __init__(self, data):
        self.data = data #el valor que se va a guardar
        self.siguiente = None #el puntero que dirige a none porque aun no se ha creado
        #data: 6, siguiente: ->

class Stack:
    def __init__(self):
        self.cima = None #como no hay nada todavia la cima es none

    def apilar(self, dato):
        """Agrega un elemento a la cima de la lista"""
        nuevo = Node(dato) #crea un elemento nuevo de tipo nodo que guarda un dato
        nuevo.siguiente = self.cima #el nuevo nodo apunta a la cima
        self.cima = nuevo #ahora el nuevo nodo es la cima

    def desapilar(self):
        """Elimina y retorna el dato de la cima"""
        if self.cima == None: #Si la lista esta vacia 
            return "Lista vacia"

        else:
            valor = self.cima.data #se le asigna a valor el dato de la cima
            self.cima = self.cima.siguiente #la cima ahora apunta al nodo de abajo 
            return valor #retorna el dato que se quitó
        
        # [3]-> [2]-> [1]; ahora queda [2]->[1]
        
    def verCima(self):
        "Retorna el dato de la cima sin eliminarlo"
        return self.cima.data #devuelve el dato de la cima
    
    def size(self) -> int:  #cuenta cuantos elementos hay realizando una copia
        """Retorna el tamano de la lista"""
        aux = 0    #contador 
        copia = self.cima   #este recorre toda la pila 
 
        if self.cima == None:
            return 0
        else:
            while(copia):
                aux+=1    #aqui el contador va aumentando
                copia = copia.siguiente   #y la copia va a iterar los elementos de la pila 
            return aux

    def buscar(self, dato) -> bool: #lo trata como un booleando 
        """Busca un valor y si esta devuelve true y sino devuelve false"""
        copia = self.cima

        if self.cima == None: #retorna false si la pila esta vacia 
            return False
        
        else:
            while(copia):
                if copia.data == dato:  #si el dato de la copia es igual al dato ingresado
                    return True #retorna true 
                else:
                    copia = copia.siguiente  #si no, baja al elemento siguiente
            return False #retorna falso 

    def toList(self ) -> list:   #recorre la pila y mete los datos en una lista 
        """Convierte el stack a una lista"""
        if self.cima ==None:
            print("Stack vacio") #imprime pila vacia 
        
        lista = []   #una lista vacia 
        copia = self.cima

        while(copia):
            lista.append(copia.data) #aqui toma el valor del dato y lo agrega en la lista
            copia = copia.siguiente #itera al siguiente dato en la pila

        return lista

    def isEmpty(self) -> bool:
        """Retorna true si la lista esta vacia y False si la lista tiene datos"""
        return self.cima == None

    def imprimir(self):
        """Imprime la lista"""
        copia = self.cima

        while(copia):
            print(copia.data)
            copia = copia.siguiente

    def vaciar(self):
        """Vacía por completo la pila"""
        if self.cima is None:
            print("La pila ya está vacía.")
        else:
            self.cima = None  #para vaciar la pila 
            print("Pila vaciada correctamente.")

# s = Stack()

# s.apilar(1)
# s.apilar(2)
# s.apilar(3)
# s.imprimir()

# print(s.size())
# print(s.buscar(99))

# myList = s.toList()

# print(myList)
