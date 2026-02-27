def esPrimo(n)
    if n<=1:
        return False
    for i in range(2, int(n**0.5)+1):
        if
def obtener_primos(limit):
    primos=[]
    for num in range (0,999):
        if esPrimo(num):
            primos.append(num)
    return primos        
primos = obtener_primos(100)
print(contarPrimos(primos) )
print(promedioPrimos(primos))
print(primmos)