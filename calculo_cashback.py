entrada = input('Digite o valor de cada item do seu carrinho de compras: ')
entrada = entrada.replace(',', ' ') 
lista = entrada.split()
resultados = []
valores = []

for item in lista:
    item = float(item)
    if item <=100:
        resultado = item * 0.05
    elif item >100:
        resultado = item * 0.10
    resultados.append(resultado)
    valores.append(item)
valor_total_cashback = sum(resultados)
valor_final = sum(valores) - valor_total_cashback
valor_total_compra = sum(valores)
 
print(f'Valor total da sua compra: R$ {valor_total_compra:.2f}'.replace('.', ','))
print(f'Valor total do seu cashback: R$ {valor_total_cashback:.2f}'.replace('.', ','))
print(f'Valor final da sua compra: R$ {valor_final:.2f}'.replace('.', ','))