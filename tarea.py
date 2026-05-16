#Tarea semana8
def suma_mayores(valor, lista):
    if not lista:  
        return 0
    else:
        cabeza = lista[0]  
        cola = lista[1:]   
        if cabeza >= valor:  
            return cabeza + suma_mayores(valor, cola)  
        else:
            return suma_mayores(valor, cola)  
valor = int(input())
print("Ingrese los valores de la lista separados por espacios:")
lista = list(map(int, input().split()))
resultado = suma_mayores(valor, lista)
print(f"La suma de los valores mayores o iguales a {valor} es: {resultado}")
