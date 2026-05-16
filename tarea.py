# haga una función en Python que reciba un valor y una lista y que de manera recursiva devuelva la suma de los valores de la lista iguales o mayores al valor ingresado 
def suma_mayores(valor, lista):
    if not lista:  # Caso base: si la lista está vacía, devuelve 0
        return 0
    else:
        cabeza = lista[0]  # Primer elemento de la lista
        cola = lista[1:]   # Resto de la lista
        if cabeza >= valor:  # Si el primer elemento es mayor o igual al valor
            return cabeza + suma_mayores(valor, cola)  # Suma el elemento y llama recursivamente con el resto de la lista
        else:
            return suma_mayores(valor, cola)  # Llama recursivamente con el resto de la lista sin sumar el elemento
# Ejemplo de uso
print("Ingrese un valor:")
valor = int(input())
print("Ingrese los valores de la lista separados por espacios:")
lista = list(map(int, input().split()))
resultado = suma_mayores(valor, lista)
print(f"La suma de los valores mayores o iguales a {valor} es: {resultado}")
