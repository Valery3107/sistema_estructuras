#Son estructuras de datos lineales como los arreglos, lo que los diferencia es que las listas
#enlazadas no estan almacenadas en la memoria. Los elementos que estan almcaenados en la lista
#estan relacionados con unos apuntadores

#Los arreglos tienen un tamaño fijo, las listas enlazadas pueden crecer de forma dinamica, 
#creandolas de tamaño cero e ir agregando nuevos elementos o eliminar elementos

#Las listas enlazadas no tienen indices, para llegar a un elemento hay que ir desde el principio
#y por medio de los apuntadores recorrer los elementos

#primer nodo corresponde a la cabeza
#cuando la cabeza este vacia apuntara a null
#primer elemento: Data, segundo elemento: Apuntador o referencia

class Node:
    def __init__(self, numero):
        self.numero = numero
        self.next = None #el siguiente elemento no va a apuntar a nada
    
class LinkedList:
    def __init__(self):
        self.head = None #representa que no hay elementos en la lista

    def insert_node_at_start(self, numero):
        #insertar un nodo
        #primero revisar que la cabeza esta vacia
        new_node = Node(numero)
        if(self.head is None):
            self.head = new_node
            return
        #el return hace que se salga de la funcion sin pasar por el codigo de abajo

        new_node.next = self.head
        self.head = new_node

    #insertar nodo al final
    def insert_node_at_end(self, numero):
         new_node = Node(numero)
         if(self.head == None):
            self.head = new_node
            return
         #si no esta vacia, hay que recorrerla
         #current funciona como una variable auxiliar que va a recorrer la lista nodo por nodo, como un
         #cursor
         current = self.head

         while(current.next):
            current = current.next    
         current.next = new_node

    
    def print_linked_list(self):
        current = self.head

        while current:
            print(current.numero, "->", end=" ")
            current = current.next
        print("None")

    #borrar un nodo al final 

    def delete_at_start(self): #aqui elimina el elemento al que head le esta apuntando 
        if(self.head is None):
            print("No hay nada que eliminar, lista vacia")
            return
        self.head = self.head.next
    #head -> 4, 5, 6 -> tile
    #borra el elemento al que apunta la cabeza, y señala el siguiente
    #head -> 5, 6 -> tile

    def delete_at_end(self):
        #cuando la lista esta vacia 
        if(self.head == None):
            print("Nada que borrar, la lista esta vacia ")
            return
        #cuando solo hay un elemento
        if self.head.next is None:
            self.head = None
            return
        #cuando hay dos o mas elementos 
        current = self.head #iterar los elementos de la lista 
        while current.next.next:
            current = current.next

        current.next = None
    
    #determinar si un elemento existe

    def exists(self, numero):
        if(self.head is None):
            print("Lista vacia")
            return False
        #incializar el cursor
        current = self.head
        while(current.numero != numero): #compara si el numero esta en la lista
            current = current.next #pasa al siguiente nodo

            if current is None:
                return False
        
        return True
    
# my_list = LinkedList()
# my_list.insert_node_at_start(5)
# my_list.insert_node_at_start(4)
# my_list.insert_node_at_end(6)
# #my_list.delete_at_end()
# my_list.print_linked_list()
# print(my_list.exists(6))
# """