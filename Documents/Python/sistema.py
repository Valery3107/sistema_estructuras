from listasEnlazadas import LinkedList
from pilas import Stack
from colasEstructuraNodos import Queue

resueltos =[]

registro = LinkedList()

fila = Queue()

historial = Stack()

def crear_ticket(numero, descripcion):
    ticket = (f"Ticket {numero}: {descripcion}")
    registro.insert_node_at_end(ticket)
    fila.encolar(ticket)
    historial.apilar(ticket)

#probar codigo
crear_ticket(1, "PC no enciende")
crear_ticket(2, "No tiene internet")
crear_ticket(3, "Muestra la pantalla azul")

registro.print_linked_list()
fila.imprimir()
historial.imprimir()


def atender_ticket():
    valor = fila.desencolar()
    resueltos.append(valor)
    historial.apilar(f"Ticket atendido: {valor}")


atender_ticket()
print(resueltos)
historial.imprimir()

print("------------ESTADO DEL SISTEMA-------------")
print(f"Tickets resueltos: {resueltos}")
print(f"Tickets en espera: ")
fila.imprimir()
print(f"Historial de registros: ")
historial.imprimir()



    

